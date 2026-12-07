"""Preserve and append the author's session screenshots without alteration."""
from pathlib import Path
import json
import shutil

import fitz
from reportlab.pdfgen import canvas
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader


SCREENSHOTS = [
    ('10718a0e-8d33-4669-a803-e42c31df8e4e', 'initial-e-to-e-frame',
     'Initial frame with amplitude exp(e)',
     'The original marked nodes are shown at S = 0 with the amplitude exp(e). The aligned positions provide the initial frame against which later phase cycles were compared. See Sections 1 and 9.'),
    ('55973c22-d4e0-4cee-8dc9-7f4802adffa9', 'logarithmic-formula-detail',
     'Detail of the logarithmic-phase formula',
     'This compact formula image introduced the logarithmic phase. The saved GeoGebra file resolved its typographical ambiguity: the intended phase factor uses the product S ln(S)/pi, rather than the power S raised to ln(S)/pi. See Section 8 and Appendix B.'),
    ('01c03094-3a15-4a54-abe8-58f31162c7f1', 'near-zero-phase-alignment',
     'Near the zero-phase reference',
     'At S = 3/pi, approximately 0.95493, the marked nodes appear nearly aligned. Their nonzero imaginary parts distinguish this view from the exact zero-phase state at S = 1. See Section 9.'),
    ('6a138515-028a-4af9-a375-25a3b8a84163', 'initial-shifted-frame-points',
     'Initial points shifted below the real-axis frame',
     'The added Z1-Z6 points illustrate vertical offsets -ie, -2ie and -3ie on the initial frame, at columns 9 and 10. They establish the chosen initial intersections before the later folding rule is specified. See Sections 7, 10 and 16.'),
    ('275f5a7e-34e7-44d7-b455-f3bcf374ead6', 'trial-rotating-offsets',
     'Intermediate rotating-offset construction',
     'At S = 1.1, added exponential offsets rotate the selected points. This is an intermediate construction from the discussion. Its separately rotated offsets must be distinguished from substituting the full complex preimage into the grid map. See Sections 10 and 16.'),
    ('823316a4-eca7-4852-a0f5-9aae6856b2ac', 'intended-intersection-red-arrow',
     'The intended moving intersection',
     'At S = 0.1, the red arrow identifies the intended grid intersection. The displayed trial Z1 is elsewhere because its attenuation exponent contains an extra i. The corrected earlier-sign value is approximately 45.637505413 - 10.983740660i. See Section 16.'),
    ('84c332df-49a9-414e-8157-b5312874b46c', 'target-and-trial-annotations',
     'Target intersection and trial point distinguished',
     'The additional yellow arrow marks the displayed trial Z1; the red arrow marks the intended intersection. Both annotations are preserved as supplied. This screenshot records the correction being requested, rather than the final corrected point. See Sections 10 and 16.'),
    ('36f07eb6-7ffa-4689-8ca7-b1ea532783d9', 'off-axis-points-during-folding',
     'Off-axis points during frame folding',
     'The snapshot at S approximately 0.41831 includes several added off-axis points near the transformed column. Points with the same preimage column A share centered angular phase while their centres and radii depend on B. See Sections 10-12.'),
    ('4e895331-2faa-40c3-9aa7-ec56f0e0bfe8', 'wide-view-larger-z2-cycle',
     'Wider view of the larger Z2 motion',
     'At S approximately 4.101855427, the wider coordinate range reveals Z2 at approximately -68.886969117 + 115.135641373i. This is the earlier growing-radius model: the angular cycle repeats while the radius changes. See Sections 11-12; the revised exact-return model begins in Section 13.'),
    ('a8b2d756-42b5-4438-af9f-454ca541815e', 'multiple-height-scales',
     'Shared column phase at several height scales',
     'At S = (pi + 6)/pi, approximately 2.90986, the expanded view displays Z1-Z5 across very different scales. The formula separates the fixed frame shifts, the B-dependent radii, and the common column phase. See Section 11 for the decomposition and Section 12 for row alignment.'),
    ('9f934c53-140b-4343-962a-ce262b8b3d56', 'earlier-near-sphere-half-omega',
     'Earlier near-sphere view at omega = 0.5',
     'With drive = 1 and t_c = 6.4, omega = 0.5 gives active m approximately 0.99914739 and eta approximately 0.00021320. The manual m_0 and eta_0 sliders are inactive. This is near the sphere endpoint, not an intrinsic threshold at omega = 1/2. See Section 20.3.'),
    ('a43f2f69-fa7c-468d-9b0e-b6865045b747', 'near-sphere-sequence-omega-07',
     'Inner-branch sequence: omega = 0.7',
     'The author-supplied sequence begins with drive = 1, t_c = 6.4 and omega = 0.7. Active m is approximately 0.61515147 and eta approximately 0.10784204. The computed meridian comparison uses the saved geometry defaults; the screenshot does not expose all geometry controls. See Sections 20.3-20.5.'),
    ('33868b45-d2fb-4c2f-9155-a7bb1a34eaf0', 'near-sphere-sequence-omega-06',
     'Inner-branch sequence: omega = 0.6',
     'At the same clock value, omega = 0.6 gives active m approximately 0.88293362 and eta approximately 0.03017726. In the saved-default meridian calculation this is already past axis contact; the exact contact panel in Figure 16 uses a separately calculated omega. See Sections 20.3-20.5.'),
    ('fa3494a4-14af-4d17-b69a-89800dc93917', 'near-sphere-sequence-omega-05',
     'Inner-branch sequence: omega = 0.5',
     'The final supplied view approaches the sphere branch: m is approximately 0.99914739 and eta approximately 0.00021320. At fixed t_c = 6.4, the exact first sphere value is omega = pi/6.4, approximately 0.4908738521. The schematic ) ( to )( to () describes the section appearance, not a regular topology change. See Sections 20.3-20.5.'),
    ('dc5cb71b-039f-4417-ade7-42a4cb1047a1', 'green-contour-projected-loop',
     'Green contour and its apparent projected loop',
     'The author-supplied view shows the green/teal branch of Re wp prime = 1/2 through the six fitted markers, with the other two lifts also visible. Different portions overlap in the viewing projection; the apparent small loop does not establish a finite spatial self-intersection. The gray pole is a separate limiting point. See Figure 18 and Sections 21.5-21.6.'),
    ('5e9f0440-7251-4232-bb9e-a307686e128d', 'first-zero-near-height',
     'Earlier near match to the first zero height',
     'At a = 0.34 and b = 0.39, the screenshot shows Y approximately 20.43131397 + 14.13339580 i. Its imaginary part is near the first zeta-zero height, but its real part is not 0.5. The independent x_c = 0.5 slider does not set Re Y. Sections 21.8-21.10 distinguish this observation from the later fitted full preimage and explain its torus angles. See Figure 19.'),
    ('f13cd913-41fd-4397-a28c-8c710a783705', 'winding-A5',
     'A = 5: five meridian turns per revolution',
     'Normal circular-torus mode with A = 5, B approximately pi and S = 9. The meridian phase q = A h makes five turns per revolution angle h advancing by 2pi. The endpoint is near the orange start; the exact common integer-A return is S approximately 8.988796730153. See Figure 8a and Sections 17.1-17.2.'),
    ('84413658-8568-4e72-b379-7d34f85dee29', 'winding-A4',
     'A = 4: four meridian turns per revolution',
     'At A = 4, the half-meridian step in h is pi/4 and the full-meridian step is pi/2. Full torus return also requires the revolution angle to return. Normal circular-torus mode, B approximately pi, S = 9. See Sections 17.1-17.2.'),
    ('f0e8a30b-76c1-4561-a097-77e8306c9643', 'winding-A3',
     'A = 3: three meridian turns per revolution',
     'At A = 3, the half-meridian step in h is pi/3 and the full-meridian step is 2pi/3. During h advancing by 2pi, three meridian turns and one revolution close together. The displayed S = 9 is slightly beyond the exact return. See Sections 17.1-17.2.'),
    ('2f08ae18-4ea2-441c-a621-321f8d2fca5a', 'winding-A2',
     'A = 2: two meridian turns per revolution',
     'At A = 2, the half-meridian step in h is pi/2 and the full-meridian step is pi. A full meridian turn alone does not return the lifted point to the orange torus start; the revolution angle must also close. Normal mode, S = 9. See Sections 17.1-17.2.'),
    ('7d692037-5df4-4a46-86d7-e98fd3b6152d', 'winding-A1',
     'A = 1: one meridian turn per revolution',
     'At A = 1, meridian and revolution angles advance at equal rates. Both return at h = 2pi, corresponding to S approximately 8.988796730153 from S = 1. The displayed S = 9 gives a near return. B approximately pi; normal circular-torus mode. See Sections 17.1-17.2.'),
]


def append_screenshot_appendix(destination, root):
    destination, root = Path(destination), Path(root)
    assets = root / 'assets' / 'session-screenshots'
    assets.mkdir(parents=True, exist_ok=True)
    tmp = root / 'tmp' / 'pdfs' / 'screenshot-appendix'
    tmp.mkdir(parents=True, exist_ok=True)
    original_pages = len(fitz.open(destination))
    appendix_path = tmp / 'Appendix_C_Screenshots.pdf'
    page_width, page_height = 792, 612
    pdf = canvas.Canvas(str(appendix_path), pagesize=(page_width, page_height))
    pdf.setTitle("Appendix C - Author's GeoGebra screenshots")
    pdf.setAuthor('Shaimaa Said Soltan')
    caption_style = ParagraphStyle('ScreenshotCaption', fontName='TNR', fontSize=10.5,
                                   leading=13.2, textColor=HexColor('#303030'))
    manifest = []
    for n, (identifier, stem, title, caption) in enumerate(SCREENSHOTS, 1):
        source = Path('C:/Users/shaim/AppData/Local/Temp') / f'codex-clipboard-{identifier}.png'
        target = assets / f'{n:02}-{stem}.png'
        if not target.exists():
            if not source.exists():
                raise FileNotFoundError(f'Missing author screenshot: {source}')
            shutil.copy2(source, target)
        image = ImageReader(str(target))
        width, height = image.getSize()
        heading = "Appendix C. Author's GeoGebra screenshots" if n == 1 else "Author's GeoGebra screenshots (continued)"
        pdf.setFillColor(HexColor('#202020'))
        pdf.setFont('TNRB', 16)
        pdf.drawString(36, page_height-35, heading)
        pdf.setFont('TNRB', 12)
        pdf.drawString(36, page_height-58, f'C.{n}. {title}')
        available_width, available_height = 720, 424
        scale = min(available_width/width, available_height/height)
        if n == 2:
            scale = min(460/width, available_height/height)
        draw_width, draw_height = width*scale, height*scale
        left = (page_width-draw_width)/2
        bottom = 112 + (available_height-draw_height)/2
        pdf.drawImage(image, left, bottom, width=draw_width, height=draw_height,
                      preserveAspectRatio=True, mask='auto')
        para = Paragraph(f'<b>Screenshot C.{n}.</b> {caption}', caption_style)
        _, paragraph_height = para.wrap(720, 80)
        para.drawOn(pdf, 36, 91-paragraph_height)
        if n == 2:
            transcription = Paragraph(
                '<b>Confirmed formula:</b> a(x) = -ex + exp[pi - ix S ln(S)/pi].<br/>'
                'The screenshot is reproduced at a larger display size without altering its pixels.',
                caption_style)
            _, th = transcription.wrap(640, 100)
            transcription.drawOn(pdf, 76, bottom-35-th)
        pdf.setStrokeColor(HexColor('#d0d0d0'));pdf.setLineWidth(.5)
        pdf.line(36, 35, 756, 35)
        pdf.setFont('TNR', 9);pdf.setFillColor(HexColor('#555555'))
        pdf.drawString(36, 22, 'Unfolding and torus geometry | Author-supplied screenshot, reproduced unaltered')
        pdf.drawRightString(756, 22, str(original_pages+n))
        pdf.showPage()
        manifest.append(dict(id=f'C.{n}', title=title, source_filename=source.name,
                             preserved_file=target.relative_to(root).as_posix(),
                             width=width, height=height, caption=caption))
    pdf.save()
    (assets/'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    merged = tmp/'with-screenshot-appendix.pdf'
    with fitz.open(destination) as main, fitz.open(appendix_path) as appendix:
        main.insert_pdf(appendix)
        main.save(merged)
    shutil.copy2(merged, destination)
