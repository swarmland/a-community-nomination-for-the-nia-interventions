"""Check relative Markdown links and scientific citation identifier syntax."""

from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


LINK = re.compile(r"\[[^\]\n]+\]\((<[^>\n]+>|[^\s()]+)\)")
DOI = re.compile(r"/10\.\d{4,9}/\S+")
PMID = re.compile(r"/[1-9]\d*/?")


def check_target(document, target):
    try:
        destination = urlsplit(target.removeprefix("<").removesuffix(">"))
    except ValueError:
        return "malformed link"
    path = unquote(destination.path)
    if destination.hostname == "doi.org":
        doi_path = path.removeprefix("/ra") if path.startswith("/ra/") else path
        if not DOI.fullmatch(doi_path):
            return "malformed DOI link"
    if destination.hostname == "pubmed.ncbi.nlm.nih.gov" and not PMID.fullmatch(path):
        return "malformed PubMed link"
    if not destination.scheme and not destination.netloc and path:
        if not (document.parent / path).exists():
            return "missing relative target"
    return None


def main():
    failed = False
    for document in sorted(Path.cwd().rglob("*.md")):
        relative = document.relative_to(Path.cwd())
        if ".git" in relative.parts:
            continue
        in_code = None
        for number, line in enumerate(document.read_text(encoding="utf-8").splitlines(), 1):
            fence = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
            if fence:
                if not in_code:
                    in_code = fence[1]
                elif fence[1][0] == in_code[0] and len(fence[1]) >= len(in_code):
                    in_code = None
                continue
            if in_code:
                continue
            for match in LINK.finditer(line):
                target = match[1]
                failure = check_target(document, target)
                if failure:
                    print(f"{relative}:{number}: {failure}: {target}")
                    failed = True
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
