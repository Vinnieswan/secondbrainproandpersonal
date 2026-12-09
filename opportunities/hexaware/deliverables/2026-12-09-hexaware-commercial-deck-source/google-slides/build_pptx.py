"""Build an editable 16:9 PPTX from per-slide layout measurements (m-N.json).

1 CSS px = 6350 EMU (1920 px = 13.333 in) and 1 px of font = 0.5 pt.
Usage: build_pptx.py <measure-dir> <out.pptx> [sans] [sans-medium] [serif] [font-scale]
"""
import json, re, sys, copy
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

mdir, out = sys.argv[1], sys.argv[2]
SANS = sys.argv[3] if len(sys.argv) > 3 else "Inter"
SANS_MED = sys.argv[4] if len(sys.argv) > 4 else "Inter Medium"
SERIF = sys.argv[5] if len(sys.argv) > 5 else "Source Serif 4"
SCALE = float(sys.argv[6]) if len(sys.argv) > 6 else 0.95
LOGO = f"{mdir}/logo.png"; LOGO_AR = 1200 / 401

E = lambda v: Emu(int(round(v * 6350)))

def rgb(css):
    m = re.match(r"rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)", css or "")
    return RGBColor(*(int(float(x)) for x in m.groups())) if m else None

def font_for(ff):
    f = ff.lower()
    if "serif" in f and "reducto serif" in f: return SERIF, False
    if "medium" in f: return SANS_MED, False
    return SANS, False

prs = Presentation()
prs.slide_width, prs.slide_height = E(1920), E(1080)
blank = prs.slide_layouts[6]

def no_line(shape): shape.line.fill.background()

def add_box(slide, it):
    x, y, w, h = it["r"]
    bw, bc = it["bw"], it["bc"]
    uniform = len(set(bw)) == 1
    if it["bg"] or (uniform and bw[0] > 0):
        kind = MSO_SHAPE.ROUNDED_RECTANGLE if it["rad"] > 0 else MSO_SHAPE.RECTANGLE
        s = slide.shapes.add_shape(kind, E(x), E(y), E(w), E(h))
        s.shadow.inherit = False
        if kind == MSO_SHAPE.ROUNDED_RECTANGLE:
            s.adjustments[0] = min(it["rad"] / max(1, min(w, h)), 0.5)
        if it["bg"]:
            s.fill.solid(); s.fill.fore_color.rgb = rgb(it["bg"])
        else:
            s.fill.background()
        # outline: the thinnest non-zero border all round (cards), else none
        nz = [b for b in bw if b > 0]
        if nz and (uniform or min(nz) == bw[1]):
            s.line.color.rgb = rgb(bc[1] if bw[1] > 0 else bc[0]); s.line.width = E(min(nz))
        else:
            no_line(s)
        s.text_frame.text = ""
    # sides thicker than the outline, or single-side borders, as bars
    if not uniform:
        base = bw[1] if bw[1] > 0 and (it["bg"]) else 0
        sides = [("t", bw[0], bc[0]), ("r", bw[1], bc[1]), ("b", bw[2], bc[2]), ("l", bw[3], bc[3])]
        for side, wpx, col in sides:
            if wpx <= 0 or wpx == base: continue
            if side == "t": r = (x, y, w, wpx)
            elif side == "b": r = (x, y + h - wpx, w, wpx)
            elif side == "l": r = (x, y, wpx, h)
            else: r = (x + w - wpx, y, wpx, h)
            bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, *(E(v) for v in r))
            bar.shadow.inherit = False
            bar.fill.solid(); bar.fill.fore_color.rgb = rgb(col); no_line(bar)

def add_arrow(slide, it):
    x, y, w, h = it["r"]
    s = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, E(x), E(y), E(w), E(h))
    s.shadow.inherit = False
    col = it["bg"]
    s.fill.solid(); s.fill.fore_color.rgb = rgb(col) if col.startswith("rgb") else RGBColor.from_string(col.lstrip("#"))
    no_line(s)

def add_img(slide, it):
    x, y, w, h = it["r"]
    if w / h > LOGO_AR: iw, ih = h * LOGO_AR, h
    else: iw, ih = w, w / LOGO_AR
    slide.shapes.add_picture(LOGO, E(x + (w - iw) / 2), E(y + (h - ih) / 2), E(iw), E(ih))

def add_text(slide, it, page):
    x, y, w, h = it["r"]
    pt, pr, pb, pl = it["pad"]
    if it.get("li"):
        x -= it["ulpad"]; w += it["ulpad"]; pl = 0
    bx, by, bw_, bh = x + pl, y + pt, w - pl - pr, h - pt - pb
    # a little slack on the right so a substitute font does not wrap a line early
    slack = 0 if it["align"] in ("right", "end") else 24
    tb = slide.shapes.add_textbox(E(bx), E(by), E(bw_ + slack), E(bh))
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    one_line = (h - pt - pb) < 1.5 * it["lh"]
    tf.word_wrap = not (it["nowrap"] or one_line)
    tf.auto_size = None
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE if it["valign"] == "middle" else MSO_ANCHOR.TOP
    if it["align"] in ("right", "end") and slack == 0:
        pass
    p = tf.paragraphs[0]
    p.alignment = {"right": PP_ALIGN.RIGHT, "end": PP_ALIGN.RIGHT, "center": PP_ALIGN.CENTER}.get(it["align"], PP_ALIGN.LEFT)
    p.line_spacing = Pt(it["lh"] * 0.5)
    p.space_before = p.space_after = Pt(0)
    if it.get("li"):
        pPr = p._p.get_or_add_pPr()
        pPr.set("marL", str(int(it["ulpad"] * 6350))); pPr.set("indent", str(-int(it["ulpad"] * 6350)))
        for tag in ("a:buNone", "a:buChar", "a:buAutoNum"):
            for e in pPr.findall(qn(tag)): pPr.remove(e)
        first = it["runs"][0]
        buclr = etree.SubElement(pPr, qn("a:buClr")); sc = etree.SubElement(buclr, qn("a:srgbClr")); sc.set("val", str(rgb(first["color"])))
        bf = etree.SubElement(pPr, qn("a:buFont")); bf.set("typeface", "Arial")
        bc_ = etree.SubElement(pPr, qn("a:buChar")); bc_.set("char", "•")
    for rr in it["runs"]:
        if rr["t"] == "\n":
            p.add_line_break() if hasattr(p, "add_line_break") else None
            continue
        r = p.add_run()
        r.text = str(page) if rr["t"] == "__PG__" else rr["t"]
        name, bold = font_for(rr["ff"])
        r.font.name = name; r.font.bold = bold
        k = SCALE * (0.9 if name == SERIF else 1)
        r.font.size = Pt(round(rr["fs"] * 0.5 * k * 2) / 2)
        c = rgb(rr["color"])
        if c is not None: r.font.color.rgb = c

for n in range(1, 8):
    m = json.load(open(f"{mdir}/m-{n}.json"))
    slide = prs.slides.add_slide(blank)
    bg = slide.background.fill; bg.solid(); bg.fore_color.rgb = rgb(m["bg"])
    for it in m["items"]:
        {"box": add_box, "arrow": add_arrow, "img": add_img}.get(it["k"], lambda s, i: add_text(s, i, n))(slide, it)
    notes = re.sub(r"\s+", " ", m["notes"]).strip()
    if notes: slide.notes_slide.notes_text_frame.text = notes

prs.save(out)
print("saved", out, len(prs.slides._sldIdLst), "slides")
