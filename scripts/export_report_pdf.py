from io import BytesIO
from pathlib import Path
from xml.sax.saxutils import escape

from docx import Document
from docx.oxml.ns import qn
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (Image, KeepTogether, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle, PageBreak)

ROOT = Path(__file__).resolve().parents[1]
DOCX = ROOT / 'docs' / 'informes' / 'Guia_05_CUSILAYME_JOSE.docx'
PDF = DOCX.with_suffix('.pdf')
FONT_DIR = Path(r'C:\Windows\Fonts')
pdfmetrics.registerFont(TTFont('TimesNewRoman', str(FONT_DIR / 'times.ttf')))
pdfmetrics.registerFont(TTFont('TimesNewRoman-Bold', str(FONT_DIR / 'timesbd.ttf')))
pdfmetrics.registerFont(TTFont('TimesNewRoman-Italic', str(FONT_DIR / 'timesi.ttf')))
pdfmetrics.registerFont(TTFont('TimesNewRoman-BoldItalic', str(FONT_DIR / 'timesbi.ttf')))
pdfmetrics.registerFontFamily('TimesNewRoman', normal='TimesNewRoman', bold='TimesNewRoman-Bold', italic='TimesNewRoman-Italic', boldItalic='TimesNewRoman-BoldItalic')

doc = Document(DOCX)
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyTNR', fontName='TimesNewRoman', fontSize=12, leading=15, alignment=TA_JUSTIFY, spaceAfter=7))
styles.add(ParagraphStyle(name='HeadTNR', fontName='TimesNewRoman-Bold', fontSize=12, leading=15, alignment=TA_LEFT, spaceBefore=8, spaceAfter=4, keepWithNext=True))
styles.add(ParagraphStyle(name='CaptionTNR', fontName='TimesNewRoman-Italic', fontSize=10, leading=12, alignment=TA_CENTER, spaceAfter=8))
styles.add(ParagraphStyle(name='QuestionTNR', fontName='TimesNewRoman-Bold', fontSize=12, leading=15, spaceBefore=4, spaceAfter=2, keepWithNext=True))
styles.add(ParagraphStyle(name='RefTNR', fontName='TimesNewRoman', fontSize=12, leading=15, leftIndent=18, firstLineIndent=-18, spaceAfter=7, alignment=TA_LEFT))
styles.add(ParagraphStyle(name='TitleTNR', fontName='TimesNewRoman-Bold', fontSize=16, leading=20, alignment=TA_CENTER, spaceAfter=12))
styles.add(ParagraphStyle(name='MetaTNR', fontName='TimesNewRoman', fontSize=10, leading=13, alignment=TA_LEFT))

def para_text(p):
    parts = []
    for run in p.runs:
        txt = escape(run.text).replace('\n', '<br/>')
        if not txt:
            continue
        if run.bold: txt = '<b>' + txt + '</b>'
        if run.italic: txt = '<i>' + txt + '</i>'
        parts.append(txt)
    return ''.join(parts).strip()

def paragraph_flow(p, style=styles['BodyTNR']):
    content = para_text(p)
    if not content:
        return []
    out = []
    # Extract embedded screenshots/figures from each run and preserve their order.
    for run in p.runs:
        for blip in run._element.xpath('.//a:blip'):
            rid = blip.get(qn('r:embed'))
            part = doc.part.related_parts[rid]
            raw = BytesIO(part.blob)
            from PIL import Image as PILImage
            im = PILImage.open(raw)
            w, h = im.size
            max_w, max_h = 6.15 * inch, 6.4 * inch
            scale = min(max_w / w, max_h / h, 1.0)
            raw.seek(0)
            out.append(Image(raw, width=w * scale, height=h * scale, kind='proportional'))
    if content:
        out.insert(0, Paragraph(content, style))
    return out

def footer(canvas, document):
    canvas.saveState()
    canvas.setFont('TimesNewRoman', 9)
    canvas.setFillColor(colors.black)
    canvas.drawString(0.75 * inch, 0.45 * inch, 'Laboratorio 05 — Hello, Quantum World')
    canvas.drawRightString(A4[0] - 0.75 * inch, 0.45 * inch, f'{document.page}')
    canvas.restoreState()

story = [Paragraph('INFORME DE LABORATORIO', styles['TitleTNR'])]
t = doc.tables[0]
meta_rows = [
    ['Asignatura', t.cell(1, 1).text],
    ['Título', t.cell(2, 1).text],
    ['N.º de práctica', t.cell(3, 1).text],
    ['Año / semestre', t.cell(3, 3).text + ' / ' + t.cell(3, 5).text],
    ['Presentación', t.cell(4, 1).text + ' — ' + t.cell(4, 3).text],
    ['Integrante', 'Cusilayme García José Luis'],
    ['Docente', 'M.Sc. Ing. Robert E. Arisaca M.'],
]
meta = Table([[Paragraph(escape(a), styles['MetaTNR']), Paragraph(escape(b), styles['MetaTNR'])] for a,b in meta_rows], colWidths=[1.35*inch, 5.6*inch])
meta.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.4,colors.black),('BACKGROUND',(0,0),(0,-1),colors.whitesmoke),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
story += [meta, Spacer(1, 12)]

main = doc.tables[1]
story.append(Paragraph(escape(main.cell(0,0).text), styles['HeadTNR']))
for i, p in enumerate(main.cell(1,0).paragraphs):
    txt = para_text(p)
    style = styles['HeadTNR'] if p.runs and p.runs[0].bold and txt and len(txt) < 85 else styles['BodyTNR']
    story.extend(paragraph_flow(p, style))
story.append(Paragraph('I. CUESTIONARIO', styles['HeadTNR']))
for p in main.cell(2,0).paragraphs:
    txt = para_text(p)
    if not txt: continue
    if txt.startswith('I.') or txt.startswith('CUESTIONARIO'):
        continue
    style = styles['QuestionTNR'] if p.runs and p.runs[0].bold else styles['BodyTNR']
    story.extend(paragraph_flow(p, style))
story.append(Paragraph('CONCLUSIONES', styles['HeadTNR']))
for p in main.cell(3,0).paragraphs[1:]:
    story.extend(paragraph_flow(p, styles['BodyTNR']))

story.append(Paragraph('REFERENCIAS Y BIBLIOGRAFÍA', styles['HeadTNR']))
for p in doc.tables[3].cell(1,0).paragraphs:
    text = para_text(p)
    if text:
        story.append(Paragraph(text, styles['RefTNR']))

pdf = SimpleDocTemplate(str(PDF), pagesize=A4, rightMargin=.75*inch, leftMargin=.75*inch, topMargin=.65*inch, bottomMargin=.7*inch, title='Laboratorio 05 - Hello Quantum World', author='José Luis Cusilayme García')
pdf.build(story, onFirstPage=footer, onLaterPages=footer)
print(f'PDF generado: {PDF} ({PDF.stat().st_size} bytes)')
