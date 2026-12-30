"""Optional independent PDF checks. Run with python build.py --verify."""
from collections import Counter
import re

import pymupdf as fitz

from build import (BUILD, SRC, bibkeys, check, inputs, labels, read, references)


def urls():
    text = read(SRC / "bibliography.tex")
    bases = {"href": "", "doi": "https://doi.org/", "arxiv": "https://arxiv.org/abs/"}
    return {bases[tag] + path.replace(r"\#", "#")
            for tag, path in re.findall(r"\\(href|doi|arxiv)\{([^}]+)}", text)}


def verify(source, result):
    before = fitz.open(source)
    pdf = fitz.open(result)
    check(not pdf.is_repaired and len(pdf) == len(before), "Problem opening the PDF")
    names = pdf.resolve_names()
    for dest, obj in names.items():
        check(0 <= obj["page"] < len(pdf), f"Missing page for {dest}")
        check(pdf[obj["page"]].rect.contains(fitz.Point(*obj["to"])),
              f"Invalid coordinates for {dest}")
    lab = labels()
    for key, (_, number, dest) in lab.items():
        check(names[dest]["page"] + 1 == number, f"Wrong destination page for {key}")
    toc = re.findall(r"\\contentsline \{(chapter|section)}.*?\{(\d+)}\{([^}]+)}%",
                     read(BUILD / "main.toc"))
    bookmarks = pdf.get_toc()
    check(bookmarks == before.get_toc() and len(toc) == len(bookmarks), "Outline mismatch")
    for (level, title, page), (group, dest_page, dest) in zip(bookmarks, toc):
        check(level == (1 if group == "chapter" else 2), f"Outline level for {title}")
        check(page == int(dest_page) == names[dest]["page"] + 1,
              f"Wrong destination for {title}")
    internal, external = [], []
    fonts = set()
    for p, q in zip(before, pdf):
        number = q.number + 1
        check(p.read_contents() == q.read_contents(), f"Content stream on p. {number}")
        matrix = fitz.Matrix(1.5, 1.5)
        check(p.get_pixmap(matrix=matrix).samples == q.get_pixmap(matrix=matrix).samples,
              f"Page rendering changed on p. {number}")
        text = q.get_text()
        check(text.strip() and "??" not in text and "\ufffd" not in text,
              f"Check extracted text on p. {number}")
        check(all(ord(c) >= 32 or c in "\n\r\t" for c in text),
              f"Unmapped glyph on p. {number}")
        fonts.update(entry[0] for entry in q.get_fonts())
        for link in q.get_links():
            check(q.rect.contains(link["from"]), f"Link outside p. {number}")
            if link["kind"] == fitz.LINK_URI:
                external.append(link["uri"])
                continue
            dest = link["nameddest"]
            check(names[dest]["page"] == link["page"], f"Bad internal link to {dest}")
            internal.append((number, dest, link["page"] + 1))
    for font in fonts:
        check(pdf.extract_font(font)[-1], f"Unembedded font {font}")
        check(pdf.xref_get_key(font, "ToUnicode")[0] != "null", f"Font map {font}")
    check(set(external) == urls(), "Bibliography URLs differ from PDF targets")
    first = bookmarks[0][2]
    contents = [(dest, page) for n, dest, page in internal if n < first]
    check(contents == [(dest, int(p)) for _, p, dest in toc], "Contents link mismatch")
    linked = Counter(key for n, key, _ in internal
                     if n >= first and not key.startswith(("page.", "cite.")))
    expected = Counter(lab[key][2] for key in references(inputs()))
    check(linked == expected, "Cross-reference counts or destinations differ")
    keys = bibkeys()
    citations = [(dest[5:], n) for n, dest, _ in internal if dest.startswith("cite.")]
    expected_cites = [(key, int(n)) for group, n in re.findall(
        r"\\backcite\s*\{([^}]+)}\{\{(\d+)}", read(BUILD / "main.brf"))
                      for key in group.split(",")]
    check(Counter(citations) == Counter(expected_cites), "Citation page mismatch")
    check({key for key, _ in citations} == set(keys), "Unused or missing citation")
    anchors = [(names["cite." + k]["page"] + 1,
                names["cite." + k]["to"][1]) for k in keys]
    check(anchors == sorted(anchors, key=lambda a: (a[0], -a[1])),
          "Bibliography anchors out of order")
    # Pagebackref emits one link per distinct page of a given reference.
    backs = [(dest, page) for _, dest, page in internal if dest.startswith("page.")]
    required = [(f"page.{p}", p) for k in keys
                for p in dict.fromkeys(n for tag, n in citations if tag == k)]
    check(backs == required, "Bibliography page backlinks differ from the citing pages")
    print(f"Verified {len(pdf)} rendered pages, {len(fonts)} embedded fonts, "
          f"{len(bookmarks)} bookmarks and {len(internal)} internal links.")
    print(f"Matched {len(citations)} citations, {len(backs)} citation-page backlinks "
          f"and {len(set(external))} distinct external URL targets.")
    before.close()
    pdf.close()
