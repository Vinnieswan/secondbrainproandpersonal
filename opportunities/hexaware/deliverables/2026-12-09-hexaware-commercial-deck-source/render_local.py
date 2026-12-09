"""Render a Claude Slides deck source folder to per-slide PNGs, a contact sheet and a PDF.

Usage: python3 render_deck.py <deck-source-dir> <out-dir>
Approximates the Slides renderer: fonts and logo come from the repo's reducto-design brand assets.
"""
import json, pathlib, subprocess, sys

src = pathlib.Path(sys.argv[1]).resolve()
out = pathlib.Path(sys.argv[2]).resolve()
out.mkdir(parents=True, exist_ok=True)
brand = pathlib.Path("/Users/vinniesfolder/Documents/Codex/reducto-sales-project/.agents/skills/reducto-design/assets/brand")
chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

deck = json.loads((src / "deck.json").read_text())
css = (src / "deck.css").read_text()
head = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:'Roobert'; src:url('{brand}/fonts/Roobert-Regular.otf'); }}
@font-face {{ font-family:'Roobert Medium'; src:url('{brand}/fonts/Roobert-Medium.otf'); }}
@font-face {{ font-family:'Reducto Serif'; src:url('{brand}/fonts/reducto-serif-regular.woff2'); }}
html,body {{ margin:0; padding:0; }}
section {{ position:relative; width:1920px; height:1080px; overflow:hidden; }}
section aside {{ display:none; }}
table {{ border-collapse:collapse; }}
th, td {{ text-align:left; padding:18px 24px; border-bottom:1px solid #e5e5e5; font-weight:400; }}
th {{ font-family:'Roobert Medium','Roobert',Arial,sans-serif; }}
x-shape[kind="arrow-right"] {{ display:block; clip-path:polygon(0 30%,60% 30%,60% 0,100% 50%,60% 100%,60% 70%,0 70%); }}
@page {{ size:1920px 1080px; margin:0; }}
{css}
</style></head><body>"""
logo = f"file://{brand}/logo.svg"
pages = []
for i, sid in enumerate(deck["order"], 1):
    html = (src / "slides" / f"{sid}.html").read_text()
    import re
    html = re.sub(r'/_blob/[0-9a-f]+', logo, html)
    # counter(page) starts fresh in a single-slide file, so seed it
    seeded = html.replace("<section ", f'<section style="counter-reset:page {i-1}" ', 1) if 'style="' not in html.split(">", 1)[0] else html
    (out / f"slide-{i}.html").write_text(head + seeded + "</body></html>")
    pages.append(html)
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--window-size=1920,1080", f"--screenshot={out}/slide-{i}.png", f"file://{out}/slide-{i}.html"],
                   check=True, capture_output=True)
(out / "all.html").write_text(head + "\n".join(pages) + "</body></html>")
subprocess.run([chrome, "--headless=new", "--disable-gpu", "--allow-file-access-from-files", "--no-pdf-header-footer",
                f"--print-to-pdf={out}/deck.pdf", f"file://{out}/all.html"], check=True, capture_output=True)
print("rendered", len(pages))
