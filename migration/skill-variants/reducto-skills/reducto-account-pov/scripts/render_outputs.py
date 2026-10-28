#!/usr/bin/env python3
"""Render Reducto account-POV results into seller-ready files in a consistent place.

Input: a JSON file with one result object or an array of them
(shape defined in references/output-formats.md).

Each run creates ONE folder under a common parent and writes the deliverables,
labeled by type:

    <root>/<label> (<date>)/
        <label> - Reducto POV.csv      spreadsheet (CRM / Clay import)
        <label> - Reducto POV.docx     the document (Word; opens in Word, Pages, or Google Docs)
        source/results.json            machine data, not a deliverable
        source/<label> - Reducto POV.md   plain-text copy

Default parent is "Reducto Account POVs" in the current working directory.
Pass --root to save anywhere the person wants. The .docx needs python-docx
(pip install python-docx); without it the script still writes the CSV and a
markdown copy and tells you how to enable Word output.

Usage:
    python3 render_outputs.py results.json --label "Ramp"
    python3 render_outputs.py results.json --label "Q3 fintech list" --root "/some/folder"
"""
import argparse
import csv
import datetime
import json
import os
import sys

try:
    from docx import Document
    from docx.shared import Pt, RGBColor
    HAVE_DOCX = True
except Exception:
    HAVE_DOCX = False

CSV_COLUMNS = [
    "company", "domain", "vertical", "headcount", "buyer_type", "fit", "fit_reason",
    "documents", "edge_cases", "volume", "current_approach", "consequences",
    "biggest_pain", "where_it_breaks", "why_reducto", "recommended_angle",
    "use_case_1", "use_case_2", "use_case_3", "leader_opener", "doer_opener",
    "value_hypothesis", "linkedin_example", "email_example",
    "top_signals", "situational_events", "sources",
]

FIT_ORDER = {"HOT": 0, "WARM": 1, "COOL": 2, "COLD": 3}
NOT_PURSUED = {"COMPETITOR", "NOT_RELEVANT", "EXCLUDE", "MISATTRIBUTION"}
FIT_COLOR = {"HOT": (0xC0, 0x39, 0x2B), "WARM": (0xD9, 0x8A, 0x00),
             "COOL": (0x2F, 0x7A, 0xD0), "COLD": (0x5A, 0x6B, 0x7A),
             "EXCLUDE": (0x88, 0x88, 0x88)}
GREY = (0x66, 0x66, 0x66)
DEFAULT_ROOT = os.path.join(os.getcwd(), "Reducto Account POVs")


def is_not_pursued(r):
    return (str(r.get("status", "")).upper() in NOT_PURSUED
            or str(r.get("fit", "")).upper() in NOT_PURSUED)


def as_list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def nth(lst, i, default=""):
    lst = as_list(lst)
    return lst[i] if i < len(lst) else default


def joinl(v, sep="; "):
    return sep.join(str(x) for x in as_list(v))


def hc_clean(r):
    return str(r.get("headcount") or "").lstrip("~ ").strip()


def cellv(s):
    s = "" if s is None else str(s)
    return s.replace("|", "/").replace("\n", " ").strip()


def truncate(s, n=70):
    s = cellv(s)
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def safe_name(s):
    s = str(s or "").strip()
    for ch in '/\\:*?"<>|':
        s = s.replace(ch, "-")
    return s or "Reducto Account POV"


def sort_pursued(results):
    p = [r for r in results if not is_not_pursued(r)]
    p.sort(key=lambda r: (FIT_ORDER.get(str(r.get("fit", "")).upper(), 3),
                          str(r.get("company", ""))))
    return p


# ---------- CSV ----------

def write_csv(results, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(CSV_COLUMNS)
        for r in results:
            ucs = as_list(r.get("use_cases"))
            w.writerow([
                r.get("company", ""), r.get("domain", ""), r.get("vertical", ""),
                r.get("headcount", ""), r.get("buyer_type", ""), r.get("fit", ""), r.get("fit_reason", ""),
                joinl(r.get("documents"), ", "), joinl(r.get("edge_cases"), ", "),
                r.get("volume", ""), r.get("current_approach", ""),
                r.get("consequences", ""), r.get("biggest_pain", ""),
                r.get("where_it_breaks", ""), r.get("why_reducto", ""),
                r.get("recommended_angle", ""),
                nth(ucs, 0), nth(ucs, 1), nth(ucs, 2),
                r.get("leader_opener", ""), r.get("doer_opener", ""),
                r.get("value_hypothesis", ""), r.get("linkedin_example", ""),
                r.get("email_example", ""),
                joinl(r.get("top_signals")), joinl(r.get("situational_events")),
                joinl(r.get("sources"), " "),
            ])


# ---------- Markdown (plain-text copy in source/) ----------

def _md_line(out, label, value):
    if value:
        out.append(f"- {label}: {value}")


def brief_md(r):
    out = [f"## {r.get('company', 'Unknown')}"]
    meta = " · ".join(x for x in [
        r.get("domain", ""), r.get("vertical", ""),
        f"~{hc_clean(r)} people" if hc_clean(r) else "",
        f"Buyer: {r.get('buyer_type', '')}" if r.get("buyer_type") else "",
        f"Fit: {r.get('fit', '')}" if r.get("fit") else "",
    ] if x)
    if meta:
        out.append(meta)
    if r.get("overview"):
        out.append("\n" + r["overview"])
    if r.get("fit_reason"):
        out.append(f"\n**Why this fit:** {r['fit_reason']}")
    out.append("\n**Dossier**\n")
    _md_line(out, "Documents", joinl(r.get("documents"), ", "))
    _md_line(out, "Edge cases", joinl(r.get("edge_cases"), ", "))
    _md_line(out, "Volume", r.get("volume"))
    _md_line(out, "AI / ML use case", r.get("ai_use_case"))
    _md_line(out, "Current approach", r.get("current_approach"))
    _md_line(out, "Consequence if wrong", r.get("consequences"))
    _md_line(out, "Signals", joinl(r.get("top_signals")))
    _md_line(out, "Recent events", joinl(r.get("situational_events")))
    if any(r.get(k) for k in ("biggest_pain", "where_it_breaks", "why_reducto", "recommended_angle")):
        out.append("\n**Point of view**\n")
        _md_line(out, "Biggest pain", r.get("biggest_pain"))
        _md_line(out, "Where it breaks", r.get("where_it_breaks"))
        _md_line(out, "If unfixed", r.get("consequence_if_unfixed"))
        _md_line(out, "Why Reducto", r.get("why_reducto"))
        _md_line(out, "Recommended angle", r.get("recommended_angle"))
    ucs, whys = as_list(r.get("use_cases")), as_list(r.get("use_case_why"))
    if ucs:
        out.append("\n**3 ways Reducto helps**\n")
        for i, uc in enumerate(ucs):
            out.append(f"{i + 1}. {uc}")
            if i < len(whys) and whys[i]:
                out.append(f"   Why: {whys[i]}")
    if r.get("leader_opener") or r.get("doer_opener"):
        out.append("\n**Messaging building blocks**\n")
        if r.get("leader_opener"):
            out.append(f"Leader opener: {r['leader_opener']}")
        if r.get("doer_opener"):
            out.append(f"Doer opener: {r['doer_opener']}")
        extras = []
        for label, key in [("Trigger event", "trigger_event"), ("Peer / proof", "peer_proof"),
                           ("Insight line", "insight_line"), ("Value hypothesis", "value_hypothesis")]:
            if r.get(key):
                extras.append(f"- {label}: {r[key]}")
        if r.get("subject_lines"):
            extras.append("- Subject lines: " + joinl(r.get("subject_lines")))
        if extras:
            out.append("\nExtra angles:")
            out.extend(extras)
    if r.get("linkedin_example") or r.get("email_example"):
        out.append("\n**Example messages** (rewrite in your own voice, swap in your real offer)\n")
        if r.get("linkedin_example"):
            out.append("Example LinkedIn message:\n" + r["linkedin_example"])
        if r.get("email_example"):
            out.append("\nExample email:\n" + r["email_example"])
    if ucs:
        out.append("\n**Paste-ready**")
        for i, uc in enumerate(ucs):
            out.append(f"USE_CASE_{i + 1}: - {uc}")
        if r.get("leader_opener"):
            out.append(f"OPENER (leader): {r['leader_opener']}")
        if r.get("doer_opener"):
            out.append(f"OPENER (doer): {r['doer_opener']}")
    if r.get("sources"):
        out.append("\n**Sources**\n")
        for s in as_list(r.get("sources")):
            out.append(f"- {s}")
    return "\n".join(out)


def write_md(results, path, date_str, title):
    pursued, excluded = sort_pursued(results), [r for r in results if is_not_pursued(r)]
    lines = [f"# {title}", f"_{date_str} · {len(results)} companies_", ""]
    lines.append("## How fit is scored\n")
    lines.append(FIT_BLURB + "\n")
    for band, meaning in FIT_BANDS:
        lines.append(f"- **{band}**: {meaning}")
    lines.append('\nEach account\'s "Why this fit" line states what was seen and what was missing.\n')
    lines.append("---\n")
    for r in pursued:
        lines.append(brief_md(r))
        lines.append("\n---\n")
    if excluded:
        lines.append("## Not pursued\n")
        for r in excluded:
            reason = r.get("fit_reason") or r.get("why_reducto") or "see classification"
            status = r.get("status") or r.get("fit") or "EXCLUDE"
            lines.append(f"- **{r.get('company', 'Unknown')}** ({status}): {reason}")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines).rstrip() + "\n")


# ---------- Word document ----------

def _rgb(t):
    return RGBColor(*t)


def _kv_bullet(doc, label, value):
    if not value:
        return
    p = doc.add_paragraph(style="List Bullet")
    p.add_run(f"{label}: ").bold = True
    p.add_run(str(value))


def _meta_line(doc, text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.italic = True
    r.font.size = Pt(9.5)
    r.font.color.rgb = _rgb(GREY)


def _mono_block(doc, text):
    p = doc.add_paragraph()
    for i, ln in enumerate(str(text).split("\n")):
        if i:
            p.add_run().add_break()
        run = p.add_run(ln)
        run.font.name = "Courier New"
        run.font.size = Pt(9.5)
    return p


def _quote_block(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Pt(14)
    for i, ln in enumerate(str(text).split("\n")):
        if i:
            p.add_run().add_break()
        run = p.add_run(ln)
        run.font.size = Pt(10.5)
        run.font.color.rgb = _rgb((0x33, 0x33, 0x33))
    return p


def _company_docx(doc, r):
    h = doc.add_heading(r.get("company", "Unknown"), level=1)
    fit = str(r.get("fit", "")).upper()
    if fit:
        run = h.add_run(f"   [{fit}]")
        run.font.color.rgb = _rgb(FIT_COLOR.get(fit, GREY))
        run.font.size = Pt(12)
    meta = " · ".join(x for x in [
        r.get("domain", ""), r.get("vertical", ""),
        f"~{hc_clean(r)} people" if hc_clean(r) else "",
        f"Buyer: {r.get('buyer_type', '')}" if r.get("buyer_type") else "",
    ] if x)
    if meta:
        _meta_line(doc, meta)
    if r.get("overview"):
        doc.add_paragraph(r["overview"])
    if r.get("fit_reason"):
        fp = doc.add_paragraph()
        fp.add_run("Why this fit: ").bold = True
        fp.add_run(str(r["fit_reason"]))

    doc.add_heading("Dossier", level=2)
    for label, val in [("Documents", joinl(r.get("documents"), ", ")),
                       ("Edge cases", joinl(r.get("edge_cases"), ", ")),
                       ("Volume", r.get("volume")), ("AI / ML use case", r.get("ai_use_case")),
                       ("Current approach", r.get("current_approach")),
                       ("Consequence if wrong", r.get("consequences")),
                       ("Signals", joinl(r.get("top_signals"))),
                       ("Recent events", joinl(r.get("situational_events")))]:
        _kv_bullet(doc, label, val)

    if any(r.get(k) for k in ("biggest_pain", "where_it_breaks", "why_reducto", "recommended_angle")):
        doc.add_heading("Point of view", level=2)
        for label, key in [("Biggest pain", "biggest_pain"), ("Where it breaks", "where_it_breaks"),
                           ("If unfixed", "consequence_if_unfixed"), ("Why Reducto", "why_reducto"),
                           ("Recommended angle", "recommended_angle")]:
            _kv_bullet(doc, label, r.get(key))

    ucs, whys = as_list(r.get("use_cases")), as_list(r.get("use_case_why"))
    if ucs:
        doc.add_heading("3 ways Reducto helps", level=2)
        for i, uc in enumerate(ucs):
            doc.add_paragraph(uc, style="List Number")
            if i < len(whys) and whys[i]:
                wp = doc.add_paragraph()
                wp.paragraph_format.left_indent = Pt(36)
                wr = wp.add_run("Why: " + whys[i])
                wr.italic = True
                wr.font.size = Pt(10)
                wr.font.color.rgb = _rgb(GREY)

    if r.get("leader_opener") or r.get("doer_opener"):
        doc.add_heading("Messaging building blocks", level=2)
        _kv_bullet(doc, "Leader opener", r.get("leader_opener"))
        _kv_bullet(doc, "Doer opener", r.get("doer_opener"))
        for label, key in [("Trigger event", "trigger_event"), ("Peer / proof", "peer_proof"),
                           ("Insight line", "insight_line"), ("Value hypothesis", "value_hypothesis")]:
            _kv_bullet(doc, label, r.get(key))
        if r.get("subject_lines"):
            _kv_bullet(doc, "Subject lines", joinl(r.get("subject_lines")))

    if r.get("linkedin_example") or r.get("email_example"):
        doc.add_heading("Example messages", level=2)
        note = doc.add_paragraph()
        nr = note.add_run("Rewrite in your own voice, swap in your real offer.")
        nr.italic = True
        nr.font.size = Pt(9.5)
        nr.font.color.rgb = _rgb(GREY)
        if r.get("linkedin_example"):
            doc.add_paragraph().add_run("LinkedIn").bold = True
            _quote_block(doc, r["linkedin_example"])
        if r.get("email_example"):
            doc.add_paragraph().add_run("Email").bold = True
            _quote_block(doc, r["email_example"])

    if ucs:
        doc.add_heading("Paste-ready", level=2)
        pr = [f"USE_CASE_{i + 1}: - {uc}" for i, uc in enumerate(ucs)]
        if r.get("leader_opener"):
            pr.append(f"OPENER (leader): {r['leader_opener']}")
        if r.get("doer_opener"):
            pr.append(f"OPENER (doer): {r['doer_opener']}")
        _mono_block(doc, "\n".join(pr))

    if r.get("sources"):
        doc.add_heading("Sources", level=2)
        for s in as_list(r.get("sources")):
            doc.add_paragraph(str(s), style="List Bullet")


FIT_BANDS = [
    ("HOT", "strong fit and a live timing signal. Reach out now."),
    ("WARM", "strong fit but quiet, or a moderate fit with a timing signal."),
    ("COOL", "moderate fit, no urgency."),
    ("COLD", "weak fit and quiet."),
    ("EXCLUDE", "a competitor or no document workflows."),
]

FIT_BLURB = ("Fit combines how well the account matches Reducto's ICP (six signals: AI on "
             "documents, complex documents, accuracy stakes, document volume, general AI "
             "maturity, compliance) with timing (funding, a shipped document-AI feature, a "
             "senior AI hire, or a partnership in the last ~6 months).")


def _fit_legend_docx(doc):
    doc.add_heading("How fit is scored", level=2)
    doc.add_paragraph(FIT_BLURB)
    for band, meaning in FIT_BANDS:
        p = doc.add_paragraph(style="List Bullet")
        p.add_run(f"{band}: ").bold = True
        p.add_run(meaning)
    note = doc.add_paragraph()
    nr = note.add_run('Each account\'s "Why this fit" line states what was seen and what was missing.')
    nr.italic = True
    nr.font.size = Pt(9.5)
    nr.font.color.rgb = _rgb(GREY)


def build_docx(results, path, date_str, title):
    pursued, excluded = sort_pursued(results), [r for r in results if is_not_pursued(r)]
    doc = Document()
    doc.add_paragraph(title, style="Title")
    doc.add_paragraph(f"{date_str}  ·  {len(results)} companies", style="Subtitle")

    if pursued:
        table = doc.add_table(rows=1, cols=5)
        table.style = "Table Grid"
        for c, head in zip(table.rows[0].cells, ["Company", "Fit", "Buyer", "Biggest pain", "Recommended angle"]):
            run = c.paragraphs[0].add_run(head)
            run.bold = True
            run.font.size = Pt(9.5)
        for r in pursued:
            cells = table.add_row().cells
            vals = [r.get("company", ""), str(r.get("fit", "")).upper(), r.get("buyer_type", ""),
                    truncate(r.get("biggest_pain", ""), 90), truncate(r.get("recommended_angle", ""), 90)]
            for c, v in zip(cells, vals):
                run = c.paragraphs[0].add_run(v)
                run.font.size = Pt(9)
        _fit_legend_docx(doc)
        for i, r in enumerate(pursued):
            doc.add_page_break()
            _company_docx(doc, r)

    if excluded:
        doc.add_page_break()
        doc.add_heading("Not pursued", level=1)
        for r in excluded:
            reason = r.get("fit_reason") or r.get("why_reducto") or "see classification"
            status = r.get("status") or r.get("fit") or "EXCLUDE"
            p = doc.add_paragraph(style="List Bullet")
            p.add_run(f"{r.get('company', 'Unknown')} ({status}): ").bold = True
            p.add_run(str(reason))

    doc.save(path)


# ---------- orchestration ----------

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("results", help="JSON file: one result object or an array")
    ap.add_argument("--root", default=DEFAULT_ROOT, help="parent folder for all runs (default: ./Reducto Account POVs)")
    ap.add_argument("--label", default=None, help="run label (company name, or a name for the list)")
    ap.add_argument("--out-dir", default=None, help="write straight to this folder, skip the root/run-folder logic")
    ap.add_argument("--date", default=None, help="date string for naming and the header")
    args = ap.parse_args()

    with open(args.results, encoding="utf-8") as f:
        data = json.load(f)
    results = data if isinstance(data, list) else [data]
    if not results:
        sys.exit("No results found in input.")

    date_str = args.date or datetime.date.today().isoformat()
    label = args.label or (results[0].get("company") if len(results) == 1 else "Account list")
    title = f"Reducto Account POV: {label}"
    base = safe_name(f"{label} - Reducto POV")

    run_dir = args.out_dir or os.path.join(args.root, safe_name(f"{label} ({date_str})"))
    src_dir = os.path.join(run_dir, "source")
    os.makedirs(src_dir, exist_ok=True)

    csv_path = os.path.join(run_dir, base + ".csv")
    write_csv(results, csv_path)
    with open(os.path.join(src_dir, "results.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    write_md(results, os.path.join(src_dir, base + ".md"), date_str, title)

    print("Run folder: " + run_dir)
    print("  " + os.path.basename(csv_path) + "   (spreadsheet)")
    if HAVE_DOCX:
        docx_path = os.path.join(run_dir, base + ".docx")
        build_docx(results, docx_path, date_str, title)
        print("  " + os.path.basename(docx_path) + "   (Word document; opens in Word, Pages, or Google Docs)")
    else:
        top_md = os.path.join(run_dir, base + ".md")
        write_md(results, top_md, date_str, title)
        print("  " + os.path.basename(top_md) + "   (markdown; install python-docx for a Word .docx)")
        print("  NOTE: run 'pip install python-docx' to get the Word document.")
    print("  source/   (results.json and a plain-text copy, not deliverables)")


if __name__ == "__main__":
    main()
