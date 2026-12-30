"""Add copy/search maps for the Latin Modern mathematics fonts used in this book.

The typeset content streams and all glyph positions are left untouched. The
tables use the conventional OML, OMS and OMX slot assignments and are limited
to the encodings in this edition. PDF text extraction still loses the vertical
layout of mathematics. The TeX source is authoritative for formulae.
"""
from pypdf import PdfWriter
from pypdf.generic import DecodedStreamObject, NameObject


def slots(first, text):
    return dict(enumerate(text, first))


ITALIC = {
    **slots(0, "ΓΔΘΛΞΠΣΥΦΨΩαβγδϵζηθικλμνξπρστυϕχψωεϑϖϱςφ"),
    44: "↪", **slots(58, ".,</>"), 64: "∂", 94: "⌣", 96: "ℓ",
    **slots(65, "ABCDEFGHIJKLMNOPQRSTUVWXYZ"),
    **slots(97, "abcdefghijklmnopqrstuvwxyz"),
}
SYMBOLS = {
    **slots(0, "−·×∗÷⋄±∓⊕⊖⊗⊘⊙◯∘•"),
    **slots(16, "≍≡⊆⊇≤≥≼≽∼≈⊂⊃≪≫≺≻"),
    **slots(32, "←→↑↓↔↗↘≃⇐⇒⇑⇓⇔↖↙∝"),
    **slots(48, "′∞∈∋△▽̸↦∀∃¬∅ℜℑ⊤⊥"),
    **slots(65, "𝒜ℬ𝒞𝒟ℰℱ𝒢ℋℐ𝒥𝒦ℒℳ𝒩𝒪𝒫𝒬ℛ𝒮𝒯𝒰𝒱𝒲𝒳𝒴𝒵"),
    **slots(91, "∪∩⊎∧∨⊢⊣⌊⌋⌈⌉{}⟨⟩|‖↕⇕\\≀√∐∇"),
}
EXTENSION = {
    **slots(0, "()[]⌊⌋⌈⌉{}⟨⟩"),
    **slots(16, "()()[]⌊⌋⌈⌉{}⟨⟩"),
    **slots(32, "()[]⌊⌋⌈⌉{}⟨⟩"),
    **slots(48, "⎛⎞"), **slots(64, "⎝⎠"),
    77: "⨁", **slots(80, "∑∏∫⋃⋂⨄⋀⋁∑∏∫⋃⋂⨄⋀⋁"),
    **slots(98, "ˆˆˆ˜˜˜"), **slots(112, "√√√√"),
}
TABLES = {
    "LMMathItalic": ITALIC,
    "LMMathSymbols": SYMBOLS,
    "LMMathExtension": EXTENSION,
}


def unicode_stream(family, table):
    entries = sorted(table.items())
    commands = [
        "/CIDInit /ProcSet findresource begin", "12 dict begin", "begincmap",
        "/CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def",
        f"/CMapName /{family}-UTF16 def", "/CMapType 2 def",
        "1 begincodespacerange", "<00> <FF>", "endcodespacerange",
    ]
    for offset in range(0, len(entries), 90):
        part = entries[offset:offset + 90]
        commands.append(f"{len(part)} beginbfchar")
        for code, symbol in part:
            encoded = symbol.encode("utf-16-be").hex().upper()
            commands.append(f"<{code:02X}> <{encoded}>")
        commands.append("endbfchar")
    commands.extend(["endcmap", "CMapName currentdict /CMap defineresource pop",
                     "end", "end", ""])
    stream = DecodedStreamObject()
    stream.set_data("\n".join(commands).encode("ascii"))
    return stream


def improve_math_text(source, target):
    """Fill missing ToUnicode entries only on the expected Type 1 fonts."""
    pdf = PdfWriter(clone_from=str(source))
    pdf.pdf_header = "%PDF-1.5"
    streams = {}
    count = 0
    for page in pdf.pages:
        for ref in page["/Resources"]["/Font"].values():
            font = ref.get_object()
            if "/ToUnicode" in font or font.get("/Subtype") != "/Type1":
                continue
            name = str(font["/BaseFont"]).split("+")[-1].lstrip("/")
            for family, table in TABLES.items():
                if not name.startswith(family):
                    continue
                if family not in streams:
                    # pypdf 6.21 uses _add_object for an indirect PDF stream.
                    streams[family] = pdf._add_object(unicode_stream(family, table))
                font[NameObject("/ToUnicode")] = streams[family]
                count += 1
                break
    with target.open("wb") as out:
        pdf.write(out)
    return count
