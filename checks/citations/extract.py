"""Print the DOI and PubMed citations in the pinned dossier revisions."""
import csv
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parents[2]
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["revision", "path", "label", "url", "pmid", "doi"])
with Path(__file__).with_name("revisions.tsv").open() as pins:
    for pin in csv.DictReader(pins, delimiter="\t"):
        revision, path = pin["revision"], pin["path"]
        doc = subprocess.check_output(
            ["git", "show", f"{revision}:{path}"], cwd=root, text=True
        )
        for label, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", doc):
            pmid = re.search(r"pubmed\.ncbi\.nlm\.nih\.gov/(\d+)", url)
            if not pmid:
                pmid = re.search(r"PMID\s*(\d+)", label, re.IGNORECASE)
            doi = re.fullmatch(r"https://doi\.org/(10\..+)", url)
            if pmid or doi:
                writer.writerow([revision, path, label, url,
                                 pmid[1] if pmid else "", doi[1] if doi else ""])
