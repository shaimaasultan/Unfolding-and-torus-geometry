"""Build RIEMANN_CYCLE_HYPOTHESIS.pdf from RIEMANN_CYCLE_HYPOTHESIS.md (with figures 13 and 14).

Author: Shaimaa Said Soltan
AI assistance: Claude (Anthropic), for code and document preparation.
License: code MIT; document CC BY 4.0.
Cite: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry. GitHub.
      https://github.com/shaimaasultan/Unfolding-and-torus-geometry
Usage: python scripts/make_riemann_cycle_pdf.py
"""
from pathlib import Path
import re
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, ListFlowable,
                                ListItem, KeepTogether)

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT/'RIEMANN_CYCLE_HYPOTHESIS.md'
OUT = ROOT/'RIEMANN_CYCLE_HYPOTHESIS.pdf'
FIGS = {'## Part 2': ('figures/fig13_riemann_cycle_part1.png', 'Figure 13. Part 1: position of each zero inside its cycle, and zeros per cycle, at three heights.'),
        '## Verdict': ('figures/fig14_riemann_cycle_parts2_3.png', 'Figure 14. Left: S(T) = N(T) − θ(T)/π − 1 (Part 2). Right: N(T) and N₀(T) (Part 3), with the counterexample ξ_c.')}

F = 'C:/Windows/Fonts/'
pdfmetrics.registerFont(TTFont('UI', F + 'segoeui.ttf')); pdfmetrics.registerFont(TTFont('UI-B', F + 'segoeuib.ttf'))
pdfmetrics.registerFont(TTFont('UI-I', F + 'segoeuii.ttf')); pdfmetrics.registerFont(TTFont('UI-BI', F + 'segoeuiz.ttf'))
pdfmetrics.registerFont(TTFont('Mono', F + 'consola.ttf'))
pdfmetrics.registerFontFamily('UI', normal='UI', bold='UI-B', italic='UI-I', boldItalic='UI-BI')

INK, ACC = colors.HexColor('#1f2a37'), colors.HexColor('#0b6e6e')
body = ParagraphStyle('body', fontName='UI', fontSize=9.6, leading=13.4, textColor=INK, spaceAfter=5)
small = ParagraphStyle('small', parent=body, fontSize=8.4, leading=11.2, spaceAfter=0)
cell = ParagraphStyle('cell', parent=body, fontSize=8.4, leading=11, spaceAfter=0)
cellh = ParagraphStyle('cellh', parent=cell, fontName='UI-B', textColor=colors.white)
h1 = ParagraphStyle('h1', parent=body, fontName='UI-B', fontSize=19, leading=24, textColor=ACC, spaceAfter=8)
h2 = ParagraphStyle('h2', parent=body, fontName='UI-B', fontSize=13, leading=17, textColor=ACC, spaceBefore=10, spaceAfter=5)
quote = ParagraphStyle('quote', parent=body, leftIndent=10, rightIndent=6, backColor=colors.HexColor('#eef6f6'),
                       borderColor=ACC, borderWidth=0, borderPadding=(5, 6, 5, 8), spaceBefore=4, spaceAfter=8)
cap = ParagraphStyle('cap', parent=small, textColor=colors.HexColor('#555555'), spaceBefore=3, spaceAfter=10)


def inline(t):
    t = t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    t = t.replace('s̄', 'conj(s)').replace('⇒', '→').replace('ξ_c', 'ξ<sub>c</sub>')
    t = re.sub(r'`([^`]+)`', r'<font name="Mono" size="8.6">\1</font>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', t)
    return t


def table(lines):
    rows = [[c.strip() for c in ln.strip().strip('|').split('|')] for ln in lines if not re.match(r'^\|[\s|:-]+\|$', ln.strip())]
    data = [[Paragraph(inline(c), cellh if i == 0 else cell) for c in r] for i, r in enumerate(rows)]
    n = len(rows[0]); W = 174*mm
    widths = [W/n]*n if n != 3 else [0.12*W, 0.5*W, 0.38*W] if rows[0][0] == 'Part' else [W/3]*3
    if n == 4: widths = [0.40*W, 0.20*W, 0.20*W, 0.20*W]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), ACC), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                           ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f3f6f8')]),
                           ('GRID', (0, 0), (-1, -1), .4, colors.HexColor('#c9d3db')),
                           ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3)]))
    return [t, Spacer(1, 8)]


def bullets(items):
    """items: list of (level, text)."""
    out, i = [], 0
    while i < len(items):
        lvl, txt = items[i]; j = i + 1; sub = []
        while j < len(items) and items[j][0] > lvl: sub.append(items[j]); j += 1
        flow = [Paragraph(inline(txt), body)]
        if sub: flow += bullets(sub)
        out.append(ListItem(flow, leftIndent=12))
        i = j
    return [ListFlowable(out, bulletType='bullet', start='•' if not items[0][0] else '–', leftIndent=12, bulletFontName='UI', bulletFontSize=8)]


def figure(path, text):
    img = Image(str(ROOT/path)); r = img.imageHeight/img.imageWidth
    img.drawWidth = 174*mm; img.drawHeight = 174*mm*r
    return [KeepTogether([img, Paragraph(inline(text), cap)])]


story, lines = [], SRC.read_text(encoding='utf-8').splitlines()
i = 0
while i < len(lines):
    ln = lines[i]
    if ln.startswith('## '):
        for key, (p, t) in FIGS.items():
            if ln.startswith(key): story += figure(p, t)
        story.append(Paragraph(inline(ln[3:]), h2)); i += 1
    elif ln.startswith('# '):
        story.append(Paragraph(inline(ln[2:]), h1)); i += 1
    elif ln.startswith('|'):
        blk = []
        while i < len(lines) and lines[i].startswith('|'): blk.append(lines[i]); i += 1
        story += table(blk)
    elif ln.startswith('>'):
        blk = []
        while i < len(lines) and lines[i].startswith('>'): blk.append(lines[i][1:].strip()); i += 1
        paras, cur = [], []
        for b in blk + ['']:
            if re.match(r'^\d+\.\s', b) or b == '':
                if cur: paras.append(' '.join(cur)); cur = []
                if b: cur = [b]
            else: cur.append(b)
        story.append(Paragraph('<br/>'.join(inline(p) for p in paras), quote))
    elif re.match(r'^\s*\* ', ln):
        items = []
        while i < len(lines) and (re.match(r'^\s*\* ', lines[i]) or (lines[i].startswith('  ') and lines[i].strip())):
            m = re.match(r'^(\s*)\* (.*)', lines[i])
            if m: items.append((len(m.group(1))//2, m.group(2)))
            else: items[-1] = (items[-1][0], items[-1][1] + ' ' + lines[i].strip())
            i += 1
        story += bullets(items)
    elif re.match(r'^\d+\. ', ln):
        items = []
        while i < len(lines) and (re.match(r'^\d+\. ', lines[i]) or (lines[i].startswith('   ') and lines[i].strip())):
            if re.match(r'^\d+\. ', lines[i]): items.append(re.sub(r'^\d+\. ', '', lines[i]))
            else: items[-1] += ' ' + lines[i].strip()
            i += 1
        story.append(ListFlowable([ListItem(Paragraph(inline(t), body), leftIndent=14) for t in items],
                                  bulletType='1', leftIndent=14, bulletFontName='UI', bulletFontSize=9))
    elif ln.strip() == '':
        i += 1
    else:
        blk = []
        while i < len(lines) and lines[i].strip() and not re.match(r'^(#|\||>|\s*\* |\d+\. )', lines[i]):
            blk.append(lines[i].strip()); i += 1
        # the header block keeps its line breaks
        sep = '<br/>' if blk and blk[0].startswith('**Author') else ' '
        story.append(Paragraph(sep.join(inline(b) for b in blk), body))


def footer(canvas, doc):
    canvas.saveState(); canvas.setFont('UI', 7.2); canvas.setFillColor(colors.HexColor('#777777'))
    canvas.drawString(18*mm, 11.5*mm, 'Shaimaa Said Soltan · The Riemann closed-cycle hypothesis · CC BY 4.0 · AI assistance: Claude (Anthropic)')
    canvas.drawString(18*mm, 8*mm, 'Cite: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry. https://github.com/shaimaasultan/Unfolding-and-torus-geometry')
    canvas.drawRightString(192*mm, 11.5*mm, f'page {doc.page}'); canvas.restoreState()


doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=16*mm, bottomMargin=18*mm,
                        title='The Riemann closed-cycle hypothesis', author='Shaimaa Said Soltan',
                        subject='Zeta zeros, folding phase h(S) and the critical line x = 1/2',
                        creator='Shaimaa Said Soltan, with AI assistance from Claude (Anthropic)')
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUT)
