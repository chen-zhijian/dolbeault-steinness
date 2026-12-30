"""Prepare browser-friendly copies of the research PDFs, preserving the originals."""
import argparse
from collections import Counter
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.generic import DictionaryObject, NameObject, TextStringObject

HERE = Path(__file__).resolve().parent.parent
NOTES = HERE / "records" / "notes"
BASE = "https://chen-zhijian.github.io/dolbeault-steinness/"
REPLACEMENTS = {
    "https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/"
    "GROMOV/1980-1989/M_89_29/M_89_29.pdf": "https://doi.org/10.4310/jdg/1214446039",
    "https://www2.math.uni-wuppertal.de/~ruppenth/papers/on-hartogs.pdf":
        "https://doi.org/10.1515/CRELLE.2009.089",
    "https://www.mat.uniroma2.it/~fbracci/download/pluripotential.pdf":
        BASE + "#pluripotential",
}


def target(action):
    if action["/S"] == "/GoToR":
        name = str(action["/F"])
        dest = list(action["/D"])
        if name != Path(name).name or not (NOTES / name).is_file() or dest != [0, "/Fit"]:
            raise ValueError(f"Unexpected external file destination {name} {dest}")
        return BASE + "notes/" + name
    if action["/S"] == "/URI":
        return REPLACEMENTS.get(str(action["/URI"]))
    return None


def make_copy(source, output):
    reader = PdfReader(source)
    writer = PdfWriter(clone_from=reader)
    writer.pdf_header = max(reader.pdf_header, "%PDF-1.5")
    counts = Counter()
    for page in writer.pages:
        for item in page.get("/Annots", []):
            ann = item.get_object()
            if "/A" not in ann:
                continue
            action = ann["/A"]
            url = target(action)
            if url:
                counts[str(action["/S"])] += 1
                ann[NameObject("/A")] = DictionaryObject({
                    NameObject("/S"): NameObject("/URI"),
                    NameObject("/URI"): TextStringObject(url),
                })
    writer.write(output)
    copy = PdfReader(output)
    if len(copy.pages) != len(reader.pages):
        raise ValueError(f"Page count changed in {source.name}")
    for p, q in zip(reader.pages, copy.pages):
        if p.get_contents().get_data() != q.get_contents().get_data():
            raise ValueError(f"Page contents changed in {source.name}")
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Destination notes directory on the site")
    folder = parser.parse_args().output.resolve()
    if folder == HERE or HERE in folder.parents:
        parser.error("Write the reading copies outside the research repository.")
    folder.mkdir(parents=True, exist_ok=True)
    counts = Counter()
    for source in sorted(NOTES.glob("*.pdf")):
        counts += make_copy(source, folder / source.name)
    if counts != {"/GoToR": 25, "/URI": 3}:
        raise ValueError(f"Unexpected number of substitutions {counts}")
    print("Updated 25 inter-note links and three literature links in the web copies.")


if __name__ == "__main__":
    main()
