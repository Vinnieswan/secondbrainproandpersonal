#!/usr/bin/env python3
"""Render the maintained Elevance JSON with the original user-provided POV skill.

The source skill renderer remains unchanged. This wrapper adds an internal-use
header and clickable source URLs to its Word output, then checks export parity.
Run from any directory: python3 elevance-health/scripts/render-pov.py
"""
import csv
import json
from pathlib import Path
import re
import subprocess
import sys
import zipfile

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import Pt

ACCOUNT = Path(__file__).resolve().parents[1]
PROJECT = ACCOUNT.parent
SOURCE = ACCOUNT / "source/results.json"
RENDERER = PROJECT / ".agents/skills/reducto-account-pov/scripts/render_outputs.py"


def main():
    data = json.loads(SOURCE.read_text())
    assert len(data) == 1
    row = data[0]
    date = row["as_of"]
    run_dir = ACCOUNT / "Reducto Account POVs" / f"Elevance Health ({date})"
    subprocess.run([
        sys.executable, str(RENDERER), str(SOURCE), "--label", "Elevance Health",
        "--date", date, "--out-dir", str(run_dir),
    ], check=True)

    word_path = run_dir / "Elevance Health - Reducto POV.docx"
    doc = Document(word_path)
    header = doc.sections[0].header.paragraphs[0]
    header.text = f"INTERNAL ACCOUNT RESEARCH | {date} | Atlas PHI eligibility unresolved"
    for run in header.runs:
        run.font.size = Pt(8)
    # Keep sources clickable without changing the original source renderer.
    for paragraph in doc.paragraphs:
        if not re.match(r"S\d{2} \|", paragraph.text):
            continue
        original = paragraph.text
        match = re.search(r"https://\S+", original)
        if not match:
            continue
        paragraph.clear()
        paragraph.add_run(original[:match.start()])
        link = OxmlElement("w:hyperlink")
        link.set(qn("r:id"), paragraph.part.relate_to(match.group(), RT.HYPERLINK, is_external=True))
        run = OxmlElement("w:r")
        props = OxmlElement("w:rPr")
        color = OxmlElement("w:color")
        color.set(qn("w:val"), "0563C1")
        props.append(color)
        run.append(props)
        text = OxmlElement("w:t")
        text.text = match.group()
        run.append(text)
        link.append(run)
        paragraph._p.append(link)
        paragraph.add_run(original[match.end():])
    doc.save(word_path)

    # Validate content and the generated schema, not a simulation of layout.
    with zipfile.ZipFile(word_path) as archive:
        assert archive.testzip() is None
        xml = archive.read("word/document.xml").decode()
        assert "63/75" in xml and "PHI" in xml and "Example messages" in xml
    with (run_dir / "Elevance Health - Reducto POV.csv").open(newline="") as handle:
        csv_rows = list(csv.DictReader(handle))
    assert len(csv_rows) == 1 and len(csv_rows[0]) == 27
    assert csv_rows[0]["fit"] == row["fit"]
    assert csv_rows[0]["fit_reason"] == row["fit_reason"]
    assert json.loads((run_dir / "source/results.json").read_text()) == data
    for value in row["use_cases"]:
        assert len(value.split()) <= 12
    for key in ("leader_opener", "doer_opener"):
        assert len(row[key].split()) <= 35 and "Asking because" in row[key]
    assert len(row["linkedin_example"]) <= 300
    assert len(row["email_example"].split()) <= 120
    print("Verified: 27-column CSV, complete DOCX package, source parity and snippet limits.")


if __name__ == "__main__":
    main()
