"""Build and check the book. Run python build.py --help for options."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys


HERE = Path(__file__).resolve().parent
SRC = HERE / "src"
BUILD = HERE / "build"
FILENAME = "dolbeault-steinness.pdf"
# Fixed epoch in the PDF metadata. No date is printed in the manuscript.
EPOCH = "1798502400"


def read(path):
    return path.read_text(encoding="utf-8")


def check(condition, message):
    if not condition:
        raise ValueError(message)


def inputs():
    parts = re.findall(r"\\input\{(chapters/[^}]+)}", read(SRC / "main.tex"))
    check(len(parts) == len(set(parts)), "Duplicate chapter input")
    return "\n".join(read(SRC / (part + ".tex")) for part in parts)


def labels():
    pattern = (r"\\newlabel\{([^}]+)}\{\{\{?([^}]+)}?}\{(\d+)}"
               r"\{.*?}\{([^}]+)}\{[^}]*}}")
    result = re.findall(pattern, read(BUILD / "main.aux"))
    return {key: (num, int(page), dest) for key, num, page, dest in result}


def references(text):
    return re.findall(r"\\(?:eqref|ref|coverref)\{([^}]+)}", text)


def bibkeys():
    return re.findall(r"\\bibitem\{([^}]+)}", read(SRC / "bibliography.tex"))


def check_tex():
    log = read(BUILD / "main.log")
    problems = re.findall(
        r"^.*(?:Warning:|Overfull \\[hv]box|Underfull \\[hv]box|"
        r"Missing character:|undefined references|multiply defined).*$",
        log, flags=re.M)
    check(not problems, "\n".join(problems))
    text = inputs()
    keys = re.findall(r"\\label\{([^}]+)}", text)
    check(len(keys) == len(set(keys)), "Repeated label in the source")
    defined = labels()
    check(set(keys) == set(defined), "Source and auxiliary labels differ")
    refs = references(text)
    missing = set(refs) - set(keys)
    check(not missing, f"Unresolved cross-references {missing}")
    aux = read(BUILD / "main.aux")
    bib = bibkeys()
    cited = set(re.findall(r"\\citation\{([^}]+)}", aux))
    numbers = re.findall(r"\\bibcite\{([^}]+)}\{(\d+)}", aux)
    check(len(bib) == len(set(bib)), "Duplicate bibliography key")
    check(cited == set(bib), f"Unmatched citations or entries {cited ^ set(bib)}")
    check(numbers == [(k, str(i)) for i, k in enumerate(bib, 1)],
          "The bibliography numbers are out of order")
    print(f"Checked {len(keys)} labels, {len(refs)} cross-references "
          f"and {len(bib)} bibliography entries.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cached", action="store_true",
                        help="Use only Tectonic resources already in the cache.")
    parser.add_argument("--raw", action="store_true",
                        help="Omit the optional pypdf text extraction maps.")
    parser.add_argument("--verify", action="store_true",
                        help="Also check the PDF with PyMuPDF and compare each page.")
    parser.add_argument("--publish", action="store_true",
                        help="Copy the checked PDF from build to the monograph directory.")
    args = parser.parse_args()
    if not shutil.which("tectonic"):
        parser.error("Install Tectonic and place tectonic on PATH.")
    if args.verify and args.raw:
        parser.error("The full verification includes the mathematics text maps.")
    BUILD.mkdir(exist_ok=True)
    cmd = ["tectonic", "--untrusted", "--keep-logs", "--keep-intermediates"]
    if args.cached:
        cmd.append("-C")
    cmd += ["-o", "build", "src/main.tex"]
    env = dict(os.environ, SOURCE_DATE_EPOCH=EPOCH)
    subprocess.run(cmd, cwd=HERE, env=env, check=True)
    check_tex()
    source = BUILD / "main.pdf"
    result = BUILD / FILENAME
    if args.raw:
        shutil.copyfile(source, result)
    else:
        from math_text import improve_math_text
        count = improve_math_text(source, result)
        print(f"Added Unicode maps to {count} embedded mathematics fonts.")
    if args.verify:
        from check_pdf import verify
        verify(source, result)
    if args.publish:
        shutil.copyfile(result, HERE / FILENAME)
    print(hashlib.sha256(result.read_bytes()).hexdigest(), result.name)


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    main()
