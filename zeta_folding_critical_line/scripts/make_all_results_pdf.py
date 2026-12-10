"""Build ZETA_FOLDING_ALL_RESULTS.pdf: every result of this folder in one document.

Author: Shaimaa Said Soltan
AI assistance: Claude (Anthropic), for code and document preparation.
License: code MIT; document CC BY 4.0.
Cite: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry. GitHub.
      https://github.com/shaimaasultan/Unfolding-and-torus-geometry

The chapters are rendered from the Markdown files themselves (REPORT.md, HYPOTHESIS_SIN_COS.md,
MERIDIAN_PARALLEL_TEST.md, CLOSED_CYCLE_TEST.md, RIEMANN_CYCLE_HYPOTHESIS.md); appendix A is
the GeoGebra part of README.md; appendix B is the file index of README.md. Each chapter opens
with a box naming its Markdown, GeoGebra, script and data files.
Usage: python scripts/make_all_results_pdf.py
"""
from pathlib import Path
import re
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, Image,
                                ListFlowable, ListItem, KeepTogether, PageBreak, CondPageBreak)
from reportlab.platypus.tableofcontents import TableOfContents

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'ZETA_FOLDING_ALL_RESULTS.pdf'
W = 174*mm

# ------------------------------------------------------------------ fonts and styles
FD = 'C:/Windows/Fonts/'
for name, f in (('UI', 'segoeui.ttf'), ('UI-B', 'segoeuib.ttf'), ('UI-I', 'segoeuii.ttf'), ('UI-BI', 'segoeuiz.ttf'),
                ('Mono', 'consola.ttf'), ('Sym', 'seguisym.ttf')):
    pdfmetrics.registerFont(TTFont(name, FD + f))
pdfmetrics.registerFontFamily('UI', normal='UI', bold='UI-B', italic='UI-I', boldItalic='UI-BI')
SYM = set('℘ℤ↦⇒⇔∈∝⌊⌋')

INK, ACC, PALE = colors.HexColor('#1f2a37'), colors.HexColor('#0b6e6e'), colors.HexColor('#eef6f6')
S = lambda n, **k: ParagraphStyle(n, **k)
body = S('body', fontName='UI', fontSize=9.4, leading=13.2, textColor=INK, spaceAfter=5)
cell = S('cell', parent=body, fontSize=8.2, leading=10.8, spaceAfter=0)
cellh = S('cellh', parent=cell, fontName='UI-B', textColor=colors.white)
mono = S('mono', parent=body, fontName='Mono', fontSize=8.4, leading=11, backColor=colors.HexColor('#f4f4f4'),
         borderPadding=(4, 5, 4, 5), spaceBefore=3, spaceAfter=8)
h0 = S('h0', parent=body, fontName='UI-B', fontSize=24, leading=30, textColor=ACC, spaceAfter=6)
h1 = S('h1', parent=body, fontName='UI-B', fontSize=17, leading=22, textColor=ACC, spaceAfter=8)
h2 = S('h2', parent=body, fontName='UI-B', fontSize=12.4, leading=16, textColor=ACC, spaceBefore=9, spaceAfter=4, keepWithNext=1)
h3 = S('h3', parent=body, fontName='UI-B', fontSize=10.4, leading=14, textColor=INK, spaceBefore=6, spaceAfter=3, keepWithNext=1)
quote = S('quote', parent=body, leftIndent=10, rightIndent=6, backColor=PALE, borderPadding=(5, 6, 5, 8), spaceBefore=4, spaceAfter=8)
cap = S('cap', parent=body, fontSize=8.2, leading=10.8, textColor=colors.HexColor('#555555'), spaceBefore=3, spaceAfter=10)
toc1 = S('toc1', parent=body, fontName='UI-B', fontSize=10.5, leading=15, leftIndent=0)
toc2 = S('toc2', parent=body, fontSize=9, leading=12, leftIndent=16)


def link(path, label=None):
    return f'<link href="{path}" color="#0b6e6e"><u>{label or path}</u></link>'


def inline(t):
    t = t.replace('\\|', '\x01').replace('\\*', '\x02')
    t = t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    t = t.replace('ξ_c', 'ξ<sub>c</sub>').replace('ζ_c', 'ζ<sub>c</sub>')
    t = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', r'\1', t)
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'\1', t)

    def code(m):
        s = m.group(1); p = s.split(':')[0]
        inner = f'<font name="Mono" size="8.4">{s}</font>'
        return link(p, inner) if (ROOT/p).is_file() else inner
    t = re.sub(r'`([^`]+)`', code, t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', t)
    t = ''.join(f'<font name="Sym">{ch}</font>' if ch in SYM else ch for ch in t)
    return t.replace('\x01', '|').replace('\x02', '*')


def table(lines):
    rows = [[c.strip() for c in re.split(r'(?<!\\)\|', ln.strip().strip('|'))] for ln in lines
            if not re.match(r'^\|[\s|:-]+\|$', ln.strip())]
    n = max(len(r) for r in rows); rows = [r + [''] * (n - len(r)) for r in rows]
    lens = [max(min(len(r[k]), 70) for r in rows) + 6 for k in range(n)]
    widths = [W * l / sum(lens) for l in lens]
    data = [[Paragraph(inline(c), cellh if i == 0 else cell) for c in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), ACC), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                           ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f3f6f8')]),
                           ('GRID', (0, 0), (-1, -1), .4, colors.HexColor('#c9d3db')),
                           ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3)]))
    return [t, Spacer(1, 8)]


def bullets(items):
    out, i = [], 0
    while i < len(items):
        lvl, txt = items[i]; j = i + 1; sub = []
        while j < len(items) and items[j][0] > lvl: sub.append(items[j]); j += 1
        flow = [Paragraph(inline(txt), body)] + (bullets(sub) if sub else [])
        out.append(ListItem(flow, leftIndent=12)); i = j
    return [ListFlowable(out, bulletType='bullet', start='•' if not items[0][0] else '–', leftIndent=12,
                         bulletFontName='UI', bulletFontSize=8)]


FIGNUM = [0]


def figure(path, text):
    FIGNUM[0] += 1
    img = Image(str(ROOT/path)); r = img.imageHeight/img.imageWidth
    img.drawWidth = min(W, 120*mm/r); img.drawHeight = img.drawWidth*r
    return [KeepTogether([img, Paragraph(f'<b>Figure {FIGNUM[0]}.</b> ' + inline(text) + f'  ({link(path)})', cap)])]


def render(lines, figs_before=None, skip_header=True):
    """Markdown subset used in this folder -> flowables."""
    istab = lambda l: l.strip().startswith('|') and l.strip().endswith('|')
    story, i = [], 0
    if skip_header:                                     # drop the title and the author/script block of the file
        i = 1
        while i < len(lines) and not (lines[i].startswith('## ') or lines[i].strip() == '---'): i += 1
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('### '):
            story.append(Paragraph(inline(ln[4:]), h3)); i += 1
        elif ln.startswith('## '):
            for key, (p, t) in (figs_before or {}).items():
                if ln.startswith(key): story += figure(p, t)
            story += [CondPageBreak(30*mm), Paragraph(inline(ln[3:]), h2)]; i += 1
        elif ln.strip() == '---' or ln.startswith('# '):
            i += 1
        elif ln.startswith('```'):
            i += 1; blk = []
            while i < len(lines) and not lines[i].startswith('```'): blk.append(lines[i]); i += 1
            i += 1; story.append(Paragraph('<br/>'.join(inline('`' + b + '`') if False else
                                                        b.replace('&', '&amp;').replace('<', '&lt;') for b in blk), mono))
        elif istab(ln):
            blk = []
            while i < len(lines) and istab(lines[i]): blk.append(lines[i]); i += 1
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
        elif re.match(r'^\d+\. !\[', ln):                 # numbered figure list (REPORT.md)
            m = re.match(r'^\d+\. !\[([^\]]*)\]\(([^)]+)\)', ln); i += 1; capt = []
            while i < len(lines) and lines[i].startswith('   ') and lines[i].strip(): capt.append(lines[i].strip()); i += 1
            story += figure(m.group(2), m.group(1) + ('. ' + ' '.join(capt) if capt else '.'))
        elif re.match(r'^\s*[*-] ', ln):
            items = []
            while i < len(lines) and (re.match(r'^\s*[*-] ', lines[i]) or (lines[i].startswith('  ') and lines[i].strip()
                                                                          and items)):
                m = re.match(r'^(\s*)[*-] (.*)', lines[i])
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
            while i < len(lines) and lines[i].strip() and not istab(lines[i]) and not re.match(r'^(#|>|\s*[*-] |\d+\. |```|---)', lines[i]):
                blk.append(lines[i].strip()); i += 1
            story.append(Paragraph(inline(' '.join(blk)), body))
    return story


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(md='REPORT.md', title='Folding conditions for Riemann-zeta zeros on x = 1/2',
         question='Using the model\'s folding of the complex plane, which condition makes the zeta zeros land on x = 1/2?',
         answer='The counting condition N₀(T) = N(T) (zeros found on the fold = all zeros), verified to T = 1000; '
                'the fold-well condition is equivalent to RH; the folds alone do not force the zeros (counterexample).',
         ggb=['geogebra/geogebra_fold_well_torus.ggb'], scripts=['scripts/zeta_fold_core.py', 'scripts/zeta_fold_conditions.py',
                                                             'scripts/create_fold_well_torus_geogebra.py'],
         data=['data/zeta_fold_results.json', 'data/fold_well_torus_verification.json'], figs=None),
    dict(md='HYPOTHESIS_SIN_COS.md', title='Hypothesis: zeros are where the sin and cos parts meet, at x = 1/2',
         question='Do the zeta zeros sit where the sin and cos parts meet, and is that x = 1/2?',
         answer='The sin and cos factors meet exactly on x = 1/2 (true, exact), but they also meet at non-zeros '
                'and a function with the same sin/cos structure has zeros off the line: the meeting does not force the zeros.',
         ggb=['geogebra/geogebra_sin_cos_meeting_torus.ggb'], scripts=['scripts/test_sin_cos_hypothesis.py',
                                                                    'scripts/create_sin_cos_torus_geogebra.py'],
         data=['data/sin_cos_hypothesis.json', 'data/sin_cos_torus_verification.json'],
         figs=[('figures/fig7_sin_cos_factors.png', 'The sin/cos factor and the Gamma factor of the fold: only the Gamma part separates x = 1/2 at zero heights.'),
               ('figures/fig8_cos_sin_parts_meet.png', 'Left: Re ζ = 0 and Im ζ = 0 cross only at the zeros, all on x = 1/2. Right: cos and sin parts on the line meet at the zeros and at θ = π/4 mod π.')]),
    dict(md='MERIDIAN_PARALLEL_TEST.md', title='Test: meridian (cos) and parallel (sin) on the teal x = 1/2 line',
         question='On the model torus, do the meridian (cos) and parallel (sin) parts meet on the teal x = 1/2 line at the zeros, with rhythm π, 2π or 3π?',
         answer='No: along the whole line they meet only twice and never at a zero. With zeta\'s own phase θ the zeros '
                'come once per π on average, but not at exact π, 2π or 3π steps.',
         ggb=['geogebra/geogebra_meridian_parallel_teal_half.ggb'], scripts=['scripts/test_meridian_parallel_hypothesis.py',
                                                                          'scripts/create_meridian_parallel_torus_geogebra.py'],
         data=['data/meridian_parallel_hypothesis.json', 'data/meridian_parallel_torus_verification.json'],
         figs=[('figures/fig9_meridian_parallel_on_teal_half.png', 'Meridian and parallel angles along the teal x = 1/2 line; grey lines are zeta zeros.'),
               ('figures/fig10_theta_steps_between_zeros.png', 'Steps of zeta\'s phase θ between consecutive zeros: mean π, no clustering at π, 2π or 3π.')]),
    dict(md='CLOSED_CYCLE_TEST.md', title='Test: does the Z loop meet the teal lines only at closed cycles?',
         question='Does the loop of Z = e(A+iB) + exp(π + B sin Ah) e^(−iAh) meet teal x = 0 / x = 1/2 only when it closes a cycle, depending on A?',
         answer='No: most meetings are mid-cycle and grow with A. x = 0 is met at every half revolution, and a planar closure '
                'lands on x = 0 (at the fold point ζ = 1/2) only when the numerator of A is even.',
         ggb=['geogebra/geogebra_closed_cycle_torus.ggb'], scripts=['scripts/test_closed_cycle_hypothesis.py',
                                                                 'scripts/create_closed_cycle_torus_geogebra.py'],
         data=['data/closed_cycle_hypothesis.json', 'data/closed_cycle_torus_verification.json'],
         figs=[('figures/fig11_closed_cycle_flat_torus.png', 'Flat torus: teal x = 0 (orange) and x = 1/2 (teal), the Z trajectory (blue), its crossings and closures, for A = 3, 5, 2, 3/2.'),
               ('figures/fig12_crossings_vs_closures.png', 'Crossings of each teal line by kind: at a half revolution, at a planar closure, or mid-cycle.')]),
    dict(md='RIEMANN_CYCLE_HYPOTHESIS.md', title='The Riemann closed-cycle hypothesis',
         question='Which statement about zeta makes the closed-cycle facts true?',
         answer='Zeros come mid-cycle, one per half-turn of θ on average (true), the count follows the winding '
                '(proven: Riemann–von Mangoldt), and each zero is its own mirror image (equivalent to RH).',
         ggb=['geogebra/geogebra_closed_cycle_torus.ggb'], scripts=['scripts/test_riemann_cycle_hypothesis.py'],
         data=['data/riemann_cycle_hypothesis.json'],
         figs={'## Part 2': ('figures/fig13_riemann_cycle_part1.png', 'Part 1: position of each zero inside its cycle, and zeros per cycle, at three heights.'),
               '## Verdict': ('figures/fig14_riemann_cycle_parts2_3.png', 'Left: S(T) = N(T) − θ(T)/π − 1 (Part 2). Right: N(T) and N₀(T) (Part 3), with the counterexample ξ_c.')}),
]


class Doc(BaseDocTemplate):
    def __init__(self, fn, **kw):
        super().__init__(fn, **kw)
        self.addPageTemplates([PageTemplate('p', [Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id='f')],
                                            onPage=footer)])

    def afterFlowable(self, f):
        if isinstance(f, Paragraph) and getattr(f, '_toc', None) is not None:
            lvl, key = f._toc
            self.canv.bookmarkPage(key); self.canv.addOutlineEntry(f.getPlainText(), key, level=lvl)
            self.notify('TOCEntry', (lvl, f.getPlainText(), self.page, key))


def heading(text, style, lvl, key):
    p = Paragraph(inline(text), style); p._toc = (lvl, key); return p


def footer(canvas, doc):
    canvas.saveState(); canvas.setFont('UI', 7.2); canvas.setFillColor(colors.HexColor('#777777'))
    canvas.drawString(18*mm, 11.5*mm, 'Shaimaa Said Soltan · Zeta folding and the critical line: all results · CC BY 4.0 · '
                                      'AI assistance: Claude (Anthropic)')
    canvas.drawString(18*mm, 8*mm, 'Cite: Soltan, Shaimaa Said. (2026). Unfolding and torus geometry. '
                                   'https://github.com/shaimaasultan/Unfolding-and-torus-geometry')
    canvas.drawRightString(192*mm, 11.5*mm, f'page {doc.page}'); canvas.restoreState()


def filebox(ch):
    rows = [('Markdown', [ch['md']]), ('GeoGebra', ch['ggb']), ('Scripts', ch['scripts']), ('Data', ch['data'])]
    data = [[Paragraph(f'<b>{k}</b>', cell), Paragraph('<br/>'.join(link(p, f'<font name="Mono" size="8">{p}</font>') for p in v), cell)]
            for k, v in rows]
    data.insert(0, [Paragraph('<b>Question</b>', cell), Paragraph(inline(ch['question']), cell)])
    data.insert(1, [Paragraph('<b>Answer</b>', cell), Paragraph(inline(ch['answer']), cell)])
    t = Table(data, colWidths=[24*mm, W - 24*mm])
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), PALE), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                           ('BOX', (0, 0), (-1, -1), .8, ACC), ('LINEBELOW', (0, 1), (-1, 1), .5, ACC),
                           ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3)]))
    return [t, Spacer(1, 10)]


# ------------------------------------------------------------------ assemble
story = [Spacer(1, 18*mm), Paragraph('Zeta folding and the critical line x = 1/2', h0),
         Paragraph('All results: folding conditions, hypothesis tests and GeoGebra constructions', h2), Spacer(1, 4),
         Paragraph('<b>Author:</b> Shaimaa Said Soltan<br/>'
                   '<b>AI assistance:</b> Claude (Anthropic), for calculations, code and document preparation.<br/>'
                   '<b>License:</b> CC BY 4.0 (text), MIT (code).<br/>'
                   '<b>Cite:</b> Soltan, Shaimaa Said. (2026). <i>Unfolding and torus geometry.</i> GitHub. '
                   'https://github.com/shaimaasultan/Unfolding-and-torus-geometry', body), Spacer(1, 6),
         Paragraph('This document collects every result of the folder <font name="Mono">zeta_folding_critical_line</font>. '
                   'It applies the folding/unfolding method of the model, whose Section 17.3 places the zeros of '
                   'Y = ℘′(ζ) on x = Re Y = 0, to the Riemann zeta function, and asks what makes the zeta zeros land on '
                   'x = 1/2. Each chapter is the text of one Markdown file of the folder and opens with a box naming its '
                   'Markdown, GeoGebra, script and data files (paths are relative to the folder; they are links when this '
                   'PDF is opened from inside it). Appendix A explains the four GeoGebra files; appendix B lists every file.',
                   body), Spacer(1, 6), Paragraph('Overview', h2)]
ov = [['Ch.', 'Question', 'Answer', 'Files']] + [
    [str(k + 1), ch['question'], ch['answer'], '`' + ch['md'] + '`<br/>' + '<br/>'.join('`' + g + '`' for g in ch['ggb'])]
    for k, ch in enumerate(CHAPTERS)]
data = [[Paragraph(inline(c) if j < 3 else re.sub(r'`([^`]+)`', lambda m: link(m.group(1), f'<font name="Mono" size="7">{m.group(1).split("/")[-1]}</font>'), c),
                   cellh if i == 0 else cell) for j, c in enumerate(r)] for i, r in enumerate(ov)]
t = Table(data, colWidths=[9*mm, 52*mm, 70*mm, W - 131*mm], repeatRows=1)
t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), ACC), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                       ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f3f6f8')]),
                       ('GRID', (0, 0), (-1, -1), .4, colors.HexColor('#c9d3db'))]))
story += [t, Spacer(1, 6), Paragraph(
    '<b>In one line.</b> The folds of ζ make x = 1/2 the only line on which the zeros can sit symmetrically; the '
    'model\'s phase h(S) is zeta\'s own unfolding phase and fixes how many zeros there are (one per half-turn); what '
    'puts every zero on the fold is the counting condition N₀(T) = N(T), verified here to T = 1000 and equivalent to '
    'the Riemann Hypothesis when required for every T. No result here proves the Riemann Hypothesis.', quote), PageBreak()]

toc = TableOfContents(); toc.levelStyles = [toc1, toc2]
story += [Paragraph('Contents', h1), toc, PageBreak()]

for k, ch in enumerate(CHAPTERS):
    lines = (ROOT/ch['md']).read_text(encoding='utf-8').splitlines()
    story.append(heading(f'{k + 1}. {ch["title"]}', h1, 0, f'ch{k + 1}'))
    story += filebox(ch)
    figs = ch['figs']
    story += render(lines, figs_before=figs if isinstance(figs, dict) else None)
    if isinstance(figs, list):
        for n_, (p, tx) in enumerate(figs):
            fl = figure(p, tx)
            if n_ == 0: fl = [KeepTogether([Paragraph('Figures', h2)] + fl)]
            story += fl
    story.append(PageBreak())

readme = (ROOT/'README.md').read_text(encoding='utf-8').splitlines()
story.append(heading('A. The GeoGebra files', h1, 0, 'appA'))
story.append(Paragraph('Open each file in GeoGebra Classic. Every file names Shaimaa Said Soltan as author and carries the '
                       'citation; each is generated by the script shown under it.', body))
starts = [i for i, l in enumerate(readme) if l.startswith('## GeoGebra:')]
for n, s0 in enumerate(starts):
    e0 = next((i for i in range(s0 + 1, len(readme)) if readme[i].startswith('## ')), len(readme))
    tt = readme[s0][len('## GeoGebra: '):]; story.append(heading('A.%d %s' % (n + 1, tt[:1].upper() + tt[1:]), h2, 1, f'appA{n}'))
    story += render(readme[s0 + 1:e0], skip_header=False)
story.append(PageBreak())
story.append(heading('B. File index', h1, 0, 'appB'))
c0 = next(i for i, l in enumerate(readme) if l.startswith('## Contents'))
tbl = [l for l in readme[c0 + 1:] if l.startswith('|')][:]
story.append(Paragraph('All paths are relative to the folder <font name="Mono">zeta_folding_critical_line</font>. The '
                       'original research folder <font name="Mono">_repo/unfolding</font> was only read; nothing there was changed. '
                       'This PDF is built by <font name="Mono">scripts/make_all_results_pdf.py</font>.', body))
story += table(tbl + ['| `ZETA_FOLDING_ALL_RESULTS.pdf` | This document: all results in one PDF (built by `scripts/make_all_results_pdf.py`) |'])
story.append(Paragraph('References', h2))
r0 = next(i for i, l in enumerate((ROOT/'REPORT.md').read_text(encoding='utf-8').splitlines()) if l.startswith('## References'))
story += render((ROOT/'REPORT.md').read_text(encoding='utf-8').splitlines()[r0 + 1:], skip_header=False)
story += [Paragraph('Riemann–von Mangoldt formula, Gram\'s law, Turing\'s method: Edwards (1974); Titchmarsh, E. C. (1986). '
                    '<i>The Theory of the Riemann Zeta-Function</i>, 2nd ed., Oxford. Large-scale verification: Gourdon (2004); '
                    'Platt, D., Trudgian, T. (2021), <i>Bull. LMS</i> 53, 792–797. Proportion on the line: Conrey, J. B. (1989), '
                    '<i>J. reine angew. Math.</i> 399, 1–26.', body)]

doc = Doc(str(OUT), pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=16*mm, bottomMargin=18*mm,
          title='Zeta folding and the critical line x = 1/2: all results', author='Shaimaa Said Soltan',
          subject='Folding conditions, hypothesis tests and GeoGebra constructions for the zeta zeros',
          creator='Shaimaa Said Soltan, with AI assistance from Claude (Anthropic)')
doc.multiBuild(story)
print(OUT, 'figures:', FIGNUM[0])
