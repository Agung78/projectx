#!/usr/bin/env python3
"""
Kyron Engineering Technology Solutions — Founder Business Cards (SG 90 x 54 mm)
Generates digital (exact trim) and print-ready (3 mm bleed + crop marks) PDFs,
plus 300+ DPI preview PNGs and a presentation showcase composite.
"""

import math
from pathlib import Path
import numpy as np
import pymupdf
from PIL import Image, ImageDraw, ImageFilter
from reportlab.graphics import renderPDF
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

BASE_DIR = Path(__file__).resolve().parent.parent
FONTS_DIR = BASE_DIR / "fonts"
HERO_ASSET = BASE_DIR / "assets" / "Gemini_Generated_Image_09cb56cc56459ceb.jpeg"
OUT_DIR = BASE_DIR / "name-cards"
PREVIEW_DIR = OUT_DIR / "preview"

# Dimensions (SG standard 90 x 54 mm)
TRIM_W = 90.0 * mm
TRIM_H = 54.0 * mm
BLEED = 3.0 * mm
PRINT_MARGIN = 5.0 * mm  # space outside bleed for crop marks
SHEET_W = TRIM_W + 2 * (BLEED + PRINT_MARGIN)  # 106 mm
SHEET_H = TRIM_H + 2 * (BLEED + PRINT_MARGIN)  # 70 mm
SAFE = 7.0 * mm

# Brand Palette (from kyronengineering.com & build_profile.py)
NAVY_DEEP = colors.HexColor("#0a1e36")
NAVY_DEEP_RGB = (10, 30, 54)
NAVY = colors.HexColor("#0f2a4a")
NAVY_MID = colors.HexColor("#17375e")
SLATE = colors.HexColor("#1f2933")
GREY = colors.HexColor("#526071")
GREY_MUTED = colors.HexColor("#7b8a9c")
TEAL = colors.HexColor("#00C49F")
TEAL_DARK = colors.HexColor("#00856b")
LINE = colors.HexColor("#dce3ec")
GRID_LINE = colors.HexColor("#e8eef6")
WHITE = colors.HexColor("#ffffff")
PAPER_BG = colors.HexColor("#f5f8fd")
PAPER_RGB = (245, 248, 253)

# Tinted light foregrounds for dark navy surfaces
ON_DARK_PRIMARY = colors.HexColor("#f1f5f9")
ON_DARK_BODY = colors.HexColor("#d5e2f2")
ON_DARK_MUTED = colors.HexColor("#9db2cc")

FOUNDERS = [
    {
        "slug": "vanezza",
        "filename": "Vanezza_Angelica",
        "first": "Vanezza",
        "last": "Angelica A",
        "name": "Vanezza Angelica A",
        "role": "Co-Founder & CEO",
        "email": "vanezza@kyronengineering.com",
        "phone": "+62-812-3853-3523",
        "web": "kyronengineering.com",
        "linkedin_display": "linkedin.com/in/vanezzaangelica",
        "linkedin_url": "https://www.linkedin.com/in/vanezzaangelica/",
    },
    {
        "slug": "agung",
        "filename": "Agung_Denisa",
        "first": "Agung",
        "last": "Denisa",
        "name": "Agung Denisa",
        "role": "Co-Founder & CTO",
        "email": "agung@kyronengineering.com",
        "phone": "+62-822-9815-6196",
        "web": "kyronengineering.com",
        "linkedin_display": "linkedin.com/in/agung78",
        "linkedin_url": "https://www.linkedin.com/in/agung78/",
    },
]


def register_fonts():
    """Register Plus Jakarta Sans & JetBrains Mono static TTFs from ../fonts/."""
    font_map = {
        "sans": ("PlusJakartaSans-Regular.ttf", "Jakarta-Regular"),
        "sans_med": ("PlusJakartaSans-Medium.ttf", "Jakarta-Medium"),
        "sans_semi": ("PlusJakartaSans-SemiBold.ttf", "Jakarta-SemiBold"),
        "sans_bold": ("PlusJakartaSans-Bold.ttf", "Jakarta-Bold"),
        "mono": ("JetBrainsMono-Regular.ttf", "JetBrains-Regular"),
        "mono_med": ("JetBrainsMono-Medium.ttf", "JetBrains-Medium"),
        "mono_bold": ("JetBrainsMono-SemiBold.ttf", "JetBrains-SemiBold"),
    }
    registered = {}
    for key, (filename, font_name) in font_map.items():
        path = FONTS_DIR / filename
        if not path.exists():
            raise FileNotFoundError(f"Missing required font: {path}")
        pdfmetrics.registerFont(TTFont(font_name, str(path)))
        registered[key] = font_name
    return registered


FONTS = register_fonts()


def draw_k_mark(c, x, y_bottom, size, dark_bg=False):
    """Exact Kyron K-mark from kyronengineering.com SVG (100x100 viewBox)."""
    s = size / 100.0
    mark_color = WHITE if dark_bg else NAVY

    def pt(sx, sy):
        return x + sx * s, y_bottom + (100.0 - sy) * s

    def draw_poly(pts, fill_col):
        c.saveState()
        c.setFillColor(fill_col)
        p = c.beginPath()
        x0, y0 = pt(*pts[0])
        p.moveTo(x0, y0)
        for sx, sy in pts[1:]:
            px, py = pt(sx, sy)
            p.lineTo(px, py)
        p.close()
        c.drawPath(p, stroke=0, fill=1)
        c.restoreState()

    draw_poly([(9.13, 6.2), (30.87, 6.2), (30.87, 66.41), (0, 97.5), (9.13, 81.2)], mark_color)
    draw_poly([(30.65, 84.24), (30.65, 97.5), (19.78, 97.5)], mark_color)
    draw_poly([(30.43, 43.8), (64.35, 6.2), (90.87, 6.2), (30.43, 66.85)], mark_color)
    draw_poly([(73.48, 33.59), (62.17, 53.8), (95, 97.5), (68.04, 97.5), (44.78, 66.41)], mark_color)
    draw_poly([(100, 2.28), (19.78, 97.72), (4.57, 97.72)], TEAL)


def draw_wordmark(c, x, y_bottom, mark_size=20, dark_bg=False):
    draw_k_mark(c, x, y_bottom, mark_size, dark_bg=dark_bg)
    tx = x + mark_size + 8.5
    ty = y_bottom + mark_size * 0.27
    font_size = mark_size * 0.65
    c.saveState()
    c.setFont(FONTS["sans_bold"], font_size)
    c.setFillColor(WHITE if dark_bg else NAVY)
    c.drawString(tx, ty, "Kyron")
    kw = c.stringWidth("Kyron ", FONTS["sans_bold"], font_size)
    c.setFont(FONTS["sans"], font_size)
    c.setFillColor(ON_DARK_BODY if dark_bg else SLATE)
    c.drawString(tx + kw, ty, "Engineering")
    c.restoreState()


def draw_stacked_wordmark(c, cx, cy, mark_size=26.0, font_size=10.5, gap=8.5, dark_bg=False):
    """Draw K-mark centered above 'Kyron Engineering' wordmark around (cx, cy)."""
    c.saveState()
    kw = c.stringWidth("Kyron ", FONTS["sans_bold"], font_size)
    ew = c.stringWidth("Engineering", FONTS["sans"], font_size)
    total_w = kw + ew
    cap_h = font_size * 0.72
    total_h = mark_size + gap + cap_h

    text_y = cy - total_h / 2.0
    mark_y = text_y + cap_h + gap

    draw_k_mark(c, cx - mark_size / 2.0, mark_y, mark_size, dark_bg=dark_bg)

    tx = cx - total_w / 2.0
    c.setFont(FONTS["sans_bold"], font_size)
    c.setFillColor(WHITE if dark_bg else NAVY)
    c.drawString(tx, text_y, "Kyron")

    c.setFont(FONTS["sans"], font_size)
    c.setFillColor(ON_DARK_BODY if dark_bg else SLATE)
    c.drawString(tx + kw, text_y, "Engineering")
    c.restoreState()


def draw_corners(c, x, y_bottom, w, h, size=5, color=NAVY, lw=0.9):
    """Restrained top-left and bottom-right architectural registration marks."""
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(lw)
    y_top = y_bottom + h
    c.line(x, y_top, x + size, y_top)
    c.line(x, y_top, x, y_top - size)
    x_right = x + w
    c.line(x_right, y_bottom, x_right - size, y_bottom)
    c.line(x_right, y_bottom, x_right, y_bottom + size)
    c.restoreState()


def draw_tracked_string(c, x, y, text, font_name, font_size, color, tracking=0.0, align="left"):
    """Draw string with exact character tracking in points."""
    c.saveState()
    c.setFont(font_name, font_size)
    c.setFillColor(color)
    if tracking == 0.0:
        if align == "right":
            c.drawRightString(x, y, text)
        elif align == "center":
            c.drawCentredString(x, y, text)
        else:
            c.drawString(x, y, text)
        c.restoreState()
        return

    widths = [c.stringWidth(ch, font_name, font_size) for ch in text]
    total_w = sum(widths) + tracking * max(len(text) - 1, 0)
    cx = x
    if align == "right":
        cx = x - total_w
    elif align == "center":
        cx = x - total_w / 2.0
    for ch, w in zip(text, widths):
        c.drawString(cx, y, ch)
        cx += w + tracking
    c.restoreState()


def draw_crop_marks(c, ox, oy):
    """Draw crisp 0.35 pt trim crop marks offset 2 mm outside the bleed/trim edge."""
    c.saveState()
    c.setStrokeColor(colors.black)
    c.setLineWidth(0.35)
    offset = 2.0 * mm + BLEED
    mark_len = 4.0 * mm

    # Four trim corners: (ox, oy), (ox+TRIM_W, oy), (ox, oy+TRIM_H), (ox+TRIM_W, oy+TRIM_H)
    for tx, sx in [(ox, -1), (ox + TRIM_W, 1)]:
        for ty, sy in [(oy, -1), (oy + TRIM_H, 1)]:
            # Horizontal mark
            c.line(tx + sx * offset, ty, tx + sx * (offset + mark_len), ty)
            # Vertical mark
            c.line(tx, ty + sy * offset, tx, ty + sy * (offset + mark_len))
    c.restoreState()


_IMG_CACHE = {}


def get_front_navy_reader():
    """Convert Gemini_Generated_Image_09cb56cc56459ceb.jpeg into a dark-navy architectural schematic on NAVY_DEEP."""
    if "front_navy" in _IMG_CACHE:
        return _IMG_CACHE["front_navy"], _IMG_CACHE["front_navy_aspect"]

    im = Image.open(HERO_ASSET).convert("RGB")
    w, h = im.size
    crop = im.crop((0, int(h * 0.22), w, int(h * 0.78)))
    iw, ih = crop.size
    arr = np.array(crop, dtype=np.float32) / 255.0

    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    ink = np.clip((0.955 - lum) / 0.85, 0.0, 1.0)
    teal = np.clip((g - r) / 0.28, 0.0, 1.0)

    bg = np.array(NAVY_DEEP_RGB, dtype=np.float32)
    steel = np.array([62.0, 118.0, 172.0], dtype=np.float32)
    teal_rgb = np.array([18.0, 212.0, 176.0], dtype=np.float32)

    out = (
        bg[None, None, :]
        + (steel - bg)[None, None, :] * ((ink ** 0.85) * 0.62)[:, :, None]
        + (teal_rgb - bg)[None, None, :] * (teal * 0.82)[:, :, None]
    )

    # Cosine-feather left 46% and top/bottom 8% into NAVY_DEEP_RGB for seamless placement
    ax = np.ones(iw, dtype=np.float32)
    ay = np.ones(ih, dtype=np.float32)
    fade_l = int(iw * 0.46)
    fade_tb = int(ih * 0.08)

    ax[:fade_l] = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, fade_l, dtype=np.float32))
    ay[:fade_tb] = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, fade_tb, dtype=np.float32))
    ay[-fade_tb:] = 0.5 - 0.5 * np.cos(np.linspace(np.pi, 0, fade_tb, dtype=np.float32))

    alpha = ay[:, None] * ax[None, :]
    blended = np.clip(out * alpha[:, :, None] + bg[None, None, :] * (1.0 - alpha[:, :, None]), 0, 255).astype(np.uint8)
    reader = ImageReader(Image.fromarray(blended, mode="RGB"))
    aspect = iw / float(ih)
    _IMG_CACHE["front_navy"] = reader
    _IMG_CACHE["front_navy_aspect"] = aspect
    return reader, aspect


def draw_card_front(c, ox, oy, with_bleed=False):
    """Front Face: Deep Architectural Navy (#0a1e36) + Blueprint Schematic + Brand Premise."""
    bx = ox - BLEED if with_bleed else ox
    by = oy - BLEED if with_bleed else oy
    bw = TRIM_W + (2 * BLEED if with_bleed else 0)
    bh = TRIM_H + (2 * BLEED if with_bleed else 0)

    # Full-bleed deep architectural navy ground
    c.saveState()
    c.setFillColor(NAVY_DEEP)
    c.rect(bx, by, bw, bh, stroke=0, fill=1)
    c.restoreState()

    # Isometric architectural blueprint schematic on the right ~62% of the card
    c.saveState()
    clip = c.beginPath()
    clip.rect(bx, by, bw, bh)
    c.clipPath(clip, stroke=0, fill=0)
    reader, aspect = get_front_navy_reader()
    art_h = bh
    art_w = art_h * aspect
    art_x = (bx + bw) - art_w
    art_y = by
    c.drawImage(reader, art_x, art_y, width=art_w, height=art_h, mask="auto")
    c.restoreState()

    # Top-left wordmark (white/teal K-mark + Kyron Engineering)
    mark_size = 17.0
    mark_y = oy + TRIM_H - SAFE - mark_size
    draw_wordmark(c, ox + SAFE, mark_y, mark_size=mark_size, dark_bg=True)

    # Bottom-left Pillar Signature + website URL
    draw_tracked_string(
        c,
        ox + SAFE,
        oy + SAFE + 8.5,
        "WE BUILD  ·  WE TEACH  ·  YOU OWN.",
        FONTS["mono_med"],
        4.7,
        TEAL,
        tracking=0.45,
        align="left",
    )
    draw_tracked_string(
        c,
        ox + SAFE,
        oy + SAFE + 0.5,
        "www.kyronengineering.com",
        FONTS["mono_med"],
        4.2,
        WHITE,
        tracking=0.4,
        align="left",
    )


def build_vcard(founder):
    """Build compact valid vCard 3.0 payload for crisp QR scanning."""
    linkedin = founder["linkedin_url"].rstrip("/")
    return "\n".join(
        [
            "BEGIN:VCARD",
            "VERSION:3.0",
            f"N:{founder['last']};{founder['first']};;;",
            f"FN:{founder['name']}",
            "ORG:Kyron Engineering",
            f"TITLE:{founder['role']}",
            f"TEL;TYPE=CELL:{founder['phone']}",
            f"EMAIL;TYPE=WORK:{founder['email']}",
            "URL:https://kyronengineering.com",
            f"X-SOCIALPROFILE;type=linkedin:{linkedin}",
            "END:VCARD",
        ]
    )


def draw_qr_box(c, x, y, box_size, qr_size, vcard):
    """Render a crisp vector QR code inside a bordered quiet-zone box."""
    c.saveState()
    c.setFillColor(WHITE)
    c.setStrokeColor(LINE)
    c.setLineWidth(0.45)
    c.rect(x, y, box_size, box_size, stroke=1, fill=1)
    c.restoreState()

    draw_corners(c, x, y, box_size, box_size, size=4.0, color=NAVY, lw=0.85)

    qr = QrCodeWidget(vcard, barFillColor=NAVY, barBorder=0, barLevel="L")
    bounds = qr.getBounds()
    bw = bounds[2] - bounds[0]
    bh = bounds[3] - bounds[1]
    d = Drawing(qr_size, qr_size, transform=[qr_size / bw, 0, 0, qr_size / bh, 0, 0])
    d.add(qr)
    pad = (box_size - qr_size) / 2.0
    renderPDF.draw(d, c, x + pad, y + pad)


def draw_vector_grid(c, bx, by, bw, bh, cx, cy, step=7.5 * mm):
    """Draw a subtle full-bleed 30-degree isometric vector drafting grid centered on (cx, cy)."""
    c.saveState()
    clip = c.beginPath()
    clip.rect(bx, by, bw, bh)
    c.clipPath(clip, stroke=0, fill=0)

    c.setStrokeColor(GRID_LINE)
    c.setLineWidth(0.25)

    slope = math.tan(math.radians(30.0))
    dx = step * math.cos(math.radians(30.0))

    # Vertical lines aligned to isometric diamond intersections
    x = cx
    while x <= bx + bw:
        c.line(x, by, x, by + bh)
        x += dx
    x = cx - dx
    while x >= bx:
        c.line(x, by, x, by + bh)
        x -= dx

    # +30° and -30° isometric lines
    x0 = bx
    x1 = bx + bw
    y_span = bh + slope * bw
    n_max = int(math.ceil(y_span / step)) + 2
    for n in range(-n_max, n_max + 1):
        yc = cy + n * step
        c.line(x0, yc + slope * (x0 - cx), x1, yc + slope * (x1 - cx))
        c.line(x0, yc - slope * (x0 - cx), x1, yc - slope * (x1 - cx))

    c.restoreState()


def draw_card_back(c, ox, oy, founder, with_bleed=False):
    """Back Face: Crisp Blueprint Paper (#f5f8fd) Contact Side with Vector Drafting Grid."""
    bx = ox - BLEED if with_bleed else ox
    by = oy - BLEED if with_bleed else oy
    bw = TRIM_W + (2 * BLEED if with_bleed else 0)
    bh = TRIM_H + (2 * BLEED if with_bleed else 0)

    # Full-bleed blueprint paper background
    c.saveState()
    c.setFillColor(PAPER_BG)
    c.rect(bx, by, bw, bh, stroke=0, fill=1)
    c.restoreState()

    # Subtle full-bleed 30° isometric vector drafting grid (zero raster seams or stray marks)
    draw_vector_grid(c, bx, by, bw, bh, ox + TRIM_W / 2.0, oy + TRIM_H / 2.0, step=7.5 * mm)

    # Top row: Founder name & role (left) + K-mark (right)
    y_name = oy + TRIM_H - SAFE - 11.5
    y_role = y_name - 12.5

    c.saveState()
    c.setFont(FONTS["sans_bold"], 13.5)
    c.setFillColor(NAVY)
    c.drawString(ox + SAFE, y_name, founder["name"])

    c.setFont(FONTS["sans_semi"], 7.4)
    c.setFillColor(TEAL_DARK)
    c.drawString(ox + SAFE, y_role, founder["role"])
    c.restoreState()

    # K-mark top-aligned with name cap height
    draw_k_mark(c, ox + TRIM_W - SAFE - 14.5, y_name - 2.5, size=14.5, dark_bg=False)

    # QR box geometry (bottom-right)
    qr_box_size = 56.0
    qr_size = 48.0
    qr_x = ox + TRIM_W - SAFE - qr_box_size

    # Editorial precision divider: 20pt teal cap + hairline spanning left column
    y_div = y_role - 9.0
    div_end_x = qr_x - 12.0
    c.saveState()
    c.setStrokeColor(TEAL)
    c.setLineWidth(1.2)
    c.line(ox + SAFE, y_div, ox + SAFE + 20.0, y_div)
    c.setStrokeColor(LINE)
    c.setLineWidth(0.5)
    c.line(ox + SAFE + 20.0, y_div, div_end_x, y_div)
    c.restoreState()

    # Contact block geometry & vertical center (4 rows, 12.8 pt pitch)
    y_row0 = y_div - 15.7
    y_row3 = y_row0 - 3 * 12.8
    contact_cy = (y_row3 + (y_row0 + 5.0)) / 2.0

    # Bottom-right QR block vertically centered with the 4 contact rows
    qr_label_gap = 8.0
    qr_label_y = contact_cy - (qr_box_size + qr_label_gap) / 2.0
    qr_y = qr_label_y + qr_label_gap
    draw_qr_box(c, qr_x, qr_y, qr_box_size, qr_size, build_vcard(founder))

    draw_tracked_string(
        c,
        qr_x + qr_box_size / 2.0,
        qr_label_y,
        "SAVE CONTACT",
        FONTS["mono_med"],
        4.5,
        GREY,
        tracking=0.45,
        align="center",
    )

    # Contact block (4 rows, 12.8 pt pitch)
    rows = [
        ("MAIL", founder["email"], FONTS["sans_med"]),
        ("TEL", founder["phone"], FONTS["sans_med"]),
        ("WEB", founder["web"], FONTS["sans"]),
        ("IN", founder["linkedin_display"], FONTS["sans"]),
    ]
    label_x = ox + SAFE
    val_x = ox + SAFE + 21.5
    max_val_w = qr_x - val_x - 12.0

    for idx, (label, val, val_font) in enumerate(rows):
        ry = y_row0 - idx * 12.8
        val_w = c.stringWidth(val, val_font, 7.0)
        if val_w > max_val_w:
            raise ValueError(
                f"Contact row '{val}' ({val_w:.1f} pt) exceeds available width ({max_val_w:.1f} pt)"
            )
        draw_tracked_string(
            c,
            label_x,
            ry + 0.4,
            label,
            FONTS["mono_bold"],
            5.2,
            GREY_MUTED,
            tracking=0.3,
            align="left",
        )
        c.saveState()
        c.setFont(val_font, 7.0)
        c.setFillColor(SLATE)
        c.drawString(val_x, ry, val)
        c.restoreState()


def generate_pdfs():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Digital exact-trim PDFs (2 pages each)
    for founder in FOUNDERS:
        pdf_path = OUT_DIR / f"Kyron_Card_{founder['filename']}.pdf"
        c = canvas.Canvas(str(pdf_path), pagesize=(TRIM_W, TRIM_H))
        c.setTitle(f"Kyron Engineering — {founder['name']} Business Card")
        c.setAuthor("Kyron Engineering")

        draw_card_front(c, 0, 0, with_bleed=False)
        c.showPage()
        draw_card_back(c, 0, 0, founder, with_bleed=False)
        c.showPage()
        c.save()

    # 2. Individual Print-ready PDFs (3 mm bleed + crop marks on 106 x 70 mm sheet)
    ox = BLEED + PRINT_MARGIN
    oy = BLEED + PRINT_MARGIN
    for founder in FOUNDERS:
        pdf_path = OUT_DIR / f"Kyron_Card_{founder['filename']}_Print.pdf"
        c = canvas.Canvas(str(pdf_path), pagesize=(SHEET_W, SHEET_H))
        c.setTitle(f"Kyron Engineering — {founder['name']} Business Card (Print Ready)")
        c.setAuthor("Kyron Engineering")

        draw_card_front(c, ox, oy, with_bleed=True)
        draw_crop_marks(c, ox, oy)
        c.showPage()

        draw_card_back(c, ox, oy, founder, with_bleed=True)
        draw_crop_marks(c, ox, oy)
        c.showPage()
        c.save()

    # 3. Combined 4-page Print-ready PDF
    all_print_path = OUT_DIR / "Kyron_Founder_Cards_All_Print.pdf"
    c = canvas.Canvas(str(all_print_path), pagesize=(SHEET_W, SHEET_H))
    c.setTitle("Kyron Engineering — Founder Business Cards (All Print Ready)")
    c.setAuthor("Kyron Engineering")
    for founder in FOUNDERS:
        draw_card_front(c, ox, oy, with_bleed=True)
        draw_crop_marks(c, ox, oy)
        c.showPage()
        draw_card_back(c, ox, oy, founder, with_bleed=True)
        draw_crop_marks(c, ox, oy)
        c.showPage()
    c.save()


def render_previews():
    """Render 360 DPI PNG previews of all card faces + 1 print sheet + showcase composite."""
    zoom = 360.0 / 72.0  # 5x = 360 DPI (~1276 x 765 px per card)
    mat = pymupdf.Matrix(zoom, zoom)

    rendered_cards = {}
    for founder in FOUNDERS:
        pdf_path = OUT_DIR / f"Kyron_Card_{founder['filename']}.pdf"
        doc = pymupdf.open(str(pdf_path))
        for page_idx, face in enumerate(["front", "back"]):
            pix = doc[page_idx].get_pixmap(matrix=mat, alpha=False)
            out_png = PREVIEW_DIR / f"{founder['slug']}_{face}.png"
            pix.save(str(out_png))
            rendered_cards[(founder["slug"], face)] = Image.open(out_png).convert("RGBA")
        doc.close()

    # Also render print-bleed pages (Agung front & back) to verify crop marks & bleed
    print_doc = pymupdf.open(str(OUT_DIR / "Kyron_Card_Agung_Denisa_Print.pdf"))
    print_doc[0].get_pixmap(matrix=mat, alpha=False).save(str(PREVIEW_DIR / "print_bleed_front_sample.png"))
    print_doc[1].get_pixmap(matrix=mat, alpha=False).save(str(PREVIEW_DIR / "print_bleed_sample.png"))
    print_doc.close()

    # Build presentation showcase composite (2x2 grid on soft neutral surface)
    sample_img = rendered_cards[("vanezza", "front")]
    cw, ch = sample_img.size
    pad_x = 120
    pad_y = 120
    gap_x = 90
    gap_y = 90
    canvas_w = pad_x * 2 + cw * 2 + gap_x
    canvas_h = pad_y * 2 + ch * 2 + gap_y

    bg = Image.new("RGBA", (canvas_w, canvas_h), (238, 242, 247, 255))

    def paste_with_shadow(base, card_img, x, y):
        # Soft realistic shadow
        shadow = Image.new("RGBA", (cw + 80, ch + 80), (0, 0, 0, 0))
        sdraw = ImageDraw.Draw(shadow)
        sdraw.rectangle([40, 40, 40 + cw, 40 + ch], fill=(15, 42, 74, 42))
        shadow = shadow.filter(ImageFilter.GaussianBlur(radius=18))
        base.alpha_composite(shadow, (x - 40, y - 24))
        base.alpha_composite(card_img, (x, y))

    paste_with_shadow(bg, rendered_cards[("vanezza", "front")], pad_x, pad_y)
    paste_with_shadow(bg, rendered_cards[("vanezza", "back")], pad_x + cw + gap_x, pad_y)
    paste_with_shadow(bg, rendered_cards[("agung", "front")], pad_x, pad_y + ch + gap_y)
    paste_with_shadow(bg, rendered_cards[("agung", "back")], pad_x + cw + gap_x, pad_y + ch + gap_y)

    bg.convert("RGB").save(str(PREVIEW_DIR / "founders_cards_showcase.png"), quality=95)


def verify_outputs():
    """Verify PDF page dimensions in mm."""
    for founder in FOUNDERS:
        d = pymupdf.open(str(OUT_DIR / f"Kyron_Card_{founder['filename']}.pdf"))
        assert len(d) == 2
        for p in d:
            w_mm = p.rect.width / mm
            h_mm = p.rect.height / mm
            assert abs(w_mm - 90.0) < 0.05 and abs(h_mm - 54.0) < 0.05, f"Bad trim: {w_mm}x{h_mm}"
        d.close()

        dp = pymupdf.open(str(OUT_DIR / f"Kyron_Card_{founder['filename']}_Print.pdf"))
        assert len(dp) == 2
        for p in dp:
            w_mm = p.rect.width / mm
            h_mm = p.rect.height / mm
            assert abs(w_mm - 106.0) < 0.05 and abs(h_mm - 70.0) < 0.05, f"Bad sheet: {w_mm}x{h_mm}"
        dp.close()

    da = pymupdf.open(str(OUT_DIR / "Kyron_Founder_Cards_All_Print.pdf"))
    assert len(da) == 4
    da.close()
    print("All PDFs and previews generated and verified successfully.")


if __name__ == "__main__":
    generate_pdfs()
    render_previews()
    verify_outputs()
