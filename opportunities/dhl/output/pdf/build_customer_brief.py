from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, Color
from reportlab.lib.pagesizes import A4
from PIL import Image

ROOT = Path(__file__).resolve().parent
LOGO = Path('/var/folders/m3/wm3c0sd16mq7wj81033twvlh0000gn/T/codex-clipboard-6fa42f89-75ad-408d-9390-5d3384afb5d3.png')
OUT = ROOT / 'DHL-Customer-Requirements-Brief-Template.pdf'
W, H = A4
INK = HexColor('#242424')
MUTED = HexColor('#666666')
RED = HexColor('#D40511')
LIGHT = HexColor('#F5F5F5')
LINE = HexColor('#DDDDDD')
logo = Image.open(LOGO)
rgb = logo.getpixel((100, 400))[:3]
YELLOW = Color(*(v / 255 for v in rgb))

c = canvas.Canvas(str(OUT), pagesize=A4)
c.setTitle('DHL Supply Chain - Your logistics requirements')
c.setAuthor('DHL Supply Chain')
c.setFillColor(YELLOW)
c.rect(0, H - 66, W, 66, fill=1, stroke=0)
# Embed the supplied artwork unchanged; its transparent padding stays invisible.
scale = 150 / 1802
c.drawImage(str(LOGO), 40 - 49 * scale, H - 47 - 333 * scale,
            width=1920 * scale, height=1080 * scale, mask='auto')
c.setFillColor(INK)
c.setFont('Helvetica-Bold', 12)
c.drawRightString(W - 40, H - 31, 'SUPPLY CHAIN')
c.setFont('Helvetica', 9)
c.drawRightString(W - 40, H - 47, 'Customer requirements brief')

c.setFont('Helvetica-Bold', 25)
c.drawString(40, 748, 'Your logistics requirements')
c.setFont('Helvetica', 10)
c.setFillColor(MUTED)
c.drawString(40, 729, 'Our understanding of your request and the details to confirm together')

def label(text, x, y, size=8.5):
    c.setFillColor(MUTED)
    c.setFont('Helvetica-Bold', size)
    c.drawString(x, y, text)

def field(name, x, y, width, height, size=10, multiline=True):
    c.acroForm.textfield(name=name, tooltip=name.replace('_', ' ').title(),
        x=x, y=y, width=width, height=height, value='',
        fontName='Helvetica', fontSize=size, textColor=INK,
        fillColor=LIGHT, borderColor=LIGHT, borderWidth=0,
        forceBorder=False, fieldFlags='multiline' if multiline else '')

label('PREPARED FOR', 40, 704)
field('customer', 40, 672, W - 80, 27, 14, False)
c.setFillColor(INK)
c.setFont('Helvetica', 10)
c.drawString(40, 651, 'Thank you for sharing your request. The summary below captures the key')
c.drawString(40, 637, 'requirements to guide our discussions and the development of your logistics solution.')

def section(title, y):
    c.setFillColor(RED)
    c.setFont('Helvetica-Bold', 12)
    c.drawString(40, y, title)
    c.setStrokeColor(LINE)
    c.setLineWidth(.6)
    c.line(40, y - 9, W - 40, y - 9)

section('Requirements at a glance', 610)
rows = [
    ('Service locations', 'service_area', 547, 43, 10),
    ('Requested services', 'services', 491, 48, 10),
    ('Volumes and capacity', 'volumes_capacity', 425, 58, 10),
    ('Operating requirements', 'operating_requirements', 347, 70, 10),
    ('Proposal response due', 'response_deadline', 300, 39, 10),
]
for title, name, y, height, size in rows:
    label(title, 40, y + height - 12, 8.5)
    field(name, 168, y, W - 208, height, size)

section('Details to confirm together', 271)
c.setFillColor(INK)
c.setFont('Helvetica', 10)
c.drawString(40, 246, 'Please help us confirm the following points so we can refine your requirements.')
field('clarification_questions', 40, 96, W - 80, 137, 10)

c.setStrokeColor(LINE)
c.line(40, 77, W - 40, 77)
c.setFillColor(INK)
c.setFont('Helvetica-Bold', 8)
c.drawString(40, 61, 'DHL Supply Chain')
c.setFont('Helvetica', 8)
c.setFillColor(MUTED)
c.drawRightString(W - 40, 61, 'Requirements summary | 1')
c.drawString(40, 46, 'Please review this summary and share any updates with your DHL contact.')
c.save()
print(OUT)
