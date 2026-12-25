from pypdf import PdfReader, PdfWriter, Transformation
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
import io, copy
r=PdfReader('raw.pdf'); n=len(r.pages); W,H=612,792
def bgpage(i):
    b=io.BytesIO(); c=canvas.Canvas(b,pagesize=(W,H))
    if i>0:
        c.setFillColor(HexColor('#f7f5f0')); c.rect(0,0,W,H,fill=1,stroke=0)
    c.showPage(); c.save(); b.seek(0); return PdfReader(b).pages[0]
def overlay(i):
    b=io.BytesIO(); c=canvas.Canvas(b,pagesize=(W,H))
    if i>0:
        x0,x1=0.8*72,W-0.8*72
        # header: logo + brand left, title right
        c.setStrokeColor(HexColor('#18263d')); c.setLineWidth(1.6); c.circle(x0+6,H-36,5.2,stroke=1,fill=0)
        c.setStrokeColor(HexColor('#e07a5f')); c.circle(x0+10.5,H-36,5.2,stroke=1,fill=0)
        c.setFillColor(HexColor('#18263d')); c.setFont('Times-Roman',11.5); c.drawString(x0+20,H-40,'Human and Faithful')
        c.setFont('Helvetica',7.5); c.setFillColor(HexColor('#525e70'))
        c.drawRightString(x1,H-39,'AI AND THE CHURCH SUMMIT 2026 REPORT')
        # footer
        c.setStrokeColor(HexColor('#d8d2c4')); c.setLineWidth(.6); c.line(x0,40,x1,40)
        c.setFont('Helvetica-Bold',8); c.setFillColor(HexColor('#c0563b'))
        t='humanandfaithful.ai'; c.drawString(x0,28,t); tw=c.stringWidth(t,'Helvetica-Bold',8)
        c.linkURL('https://humanandfaithful.ai',(x0,24,x0+tw,36),relative=0)
        c.setFont('Helvetica',8); c.setFillColor(HexColor('#525e70'))
        c.drawCentredString(W/2,28,'Shared under CC BY 4.0')
        c.drawRightString(x1,28,f'{i+1} of {n}')
    c.showPage(); c.save(); b.seek(0); return PdfReader(b).pages[0]
w=PdfWriter()
for i,p in enumerate(r.pages):
    bg=bgpage(i); bg.merge_page(p); bg.merge_page(overlay(i)); w.add_page(bg)
w.add_metadata({'/Title':'AI and the Church Summit 2026 Report','/Author':'Bob Carlton'})
# keep internal links: pypdf merge keeps annots from content page
w.write('AI-and-the-Church-Summit-2026-Report.pdf')
print(n)
