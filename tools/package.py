"""Build or verify the source and archive downloads from the repository root."""
import argparse
from hashlib import sha256
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent.parent
SUMS = ROOT / "SHA256SUMS"
PDF = "monograph/dolbeault-steinness.pdf"
ARCHIVES = {
    "monograph": "downloads/dolbeault-steinness-source.zip",
    "records": "downloads/dolbeault-steinness-records.zip",
}
TOP = [".gitattributes", ".gitignore", "README.md"]
SOURCE = ["monograph/" + name for name in
          ("README.md", "build.py", "check_pdf.py", "math_text.py", "requirements.txt")]
TOOLS = ["tools/package.py", "tools/web_notes.py"]


def collect(folder, extensions):
    return sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / folder).rglob("*")
                  if p.is_file() and p.suffix in extensions and not p.is_symlink())


def groups():
    return {
        "monograph": sorted(SOURCE + collect("monograph/src", {".tex"})),
        "records": collect("records", {".md", ".part", ".pdf", ".tex", ".tsv"}),
    }


def write_archive(name, paths):
    out = ROOT / ARCHIVES[name]
    out.parent.mkdir(exist_ok=True)
    with ZipFile(out, "w") as z:
        for rel in paths:
            item = ZipInfo(rel, (1980, 1, 1, 0, 0, 0))
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            z.writestr(item, (ROOT / rel).read_bytes(), compress_type=ZIP_DEFLATED,
                       compresslevel=9)


def verify_archive(name, paths):
    with ZipFile(ROOT / ARCHIVES[name]) as z:
        if z.namelist() != paths:
            raise ValueError(f"Unexpected members in {name} archive")
        for rel in paths:
            if z.read(rel) != (ROOT / rel).read_bytes():
                raise ValueError(f"Archive mismatch for {rel}")
    print(f"Verified all {len(paths)} files in {ARCHIVES[name]}")


def manifest(paths):
    return "".join(f"{sha256((ROOT / path).read_bytes()).hexdigest()}  {path}\n"
                   for path in sorted(paths)).encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify without writing files.")
    args = parser.parse_args()
    inventory = TOP + TOOLS + [PDF]
    for name, paths in groups().items():
        if not args.check:
            write_archive(name, paths)
        verify_archive(name, paths)
        inventory.extend(paths)
        inventory.append(ARCHIVES[name])
    expected = manifest(inventory)
    if not args.check:
        SUMS.write_bytes(expected)
    if SUMS.read_bytes() != expected:
        raise ValueError("Files or digests differ from SHA256SUMS")
    print(f"Verified {len(inventory)} file digests.")


if __name__ == "__main__":
    main()
