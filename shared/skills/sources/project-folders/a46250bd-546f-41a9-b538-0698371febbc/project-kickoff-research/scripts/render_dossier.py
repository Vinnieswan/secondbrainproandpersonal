#!/usr/bin/env python3
"""Render a deep-research markdown dossier into a styled, self-contained HTML file.

Usage:
    python3 render_dossier.py INPUT.md OUTPUT.html [--title "Title"]

Stdlib only. Supports the markdown subset that deep-research dossiers use:
ATX headings (#..######), **bold**/__bold__, *italic*/_italic_, `code`,
[links](url), ordered & unordered lists, pipe tables, > blockquotes,
--- horizontal rules, and paragraphs. The output is one self-contained HTML
file (inline CSS) the seller can forward, open offline, or print to PDF.
"""

import argparse
import datetime
import html as _html
import re


def _inline(text):
    """Convert inline markdown to HTML. Order matters."""
    out = _html.escape(text, quote=False)

    # Stash inline code so its contents aren't reprocessed.
    code_spans = []

    def _stash(m):
        code_spans.append(m.group(1))
        return f"\x00C{len(code_spans) - 1}\x00"

    out = re.sub(r"`([^`]+)`", _stash, out)

    # Links [text](url)
    out = re.sub(
        r"\[([^\]]+)\]\(([^)\s]+)\)",
        lambda m: f'<a href="{_html.escape(m.group(2), quote=True)}" '
        f'target="_blank" rel="noopener">{m.group(1)}</a>',
        out,
    )
    # Bold then italic.
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"__([^_]+)__", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<![\*\w])\*([^*\n]+)\*(?![\*\w])", r"<em>\1</em>", out)
    out = re.sub(r"(?<![_\w])_([^_\n]+)_(?![_\w])", r"<em>\1</em>", out)

    # Restore code.
    out = re.sub(r"\x00C(\d+)\x00", lambda m: f"<code>{code_spans[int(m.group(1))]}</code>", out)
    return out


def _is_table_sep(line):
    return bool(re.match(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?\s*$", line))


def _split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


_BLOCK_START = re.compile(r"^(#{1,6}\s|\s*[-*+]\s|\s*\d+[.)]\s|>|\*{3,}$|-{3,}$|_{3,}$)")


def md_to_html(md):
    lines = md.split("\n")
    out = []
    i, n = 0, len(lines)
    list_stack = []

    def close_lists():
        while list_stack:
            out.append(f"</{list_stack.pop()}>")

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            close_lists()
            i += 1
            continue

        if re.match(r"^(\*{3,}|-{3,}|_{3,})$", stripped):
            close_lists()
            out.append("<hr/>")
            i += 1
            continue

        m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if m:
            close_lists()
            lvl = len(m.group(1))
            out.append(f"<h{lvl}>{_inline(m.group(2).strip())}</h{lvl}>")
            i += 1
            continue

        # Table: a pipe line immediately followed by a separator row.
        if "|" in line and i + 1 < n and _is_table_sep(lines[i + 1]):
            close_lists()
            header = _split_row(line)
            i += 2
            rows = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                rows.append(_split_row(lines[i]))
                i += 1
            out.append('<div class="table-wrap"><table><thead><tr>')
            out.extend(f"<th>{_inline(c)}</th>" for c in header)
            out.append("</tr></thead><tbody>")
            for r in rows:
                out.append("<tr>")
                for j in range(len(header)):
                    out.append(f"<td>{_inline(r[j] if j < len(r) else '')}</td>")
                out.append("</tr>")
            out.append("</tbody></table></div>")
            continue

        if stripped.startswith(">"):
            close_lists()
            quote = []
            while i < n and lines[i].strip().startswith(">"):
                quote.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append(f"<blockquote>{_inline(' '.join(quote))}</blockquote>")
            continue

        m = re.match(r"^\s*[-*+]\s+(.*)$", line)
        if m:
            if not list_stack or list_stack[-1] != "ul":
                close_lists()
                list_stack.append("ul")
                out.append("<ul>")
            out.append(f"<li>{_inline(m.group(1).strip())}</li>")
            i += 1
            continue

        m = re.match(r"^\s*\d+[.)]\s+(.*)$", line)
        if m:
            if not list_stack or list_stack[-1] != "ol":
                close_lists()
                list_stack.append("ol")
                out.append("<ol>")
            out.append(f"<li>{_inline(m.group(1).strip())}</li>")
            i += 1
            continue

        # Paragraph: gather consecutive plain lines.
        close_lists()
        para = [stripped]
        i += 1
        while (
            i < n
            and lines[i].strip()
            and not _BLOCK_START.match(lines[i])
            and not ("|" in lines[i] and i + 1 < n and _is_table_sep(lines[i + 1]))
        ):
            para.append(lines[i].strip())
            i += 1
        out.append(f"<p>{_inline(' '.join(para))}</p>")

    close_lists()
    return "\n".join(out)


CSS = """
:root {
  --ink: #1a1a2e; --muted: #5b5b73; --line: #e6e6ef; --bg: #ffffff;
  --accent: #4338ca; --accent-soft: #eef0ff; --th: #f6f7fb;
}
* { box-sizing: border-box; }
body {
  margin: 0; background: #f1f2f7; color: var(--ink);
  font: 16px/1.65 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}
.wrap {
  max-width: 880px; margin: 32px auto; background: var(--bg);
  padding: 56px 64px 40px; border-radius: 14px;
  box-shadow: 0 1px 3px rgba(20,20,50,.08), 0 12px 32px rgba(20,20,50,.06);
}
h1 {
  font-size: 30px; line-height: 1.2; margin: 0 0 4px;
  letter-spacing: -.01em; font-weight: 700;
}
h1 + p em, h1 + p { color: var(--muted); font-size: 14px; margin-top: 0; }
h2 {
  font-size: 21px; margin: 38px 0 12px; padding-top: 18px;
  border-top: 1px solid var(--line); font-weight: 700; letter-spacing: -.01em;
}
h3 { font-size: 17px; margin: 24px 0 8px; font-weight: 650; }
h4 { font-size: 15px; margin: 18px 0 6px; font-weight: 650; color: var(--muted); }
p { margin: 10px 0; }
a { color: var(--accent); text-decoration: none; border-bottom: 1px solid var(--accent-soft); }
a:hover { border-bottom-color: var(--accent); }
ul, ol { margin: 10px 0; padding-left: 24px; }
li { margin: 4px 0; }
code {
  background: var(--accent-soft); color: var(--accent); padding: 1px 5px;
  border-radius: 5px; font-size: 13px;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
}
blockquote {
  margin: 14px 0; padding: 8px 16px; border-left: 3px solid var(--accent);
  background: var(--accent-soft); color: var(--ink); border-radius: 0 8px 8px 0;
}
hr { border: 0; border-top: 1px solid var(--line); margin: 28px 0; }
.table-wrap { overflow-x: auto; margin: 14px 0; }
table { border-collapse: collapse; width: 100%; font-size: 14px; }
th, td { text-align: left; padding: 9px 12px; border-bottom: 1px solid var(--line); vertical-align: top; }
th { background: var(--th); font-weight: 650; white-space: nowrap; }
tbody tr:hover { background: #fafbff; }
footer { margin-top: 40px; padding-top: 16px; border-top: 1px solid var(--line); color: var(--muted); font-size: 12px; }
@media (max-width: 700px) { .wrap { margin: 0; border-radius: 0; padding: 28px 20px; } }
@media print {
  body { background: #fff; } .wrap { box-shadow: none; margin: 0; max-width: none; padding: 0; }
  a { color: var(--ink); border: 0; }
}
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("output")
    ap.add_argument("--title", default=None)
    args = ap.parse_args()

    with open(args.input, encoding="utf-8") as f:
        md = f.read()

    title = args.title
    if not title:
        m = re.search(r"^#\s+(.*)$", md, re.M)
        title = m.group(1).strip() if m else "Reducto Project Kickoff Dossier"

    body = md_to_html(md)
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    page = (
        "<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\"/>\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"/>\n"
        f"<title>{_html.escape(title)}</title>\n<style>" + CSS + "</style></head>\n"
        "<body><div class=\"wrap\">\n" + body
        + f"\n<footer>Generated by <code>/project-kickoff-research</code> · {ts}</footer>\n"
        "</div></body></html>\n"
    )

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"Wrote {args.output} ({len(page):,} bytes)")


if __name__ == "__main__":
    main()
