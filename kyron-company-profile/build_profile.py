#!/usr/bin/env python3
"""
Kyron Engineering Technology Solutions — Company Profile 2026
10-page A4 Portrait Editorial PDF built with ReportLab, matching kyronengineering.com.
"""

from pathlib import Path
import numpy as np
from PIL import Image
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph

BASE_DIR = Path("/Users/heyrcg/Documents/Works/kyron-company-profile")
ASSETS_DIR = BASE_DIR / "assets"
FONTS_DIR = BASE_DIR / "fonts"
OUT_PDF = BASE_DIR / "Kyron_Engineering_Company_Profile_2026.pdf"

PAGE_W, PAGE_H = A4  # 595.27 x 841.89 pt
MARGIN_X = 48.0
CONTENT_W = PAGE_W - 2 * MARGIN_X  # 499.27 pt
PROSE_W = 384.0  # ~60-66ch editorial reading measure for full-page intros

# Brand Palette (from kyronengineering.com)
NAVY = colors.HexColor("#0f2a4a")
NAVY_DEEP = colors.HexColor("#0a1e36")
NAVY_MID = colors.HexColor("#17375e")
SLATE = colors.HexColor("#1f2933")
GREY = colors.HexColor("#526071")
GREY_MUTED = colors.HexColor("#7b8a9c")
BLUE = colors.HexColor("#0042ac")
BLUE_SOFT = colors.HexColor("#edf3fe")
TEAL = colors.HexColor("#00C49F")
TEAL_DARK = colors.HexColor("#00856b")
TEAL_SOFT = colors.HexColor("#eafaf6")
MIST = colors.HexColor("#f4f7fb")
LINE = colors.HexColor("#dce3ec")
LINE_STRONG = colors.HexColor("#c3cfde")
WHITE = colors.HexColor("#ffffff")

# Tinted light foregrounds for dark navy surfaces (never flat gray on dark)
ON_DARK_PRIMARY = colors.HexColor("#f1f5f9")
ON_DARK_BODY = colors.HexColor("#d5e2f2")
ON_DARK_MUTED = colors.HexColor("#9db2cc")


def register_fonts():
    """Register authentic Plus Jakarta Sans & JetBrains Mono static TTFs + font families."""
    sans_reg = "Helvetica"
    sans_med = "Helvetica"
    sans_semi = "Helvetica-Bold"
    sans_bold = "Helvetica-Bold"
    mono_reg = "Courier"
    mono_med = "Courier"
    mono_semi = "Courier-Bold"

    j_reg = FONTS_DIR / "PlusJakartaSans-Regular.ttf"
    j_med = FONTS_DIR / "PlusJakartaSans-Medium.ttf"
    j_semi = FONTS_DIR / "PlusJakartaSans-SemiBold.ttf"
    j_bold = FONTS_DIR / "PlusJakartaSans-Bold.ttf"

    m_reg = FONTS_DIR / "JetBrainsMono-Regular.ttf"
    m_med = FONTS_DIR / "JetBrainsMono-Medium.ttf"
    m_semi = FONTS_DIR / "JetBrainsMono-SemiBold.ttf"

    if j_reg.exists() and j_bold.exists():
        pdfmetrics.registerFont(TTFont("Jakarta-Regular", str(j_reg)))
        pdfmetrics.registerFont(TTFont("Jakarta-Bold", str(j_bold)))
        sans_reg = "Jakarta-Regular"
        sans_bold = "Jakarta-Bold"

        if j_med.exists():
            pdfmetrics.registerFont(TTFont("Jakarta-Medium", str(j_med)))
            sans_med = "Jakarta-Medium"
        else:
            sans_med = sans_reg

        if j_semi.exists():
            pdfmetrics.registerFont(TTFont("Jakarta-SemiBold", str(j_semi)))
            sans_semi = "Jakarta-SemiBold"
        else:
            sans_semi = sans_bold

        # Enable <b>...</b> tags inside ReportLab Paragraphs to resolve to SemiBold / Bold cleanly
        pdfmetrics.registerFontFamily(
            "Jakarta-Regular",
            normal="Jakarta-Regular",
            bold=sans_semi,
            italic="Jakarta-Regular",
            boldItalic=sans_semi,
        )
        pdfmetrics.registerFontFamily(
            sans_med,
            normal=sans_med,
            bold=sans_bold,
            italic=sans_med,
            boldItalic=sans_bold,
        )
        pdfmetrics.registerFontFamily(
            sans_semi,
            normal=sans_semi,
            bold=sans_bold,
            italic=sans_semi,
            boldItalic=sans_bold,
        )

    if m_reg.exists():
        pdfmetrics.registerFont(TTFont("JetBrains-Regular", str(m_reg)))
        mono_reg = "JetBrains-Regular"
        if m_med.exists():
            pdfmetrics.registerFont(TTFont("JetBrains-Medium", str(m_med)))
            mono_med = "JetBrains-Medium"
        else:
            mono_med = mono_reg

        if m_semi.exists():
            pdfmetrics.registerFont(TTFont("JetBrains-SemiBold", str(m_semi)))
            mono_semi = "JetBrains-SemiBold"
        else:
            mono_semi = mono_med

        pdfmetrics.registerFontFamily(
            "JetBrains-Regular",
            normal="JetBrains-Regular",
            bold=mono_semi,
            italic="JetBrains-Regular",
            boldItalic=mono_semi,
        )

    return {
        "sans": sans_reg,
        "sans_med": sans_med,
        "sans_semi": sans_semi,
        "sans_bold": sans_bold,
        "mono": mono_reg,
        "mono_med": mono_med,
        "mono_bold": mono_semi,
    }


FONTS = register_fonts()


def make_styles():
    return {
        "chapter": ParagraphStyle(
            "chapter",
            fontName=FONTS["mono_bold"],
            fontSize=7.5,
            leading=10,
            textColor=BLUE,
            alignment=TA_LEFT,
        ),
        "h1": ParagraphStyle(
            "h1",
            fontName=FONTS["sans_bold"],
            fontSize=21.5,
            leading=26,
            textColor=NAVY,
        ),
        "h1_compact": ParagraphStyle(
            "h1_compact",
            fontName=FONTS["sans_bold"],
            fontSize=20,
            leading=24.5,
            textColor=NAVY,
        ),
        "h2": ParagraphStyle(
            "h2",
            fontName=FONTS["sans_bold"],
            fontSize=13,
            leading=16.8,
            textColor=NAVY,
        ),
        "h3": ParagraphStyle(
            "h3",
            fontName=FONTS["sans_semi"],
            fontSize=10,
            leading=13.5,
            textColor=NAVY,
        ),
        "lead": ParagraphStyle(
            "lead",
            fontName=FONTS["sans"],
            fontSize=10.2,
            leading=15.4,
            textColor=SLATE,
        ),
        "lead_compact": ParagraphStyle(
            "lead_compact",
            fontName=FONTS["sans"],
            fontSize=9.6,
            leading=14.6,
            textColor=SLATE,
        ),
        "body": ParagraphStyle(
            "body",
            fontName=FONTS["sans"],
            fontSize=8.9,
            leading=13.6,
            textColor=SLATE,
        ),
        "body_sm": ParagraphStyle(
            "body_sm",
            fontName=FONTS["sans"],
            fontSize=8.4,
            leading=12.5,
            textColor=SLATE,
        ),
        "muted": ParagraphStyle(
            "muted",
            fontName=FONTS["sans"],
            fontSize=8.1,
            leading=11.8,
            textColor=GREY,
        ),
        "caption": ParagraphStyle(
            "caption",
            fontName=FONTS["sans"],
            fontSize=7.6,
            leading=11,
            textColor=GREY,
        ),
        "mono_list": ParagraphStyle(
            "mono_list",
            fontName=FONTS["mono"],
            fontSize=7.7,
            leading=12.2,
            textColor=SLATE,
        ),
        "dark_lead": ParagraphStyle(
            "dark_lead",
            fontName=FONTS["sans"],
            fontSize=10.8,
            leading=16.4,
            textColor=ON_DARK_BODY,
        ),
        "dark_body": ParagraphStyle(
            "dark_body",
            fontName=FONTS["sans"],
            fontSize=9.4,
            leading=14.4,
            textColor=ON_DARK_BODY,
        ),
        "dark_sm": ParagraphStyle(
            "dark_sm",
            fontName=FONTS["sans"],
            fontSize=8.4,
            leading=12.4,
            textColor=ON_DARK_BODY,
        ),
    }


ST = make_styles()


# ---------------------------------------------------------------------------
# Drawing & Layout Primitives
# ---------------------------------------------------------------------------

def draw_para(c, text, style, x, y_top, max_w):
    """Draw a Paragraph whose top sits at y_top. Returns height consumed."""
    p = Paragraph(text, style)
    _, h = p.wrapOn(c, max_w, 1200)
    p.drawOn(c, x, y_top - h)
    return h


def measure_para(c, text, style, max_w):
    """Return rendered height of a Paragraph without drawing it."""
    p = Paragraph(text, style)
    _, h = p.wrapOn(c, max_w, 1200)
    return h


def format_dot_wrapped_lines(c, items, font_name, font_size, max_w):
    """Wrap items into lines by measured width so middle-dot separators never dangle at line edges."""
    sep_plain = "  ·  "
    sep_html = "  <font color='#94a3b8'>·</font>  "
    sep_w = c.stringWidth(sep_plain, font_name, font_size)
    lines = []
    cur_line = []
    cur_w = 0.0
    for item in items:
        iw = c.stringWidth(item, font_name, font_size)
        needed = iw if not cur_line else sep_w + iw
        if cur_line and (cur_w + needed > max_w):
            lines.append(sep_html.join(cur_line))
            cur_line = [item]
            cur_w = iw
        else:
            cur_line.append(item)
            cur_w += needed
    if cur_line:
        lines.append(sep_html.join(cur_line))
    return "<br/>".join(lines)


def draw_rule(c, x1, y, x2, color=LINE, lw=0.6, alpha=1.0):
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(lw)
    if alpha < 1.0:
        c.setStrokeAlpha(alpha)
    c.line(x1, y, x2, y)
    c.restoreState()


def draw_cropped_image(c, img_path, dst_x, dst_y, dst_w, dst_h, crop_box_norm=None):
    """
    Draw an image into (dst_x, dst_y, dst_w, dst_h) with strict 1:1 pixel aspect ratio
    preservation (cover-fit around optional normalized crop box (x0, y0, x1, y1) in top-down coords).
    Never stretches or distorts pixels.
    """
    with Image.open(img_path) as im:
        iw, ih = im.size

    if crop_box_norm:
        nx0, ny0, nx1, ny1 = crop_box_norm
    else:
        nx0, ny0, nx1, ny1 = 0.0, 0.0, 1.0, 1.0

    src_x0 = nx0 * iw
    src_y0 = ny0 * ih
    src_w = (nx1 - nx0) * iw
    src_h = (ny1 - ny0) * ih

    # Adjust crop window aspect ratio to match dst_w / dst_h without stretching
    target_ratio = dst_w / float(dst_h)
    src_ratio = src_w / float(src_h)
    cx = src_x0 + src_w / 2.0
    cy = src_y0 + src_h / 2.0

    if src_ratio > target_ratio:
        src_w = src_h * target_ratio
    else:
        src_h = src_w / target_ratio

    src_x0 = max(0.0, min(iw - src_w, cx - src_w / 2.0))
    src_y0 = max(0.0, min(ih - src_h, cy - src_h / 2.0))

    scale = dst_w / src_w
    full_w = iw * scale
    full_h = ih * scale

    # Convert top-down pixel y0 to bottom-up ReportLab coordinates
    src_bottom_px = ih - (src_y0 + src_h)
    img_draw_x = dst_x - src_x0 * scale
    img_draw_y = dst_y - src_bottom_px * scale

    c.saveState()
    clip = c.beginPath()
    clip.rect(dst_x, dst_y, dst_w, dst_h)
    c.clipPath(clip, stroke=0, fill=0)
    c.drawImage(str(img_path), img_draw_x, img_draw_y, width=full_w, height=full_h, preserveAspectRatio=False, mask="auto")
    c.restoreState()


def draw_vertical_scrim(c, x, y_bottom, w, h, color, alpha_bottom, alpha_top, steps=36):
    """Smooth stepped vertical gradient overlay for text legibility over imagery."""
    c.saveState()
    c.setFillColor(color)
    sh = h / float(steps)
    for i in range(steps):
        t = i / float(max(steps - 1, 1))
        a = alpha_bottom + (alpha_top - alpha_bottom) * t
        if a <= 0.002:
            continue
        c.setFillAlpha(a)
        c.rect(x, y_bottom + i * sh, w, sh + 0.4, stroke=0, fill=1)
    c.restoreState()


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


def draw_wordmark(c, x, y_bottom, mark_size=22, dark_bg=False):
    draw_k_mark(c, x, y_bottom, mark_size, dark_bg=dark_bg)
    tx = x + mark_size + 9
    ty = y_bottom + mark_size * 0.26
    font_size = mark_size * 0.66
    c.saveState()
    c.setFont(FONTS["sans_bold"], font_size)
    c.setFillColor(WHITE if dark_bg else NAVY)
    c.drawString(tx, ty, "Kyron")
    kw = c.stringWidth("Kyron ", FONTS["sans_bold"], font_size)
    c.setFont(FONTS["sans"], font_size)
    c.setFillColor(ON_DARK_BODY if dark_bg else SLATE)
    c.drawString(tx + kw, ty, "Engineering")
    c.restoreState()


def draw_blueprint_grid(c, x, y_bottom, w, h, step=32, color=LINE, lw=0.35, alpha=1.0):
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(lw)
    if alpha < 1.0:
        c.setStrokeAlpha(alpha)
    cx = x
    while cx <= x + w + 0.1:
        c.line(cx, y_bottom, cx, y_bottom + h)
        cx += step
    cy = y_bottom
    while cy <= y_bottom + h + 0.1:
        c.line(x, cy, x + w, cy)
        cy += step
    c.restoreState()


def draw_corners(c, x, y_bottom, w, h, size=9, color=NAVY, lw=1.3):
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


def draw_panel(c, x, y_bottom, w, h, fill=MIST, border=LINE, lw=0.7, corners=False, corner_color=NAVY):
    c.saveState()
    if fill is not None:
        c.setFillColor(fill)
    if border is not None:
        c.setStrokeColor(border)
        c.setLineWidth(lw)
    c.rect(x, y_bottom, w, h, stroke=1 if border else 0, fill=1 if fill else 0)
    c.restoreState()
    if corners:
        draw_corners(c, x, y_bottom, w, h, size=8, color=corner_color, lw=1.3)


def draw_arrow_right(c, x1, y, x2, color=TEAL, lw=1.3, head=3.2):
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(lw)
    c.line(x1, y, x2, y)
    c.line(x2 - head, y + head * 0.85, x2, y)
    c.line(x2 - head, y - head * 0.85, x2, y)
    c.restoreState()


def draw_page_chrome(c, page_num, chapter_num, section_name, total_pages=10):
    """Quiet editorial running header and footer for interior pages (2-9)."""
    c.saveState()
    top_y = PAGE_H - 34
    c.setFont(FONTS["sans_semi"], 7.5)
    c.setFillColor(NAVY)
    c.drawString(MARGIN_X, top_y, "Kyron Engineering")

    c.setFont(FONTS["mono_med"], 7.2)
    c.setFillColor(GREY)
    c.drawRightString(PAGE_W - MARGIN_X, top_y, f"{chapter_num}  /  {section_name.upper()}")
    draw_rule(c, MARGIN_X, top_y - 8, PAGE_W - MARGIN_X, color=LINE, lw=0.6)

    bot_y = 28
    draw_rule(c, MARGIN_X, bot_y + 13, PAGE_W - MARGIN_X, color=LINE, lw=0.6)
    c.setFont(FONTS["sans"], 7.6)
    c.setFillColor(GREY)
    c.drawString(MARGIN_X, bot_y, "kyronengineering.com   ·   Company Profile 2026")
    c.setFont(FONTS["mono_bold"], 7.6)
    c.setFillColor(NAVY)
    c.drawRightString(PAGE_W - MARGIN_X, bot_y, f"{page_num:02d} / {total_pages:02d}")
    c.restoreState()


def draw_section_header(c, chapter_tag, title, subtitle=None, y_top=None, max_title_w=430, max_sub_w=PROSE_W):
    """Editorial page opener with restrained chapter index and optimal 60-66ch reading measure."""
    if y_top is None:
        y_top = PAGE_H - 60

    c.saveState()
    c.setFillColor(TEAL)
    c.rect(MARGIN_X, y_top - 7.5, 14, 1.8, stroke=0, fill=1)
    c.setFont(FONTS["mono_bold"], 7.5)
    c.setFillColor(BLUE)
    c.drawString(MARGIN_X + 20, y_top - 8.5, chapter_tag.upper())
    c.restoreState()

    y_cur = y_top - 18
    h_title = draw_para(c, title, ST["h1"], MARGIN_X, y_cur, max_title_w)
    y_cur -= h_title
    if subtitle:
        y_cur -= 7
        h_sub = draw_para(c, subtitle, ST["lead"], MARGIN_X, y_cur, max_sub_w)
        y_cur -= h_sub
    return y_cur


def draw_subhead(c, title, y_top, with_rule=True):
    """Clean editorial H2 with optional full-width hairline divider (no redundant eyebrow)."""
    y_cur = y_top
    if with_rule:
        draw_rule(c, MARGIN_X, y_cur, PAGE_W - MARGIN_X, color=LINE, lw=0.6)
        y_cur -= 12
    h = draw_para(c, title, ST["h2"], MARGIN_X, y_cur, CONTENT_W)
    return y_cur - h


def draw_feathered_cover_art(c, img_path, dst_x, dst_y, dst_w, dst_h, bg_rgb=(245, 248, 253)):
    """
    Composite the isometric blueprint illustration onto bg_rgb with smooth cosine feathering
    along its outer grid-only margins so it blends seamlessly into a full-bleed light cover
    with strict 1:1 aspect ratio and 100% contrast across the 3D subject.
    """
    im = Image.open(img_path).convert("RGB")
    iw, ih = im.size
    arr = np.array(im, dtype=np.float32)

    # Build separable smooth cosine alpha mask fading only the outer grid margins
    ax = np.ones(iw, dtype=np.float32)
    ay = np.ones(ih, dtype=np.float32)

    fade_l, fade_r = 85, 75
    top_zero = 360     # keep pure clean paper behind top headline & subtitle
    top_full = 630     # reach 100% opacity right above highest 3D grey block
    fade_bot = 520     # below y_px=2200 is empty blueprint grid

    ax[:fade_l] = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, fade_l, dtype=np.float32))
    ax[-fade_r:] = 0.5 - 0.5 * np.cos(np.linspace(np.pi, 0, fade_r, dtype=np.float32))
    ay[:top_zero] = 0.0
    ay[top_zero:top_full] = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, top_full - top_zero, dtype=np.float32))
    ay[-fade_bot:] = 0.5 - 0.5 * np.cos(np.linspace(np.pi, 0, fade_bot, dtype=np.float32))

    alpha = ay[:, None] * ax[None, :]
    bg = np.array(bg_rgb, dtype=np.float32)[None, None, :]
    blended = np.clip(arr * alpha[:, :, None] + bg * (1.0 - alpha[:, :, None]), 0, 255).astype(np.uint8)

    out_im = Image.fromarray(blended, mode="RGB")
    c.drawImage(ImageReader(out_im), dst_x, dst_y, width=dst_w, height=dst_h, preserveAspectRatio=True, mask="auto")


# ---------------------------------------------------------------------------
# Page 1: Cover (Light Architectural Blueprint Hero + Deep Navy Base)
# ---------------------------------------------------------------------------

def build_page_1(c):
    cover_bg = colors.HexColor("#f5f8fd")
    c.setFillColor(cover_bg)
    c.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)

    hero_asset = ASSETS_DIR / "Gemini_Generated_Image_09cb56cc56459ceb.jpeg"
    if hero_asset.exists():
        # Exact 1530:2720 (9:16) aspect ratio, positioned cleanly between motto badge and Navy base
        art_w = 402.0
        art_h = art_w * (2720.0 / 1530.0)  # 714.67 pt
        art_x = 140.0
        art_y = -4.0
        draw_feathered_cover_art(c, hero_asset, art_x, art_y, art_w, art_h, bg_rgb=(245, 248, 253))

    # Top brand lockup on light architectural surface
    draw_wordmark(c, MARGIN_X, PAGE_H - 64, mark_size=24, dark_bg=False)
    c.saveState()
    c.setFont(FONTS["mono_bold"], 7.8)
    c.setFillColor(BLUE)
    c.drawRightString(PAGE_W - MARGIN_X, PAGE_H - 55, "COMPANY PROFILE  ·  2026")
    c.restoreState()
    draw_rule(c, MARGIN_X, PAGE_H - 78, PAGE_W - MARGIN_X, color=LINE_STRONG, lw=0.7)

    # Hero typography block (sits cleanly above y=560 with zero overlap on 3D artwork)
    y_cur = PAGE_H - 104
    c.saveState()
    c.setFillColor(TEAL)
    c.rect(MARGIN_X, y_cur + 2.2, 16, 2, stroke=0, fill=1)
    c.setFont(FONTS["mono_bold"], 7.6)
    c.setFillColor(BLUE)
    c.drawString(MARGIN_X + 23, y_cur, "KYRON ENGINEERING TECHNOLOGY SOLUTIONS")
    c.restoreState()

    hero_style = ParagraphStyle(
        "hero_display_light",
        fontName=FONTS["sans_bold"],
        fontSize=36,
        leading=40,
        textColor=NAVY,
    )
    y_cur -= 14
    h_hero = draw_para(c, "Technology built<br/>for independence.", hero_style, MARGIN_X, y_cur, CONTENT_W - 40)
    y_cur -= h_hero + 10

    cover_lead = ParagraphStyle(
        "cover_lead",
        fontName=FONTS["sans"],
        fontSize=10.2,
        leading=15.0,
        textColor=SLATE,
    )
    h_sub = draw_para(
        c,
        "We design, build, and maintain software, system integrations, and automation for growing businesses, then transfer full ownership to your team.",
        cover_lead,
        MARGIN_X,
        y_cur,
        435,
    )
    y_cur -= h_sub + 14

    # High-contrast architectural motto badge
    tag_w, tag_h = 258, 25
    tag_y = y_cur - tag_h
    c.saveState()
    c.setFillColor(NAVY)
    c.rect(MARGIN_X, tag_y, tag_w, tag_h, stroke=0, fill=1)
    c.setFillColor(TEAL)
    c.rect(MARGIN_X, tag_y, 3.2, tag_h, stroke=0, fill=1)
    c.setFont(FONTS["mono_bold"], 7.9)
    c.setFillColor(WHITE)
    c.drawString(MARGIN_X + 14, tag_y + 9, "WE BUILD   ·   WE TEACH   ·   YOU OWN.")
    c.restoreState()

    # Solid Deep Navy Base Band (bookends with dark Page 10 Back Cover)
    base_h = 142.0
    c.saveState()
    c.setFillColor(NAVY)
    c.rect(0, 0, PAGE_W, base_h, stroke=0, fill=1)
    c.setFillColor(TEAL)
    c.rect(0, base_h - 2.2, PAGE_W, 2.2, stroke=0, fill=1)
    c.restoreState()

    glance = [
        ("15 Business Days", "Fixed-fee Technology Diagnostic. Every report, risk register, and roadmap is yours."),
        ("5 Engagement Models", "From a single scoped project or retainer to a dedicated engineering team."),
        ("100% Ownership", "Source code, architecture documentation, and runbooks transfer to your business."),
    ]
    col_w = (CONTENT_W - 36) / 3.0
    strip_top = base_h - 20
    for i, (g_title, g_desc) in enumerate(glance):
        gx = MARGIN_X + i * (col_w + 18)
        c.saveState()
        c.setFillColor(TEAL)
        c.rect(gx, strip_top, 22, 1.8, stroke=0, fill=1)
        c.setFont(FONTS["sans_bold"], 11)
        c.setFillColor(WHITE)
        c.drawString(gx, strip_top - 17, g_title)
        c.restoreState()
        draw_para(c, g_desc, ST["dark_sm"], gx, strip_top - 24, col_w)

    # Cover footer inside Navy base
    draw_rule(c, MARGIN_X, 43, PAGE_W - MARGIN_X, color=WHITE, lw=0.6, alpha=0.18)
    c.saveState()
    c.setFont(FONTS["sans_semi"], 8.8)
    c.setFillColor(ON_DARK_PRIMARY)
    c.drawString(MARGIN_X, 25, "No vendor lock-in.  No hidden dependencies.")
    c.setFont(FONTS["mono_med"], 8.0)
    c.setFillColor(TEAL)
    c.drawRightString(PAGE_W - MARGIN_X, 25, "www.kyronengineering.com")
    c.restoreState()
    c.showPage()


# ---------------------------------------------------------------------------
# Page 2: About Kyron Engineering (Asymmetric Spread + Editorial Grid)
# ---------------------------------------------------------------------------

def build_page_2(c):
    draw_page_chrome(c, 2, "01", "About Kyron Engineering")

    y_top = PAGE_H - 60
    left_w = 294.0
    gutter = 26.0
    right_x = MARGIN_X + left_w + gutter
    right_w = CONTENT_W - left_w - gutter  # 179.27 pt

    # Left column: Section title + focused ~60ch narrative prose
    c.saveState()
    c.setFillColor(TEAL)
    c.rect(MARGIN_X, y_top - 7.5, 14, 1.8, stroke=0, fill=1)
    c.setFont(FONTS["mono_bold"], 7.5)
    c.setFillColor(BLUE)
    c.drawString(MARGIN_X + 20, y_top - 8.5, "01  ·  ABOUT KYRON ENGINEERING")
    c.restoreState()

    yl = y_top - 18
    h_t = draw_para(
        c,
        "An engineering partner built around your independence.",
        ST["h1"],
        MARGIN_X,
        yl,
        left_w,
    )
    yl -= h_t + 10

    h_l1 = draw_para(
        c,
        "Kyron Engineering is a technology services company. We design, build, and maintain software, system integrations, and automation for businesses whose growth has outpaced their current tools.",
        ST["lead_compact"],
        MARGIN_X,
        yl,
        left_w,
    )
    yl -= h_l1 + 9

    h_l2 = draw_para(
        c,
        "You do not need an internal IT department to work with us. We can take full responsibility from planning through ongoing support, or work alongside your existing technical staff. Three commitments govern every project: we stay until the system meets agreed acceptance criteria, we document everything so the knowledge stays with your business, and we prove the handover before signing off.",
        ST["body"],
        MARGIN_X,
        yl,
        left_w,
    )
    yl -= h_l2

    # Right column: Crisp Executive Operating Profile panel (no duplicate cover imagery)
    panel_top = y_top - 18
    profile_facts = [
        ("GLOBAL REACH", "Serving businesses across Southeast Asia and globally."),
        ("TEAM FIT", "End-to-end responsibility without an internal IT team, or embedded alongside your staff."),
        ("PROJECT STANDARD", "Agreed acceptance criteria, complete documentation, and a proven handover before sign-off."),
    ]
    ix = right_x + 15
    iw = right_w - 30
    measured_h = 16
    for _, fbody in profile_facts:
        measured_h += 13 + measure_para(c, fbody, ST["muted"], iw) + 12
    panel_h = measured_h + 4
    panel_bot = panel_top - panel_h

    draw_panel(c, right_x, panel_bot, right_w, panel_h, fill=MIST, border=LINE, lw=0.7)
    c.saveState()
    c.setFillColor(NAVY)
    c.rect(right_x, panel_top - 2, right_w, 2, stroke=0, fill=1)
    c.restoreState()

    fy = panel_top - 16
    for idx, (flbl, fbody) in enumerate(profile_facts):
        if idx > 0:
            draw_rule(c, ix, fy + 4, ix + iw, color=LINE, lw=0.5)
            fy -= 4
        c.saveState()
        c.setFont(FONTS["mono_bold"], 6.9)
        c.setFillColor(BLUE if idx < 2 else TEAL_DARK)
        c.drawString(ix, fy - 7, flbl)
        c.restoreState()
        hf = draw_para(c, fbody, ST["muted"], ix, fy - 12, iw)
        fy -= 12 + hf + 8

    y_cur = min(yl, panel_bot) - 26

    # Sub-section 1: Open 2x2 editorial grid (no repetitive grey cards)
    y_cur = draw_subhead(c, "Getting software built is easy. Keeping it running is the hard part.", y_cur, with_rule=True)
    y_cur -= 14

    problems = [
        ("The disappearing agency", "Builds the system, sends the final invoice, and moves on, leaving nobody to fix it when operations change."),
        ("Short-term contractors", "Extra developers fill a temporary gap, but when the contract ends, the context walks out the door."),
        ("Tech for the sake of it", "Trendy tools added before the fundamentals are in place, costing more to maintain than they return."),
        ("Handover in name only", "Source code is zipped and sent over, but nobody explains how the system works or how to operate it."),
    ]
    col_w = (CONTENT_W - 28) / 2.0
    row_heights = []
    for row in range(2):
        i0, i1 = row * 2, row * 2 + 1
        y_row = y_cur
        max_h = 0
        for col, idx in enumerate([i0, i1]):
            ptitle, pdesc = problems[idx]
            cx = MARGIN_X + col * (col_w + 28)
            c.saveState()
            c.setFillColor(NAVY if col == 0 else BLUE)
            c.rect(cx, y_row - 1.5, 16, 1.6, stroke=0, fill=1)
            c.restoreState()
            ht = draw_para(c, ptitle, ST["h3"], cx, y_row - 8, col_w)
            hd = draw_para(c, pdesc, ST["body_sm"], cx, y_row - 8 - ht - 3, col_w)
            max_h = max(max_h, 8 + ht + 3 + hd)
        row_heights.append(max_h)
        y_cur -= max_h + (16 if row == 0 else 0)

    y_cur -= 24

    # Sub-section 2: Two-column editorial index (Outcome on left | Concrete impact on right)
    y_cur = draw_subhead(c, "Where we can help", y_cur, with_rule=True)
    y_cur -= 10

    help_items = [
        ("01", "Reduce repetitive manual work", "Eliminate re-entering data across spreadsheets and preparing routine reports by hand."),
        ("02", "Connect the applications your teams use", "Link sales, finance, inventory, and operations so every department works from the same figures."),
        ("03", "Deliver reliable management reporting", "Consolidate operational data so leadership has accurate numbers when decisions need to be made."),
        ("04", "Improve or replace hard-to-maintain systems", "Modernize aging applications in phases without halting daily operations."),
        ("05", "Ship new applications, portals, or AI tools", "Launch customer portals or targeted automation without having to hire an internal team first."),
    ]
    title_col_w = 188.0
    desc_col_x = MARGIN_X + 26 + title_col_w + 16
    desc_col_w = CONTENT_W - (26 + title_col_w + 16)

    for idx, (num, htitle, hdesc) in enumerate(help_items):
        if idx > 0:
            draw_rule(c, MARGIN_X, y_cur, PAGE_W - MARGIN_X, color=LINE, lw=0.5)
        row_top = y_cur - 7
        c.saveState()
        c.setFont(FONTS["mono_bold"], 8)
        c.setFillColor(BLUE)
        c.drawString(MARGIN_X, row_top - 9, num)
        c.restoreState()

        ht = draw_para(c, f"<b>{htitle}</b>", ST["body_sm"], MARGIN_X + 26, row_top, title_col_w)
        hd = draw_para(c, hdesc, ST["body_sm"], desc_col_x, row_top, desc_col_w)
        y_cur = row_top - max(ht, hd) - 8

    c.showPage()


# ---------------------------------------------------------------------------
# Page 3: Six Core Services (Open 2x3 Architectural Matrix, Zero Nested Boxes)
# ---------------------------------------------------------------------------

def draw_service_icon(c, idx, cx, cy):
    """Minimal geometric vector icons in Cobalt & Teal."""
    c.saveState()
    c.setStrokeColor(BLUE)
    c.setLineWidth(1.25)
    if idx == 0:  # Custom software
        c.rect(cx - 8, cy - 6.5, 16, 13, stroke=1, fill=0)
        c.line(cx - 8, cy + 2.5, cx + 8, cy + 2.5)
        c.setStrokeColor(TEAL)
        c.line(cx - 3.5, cy - 1.5, cx - 1, cy - 3.5)
        c.line(cx + 1, cy - 3.5, cx + 3.5, cy - 1.5)
    elif idx == 1:  # Process automation
        c.circle(cx - 5, cy, 2.8, stroke=1, fill=0)
        c.circle(cx + 5, cy, 2.8, stroke=1, fill=0)
        c.setStrokeColor(TEAL)
        c.line(cx - 2.2, cy, cx + 2.2, cy)
    elif idx == 2:  # System integration
        c.rect(cx - 7.5, cy - 5, 8, 8, stroke=1, fill=0)
        c.setStrokeColor(TEAL)
        c.rect(cx - 0.5, cy - 1.5, 8, 8, stroke=1, fill=0)
    elif idx == 3:  # Data & reporting
        c.line(cx - 8, cy - 6, cx + 8, cy - 6)
        c.rect(cx - 6, cy - 6, 3, 5.5, stroke=1, fill=0)
        c.setStrokeColor(TEAL)
        c.rect(cx - 1.5, cy - 6, 3, 10.5, stroke=1, fill=0)
        c.setStrokeColor(BLUE)
        c.rect(cx + 3, cy - 6, 3, 7.5, stroke=1, fill=0)
    elif idx == 4:  # System modernization
        c.rect(cx - 7, cy - 5.5, 14, 4.5, stroke=1, fill=0)
        c.setStrokeColor(TEAL)
        c.rect(cx - 7, cy + 1, 14, 4.5, stroke=1, fill=0)
    elif idx == 5:  # AI
        p = c.beginPath()
        p.moveTo(cx, cy + 6.5)
        p.lineTo(cx + 6, cy)
        p.lineTo(cx, cy - 6.5)
        p.lineTo(cx - 6, cy)
        p.close()
        c.drawPath(p, stroke=1, fill=0)
        c.setFillColor(TEAL)
        c.circle(cx, cy, 1.8, stroke=0, fill=1)
    c.restoreState()


def build_page_3(c):
    draw_page_chrome(c, 3, "02", "Our Services")
    y_cur = draw_section_header(
        c,
        "02  ·  OUR SERVICES",
        "Six service areas built<br/>for operational reliability.",
        "Most engagements draw on two or three of these areas, depending on what the business needs first.",
    )
    y_cur -= 26

    services = [
        (
            "01",
            "Custom software",
            "Applications and internal systems built to your exact workflows where packaged software falls short.",
            "Web & mobile apps, customer and staff portals, booking systems, internal dashboards.",
        ),
        (
            "02",
            "Process automation",
            "Automating routine, repetitive operational tasks to cut manual effort and prevent data-entry errors.",
            "Digital approval workflows, scheduled reports, automated data entry, document handling.",
        ),
        (
            "03",
            "System integration",
            "Connecting your existing applications so information moves between departments automatically.",
            "Linking POS, accounting, CRM, inventory, and e-commerce platforms.",
        ),
        (
            "04",
            "Data and reporting",
            "Consolidating scattered business data into a single, reliable source for management reporting.",
            "Executive dashboards, consolidated sales, margin, and stock reporting.",
        ),
        (
            "05",
            "System modernization",
            "Phased improvement or replacement of older systems with minimal disruption to daily operations.",
            "Cloud migration, application redevelopment, adding new features around legacy tools.",
        ),
        (
            "06",
            "Artificial intelligence",
            "Design and implementation of AI only where it delivers a clear, measurable operational benefit.",
            "Customer service assistants, document reading & extraction, internal knowledge search.",
        ),
    ]

    gutter_x = 32.0
    col_w = (CONTENT_W - gutter_x) / 2.0
    row_pitch = 156.0

    for idx, (num, title, desc, examples) in enumerate(services):
        col = idx % 2
        row = idx // 2
        cx = MARGIN_X + col * (col_w + gutter_x)
        cy_top = y_cur - row * row_pitch

        # Crisp architectural top rule with teal lead tick
        draw_rule(c, cx, cy_top, cx + col_w, color=LINE_STRONG, lw=0.8)
        c.saveState()
        c.setFillColor(NAVY)
        c.rect(cx, cy_top - 0.6, 28, 1.8, stroke=0, fill=1)
        c.setFont(FONTS["mono_bold"], 8)
        c.setFillColor(BLUE)
        c.drawString(cx, cy_top - 18, num)
        c.restoreState()

        draw_service_icon(c, idx, cx + col_w - 10, cy_top - 15)

        ht = draw_para(c, title, ST["h2"], cx, cy_top - 28, col_w)
        y_desc = cy_top - 28 - ht - 5
        hd = draw_para(c, desc, ST["body"], cx, y_desc, col_w)

        y_ex = y_desc - hd - 9
        draw_rule(c, cx, y_ex + 3, cx + col_w, color=LINE, lw=0.5)
        draw_para(c, f"<b>Typical work:</b> {examples}", ST["muted"], cx, y_ex - 2, col_w)

    # Bottom editorial callout strip (2-column asymmetric split for comfortable measure)
    call_bot = 68
    call_h = 80
    draw_panel(c, MARGIN_X, call_bot, CONTENT_W, call_h, fill=MIST, border=LINE, lw=0.7)
    c.saveState()
    c.setFillColor(NAVY)
    c.rect(MARGIN_X, call_bot + call_h - 1.8, CONTENT_W, 1.8, stroke=0, fill=1)
    c.restoreState()

    draw_para(c, "Pragmatic by default", ST["h3"], MARGIN_X + 18, call_bot + call_h - 16, 130)
    draw_para(
        c,
        "We recommend AI only when it offers a clear operational advantage. In many cases, well-structured automation and integration achieve the same result more simply and at lower cost. Where an existing commercial product fits the requirement, we recommend it and handle its configuration and integration.",
        ST["body_sm"],
        MARGIN_X + 156,
        call_bot + call_h - 15,
        CONTENT_W - 174,
    )
    c.showPage()


# ---------------------------------------------------------------------------
# Page 4: Our Approach & 15-Day Technology Diagnostic
# ---------------------------------------------------------------------------

def build_page_4(c):
    draw_page_chrome(c, 4, "03", "Approach & Diagnostic")
    y_cur = draw_section_header(
        c,
        "03  ·  OUR APPROACH",
        "Four clear stages,<br/>with a decision point after each.",
        "Every engagement follows four structured stages. At the end of each stage, you review progress and decide whether to proceed.",
    )
    y_cur -= 26

    # Unified horizontal 4-stage process timeline (open columns along a continuous datum axis)
    stages = [
        ("01", "Assessment", "Review how the business runs, interview key staff, and inspect current systems and data."),
        ("02", "Planning", "Define what to build, integrate, automate, or buy, with a fixed scope, timeline, and budget."),
        ("03", "Delivery", "Build in short phases with regular demos, user testing, training, and full documentation."),
        ("04", "Support", "Maintain and improve the system, or run a structured handover to your own team."),
    ]
    col_gap = 18.0
    col_w = (CONTENT_W - 3 * col_gap) / 4.0
    axis_y = y_cur - 11

    # Continuous datum line connecting all 4 stage nodes
    draw_rule(c, MARGIN_X + 11, axis_y, PAGE_W - MARGIN_X - col_w + 11, color=LINE_STRONG, lw=1.1)

    max_stage_h = 0
    for i, (num, stitle, sdesc) in enumerate(stages):
        sx = MARGIN_X + i * (col_w + col_gap)
        node_col = TEAL if i == 0 else NAVY
        c.saveState()
        c.setFillColor(node_col)
        c.rect(sx, axis_y - 9, 22, 18, stroke=0, fill=1)
        c.setFont(FONTS["mono_bold"], 8)
        c.setFillColor(WHITE)
        c.drawCentredString(sx + 11, axis_y - 3, num)
        c.restoreState()

        if i < 3:
            # Small decision-gate diamond marker midway on the connector
            gx = sx + col_w + col_gap / 2.0
            c.saveState()
            c.setFillColor(WHITE)
            c.setStrokeColor(BLUE)
            c.setLineWidth(1.0)
            p = c.beginPath()
            p.moveTo(gx, axis_y + 3.2)
            p.lineTo(gx + 3.2, axis_y)
            p.lineTo(gx, axis_y - 3.2)
            p.lineTo(gx - 3.2, axis_y)
            p.close()
            c.drawPath(p, stroke=1, fill=1)
            c.restoreState()

        ht = draw_para(c, stitle, ST["h3"], sx, axis_y - 18, col_w)
        hd = draw_para(c, sdesc, ST["muted"], sx, axis_y - 18 - ht - 4, col_w)
        max_stage_h = max(max_stage_h, 29 + ht + 4 + hd)

    y_cur -= max_stage_h + 28

    # Hero Container: The 15-Business-Day Technology Diagnostic (sized organically to content)
    ix = MARGIN_X + 22
    iw = CONTENT_W - 44

    diag_rows = [
        ("Days 1–2", "Kickoff: confirm priorities, arrange read-only access, and meet key system users."),
        ("Days 3–9", "Review of systems, data flows, and processes, with short interviews across the team."),
        ("Days 10–13", "Analysis of technical risks, operational bottlenecks, and recommended actions."),
        ("Day 14", "Presentation of findings to management and the wider team."),
        ("Day 15", "Decision on the next stage, with Kyron Engineering, in-house, or another provider."),
    ]
    h_dh_m = measure_para(c, "The 15-Business-Day Technology Diagnostic", ST["h2"], iw)
    h_dp_m = measure_para(
        c,
        "If requirements are not yet fully defined, we start with a fixed-fee, 15-day Diagnostic. You get a complete picture of your technology without a long-term commitment.",
        ST["body"],
        395,
    )
    rows_total_h = sum(7 + max(measure_para(c, act, ST["body_sm"], iw - 86), 13) + 8 for _, act in diag_rows)
    diag_h = 20 + 10 + h_dh_m + 5 + h_dp_m + 18 + 18 + 16 + rows_total_h + 14 + 78
    diag_bot = y_cur - diag_h

    draw_panel(c, MARGIN_X, diag_bot, CONTENT_W, diag_h, fill=MIST, border=LINE, lw=0.75, corners=True, corner_color=NAVY)

    dy = y_cur - 20

    c.saveState()
    c.setFont(FONTS["mono_bold"], 7.3)
    c.setFillColor(TEAL_DARK)
    c.drawString(ix, dy, "RECOMMENDED STARTING POINT  ·  FIXED FEE")
    c.restoreState()
    dy -= 10

    h_dh = draw_para(c, "The 15-Business-Day Technology Diagnostic", ST["h2"], ix, dy, iw)
    dy -= h_dh + 5
    h_dp = draw_para(
        c,
        "If requirements are not yet fully defined, we start with a fixed-fee, 15-day Diagnostic. You get a complete picture of your technology without a long-term commitment.",
        ST["body"],
        ix,
        dy,
        395,
    )
    dy -= h_dp + 18

    # Proportional 15-day Gantt bar
    bar_h = 18
    bar_y = dy - bar_h
    segments = [
        (2, NAVY, "D1–2"),
        (7, BLUE, "DAYS 3–9"),
        (4, colors.HexColor("#1b6ca8"), "DAYS 10–13"),
        (1, TEAL, "D14"),
        (1, SLATE, "D15"),
    ]
    gap_seg = 2.0
    usable_w = iw - gap_seg * (len(segments) - 1)
    bx = ix
    for days, col, lbl in segments:
        sw = (days / 15.0) * usable_w
        c.saveState()
        c.setFillColor(col)
        c.rect(bx, bar_y, sw, bar_h, stroke=0, fill=1)
        c.setFont(FONTS["mono_bold"], 6.6)
        c.setFillColor(WHITE)
        c.drawCentredString(bx + sw / 2.0, bar_y + 6, lbl)
        c.restoreState()
        bx += sw + gap_seg

    dy = bar_y - 16
    for idx, (days_lbl, act) in enumerate(diag_rows):
        if idx > 0:
            draw_rule(c, ix, dy, ix + iw, color=LINE, lw=0.5)
        row_top = dy - 7
        c.saveState()
        c.setFont(FONTS["mono_bold"], 8.2)
        c.setFillColor(NAVY)
        c.drawString(ix, row_top - 9, days_lbl)
        c.restoreState()
        hr = draw_para(c, act, ST["body_sm"], ix + 86, row_top, iw - 86)
        dy = row_top - max(hr, 13) - 8

    # Integrated Deliverables Ledger at bottom of Diagnostic panel
    deliv_divider_y = dy - 14
    draw_rule(c, ix, deliv_divider_y, ix + iw, color=LINE_STRONG, lw=0.8)
    c.saveState()
    c.setFont(FONTS["mono_bold"], 7.2)
    c.setFillColor(BLUE)
    c.drawString(ix, deliv_divider_y - 15, "WHAT YOU OWN AT DAY 15")
    c.restoreState()

    delivs = [
        ("01", "Current-State Assessment"),
        ("02", "Key Risk Register"),
        ("03", "90-Day Action Plan"),
        ("04", "12-Month Roadmap"),
    ]
    d_col_w = (iw - 36) / 4.0
    for i, (num, dtitle) in enumerate(delivs):
        dx = ix + i * (d_col_w + 12)
        c.saveState()
        c.setFillColor(TEAL)
        c.rect(dx, deliv_divider_y - 28, 14, 1.8, stroke=0, fill=1)
        c.setFont(FONTS["mono_bold"], 7.3)
        c.setFillColor(GREY)
        c.drawString(dx + 18, deliv_divider_y - 29, num)
        c.restoreState()
        draw_para(c, f"<b>{dtitle}</b>", ST["body_sm"], dx, deliv_divider_y - 35, d_col_w)

    c.showPage()


# ---------------------------------------------------------------------------
# Page 5: The Ownership Curve (FIG. 01 + Open Editorial Table)
# ---------------------------------------------------------------------------

def build_page_5(c):
    draw_page_chrome(c, 5, "04", "Ownership Transfer")
    y_cur = draw_section_header(
        c,
        "04  ·  OWNERSHIP OVER THE ENGAGEMENT",
        "Control shifts to your business,<br/>stage by stage.",
        "Every engagement is planned for handover from week one. Ongoing support is always a choice, never a requirement.",
    )
    y_cur -= 22

    # FIG. 01 Diagram Frame
    fig_h = 286
    fig_bot = y_cur - fig_h
    draw_panel(c, MARGIN_X, fig_bot, CONTENT_W, fig_h, fill=MIST, border=LINE, lw=0.75, corners=True, corner_color=NAVY)

    ix = MARGIN_X + 20
    iw = CONTENT_W - 40
    c.saveState()
    c.setFont(FONTS["mono_bold"], 7.5)
    c.setFillColor(NAVY)
    c.drawString(ix, y_cur - 20, "FIG. 01")
    c.setFont(FONTS["mono_med"], 7.5)
    c.setFillColor(GREY)
    c.drawRightString(MARGIN_X + CONTENT_W - 20, y_cur - 20, "ILLUSTRATIVE OWNERSHIP CURVE")
    c.restoreState()
    draw_rule(c, ix, y_cur - 28, MARGIN_X + CONTENT_W - 20, color=LINE, lw=0.6)

    # Legend
    leg_y = y_cur - 45
    c.saveState()
    # Dashed Navy swatch matching line style
    c.setStrokeColor(NAVY)
    c.setLineWidth(2.2)
    c.setDash(4, 2.5)
    c.line(ix, leg_y + 2.5, ix + 16, leg_y + 2.5)
    c.setDash()
    c.setFont(FONTS["sans_semi"], 8.3)
    c.setFillColor(NAVY)
    c.drawString(ix + 23, leg_y, "Kyron Engineering Responsibility")

    # Solid Teal swatch
    c.setStrokeColor(TEAL)
    c.setLineWidth(2.6)
    c.line(ix + 215, leg_y + 2.5, ix + 231, leg_y + 2.5)
    c.setFillColor(SLATE)
    c.drawString(ix + 238, leg_y, "Client Team Ownership")
    c.restoreState()

    # Plot coordinates: inset x-nodes away from Y-axis labels so 90%/10% never collide with 100%/0%
    grid_x = MARGIN_X + 54
    grid_w = CONTENT_W - 82
    py = fig_bot + 48
    ph = 152

    c.saveState()
    for pct in [0, 25, 50, 75, 100]:
        gy = py + (pct / 100.0) * ph
        c.setStrokeColor(LINE_STRONG if pct == 0 else LINE)
        c.setLineWidth(0.75 if pct == 0 else 0.55)
        c.line(grid_x, gy, grid_x + grid_w, gy)
        c.setFont(FONTS["mono"], 7.2)
        c.setFillColor(GREY)
        c.drawRightString(grid_x - 10, gy - 2.5, f"{pct}%")
    c.restoreState()

    # Inset phase X-positions comfortably inside the gridlines
    x_start = grid_x + 32
    x_end = grid_x + grid_w - 32
    xs = [x_start + (x_end - x_start) * (i / 3.0) for i in range(4)]

    kyron_vals = [90, 70, 40, 10]
    client_vals = [10, 30, 60, 90]
    phase_names = [
        ("01  Baseline", "Diagnostic"),
        ("02  Joint", "Engineering"),
        ("03  Shared", "Operations"),
        ("04  Autonomous", "Ownership"),
    ]

    # Subtle vertical phase guides
    c.saveState()
    c.setStrokeColor(LINE)
    c.setLineWidth(0.5)
    c.setDash(2, 2)
    for xpt in xs:
        c.line(xpt, py, xpt, py + ph)
    c.restoreState()

    k_pts = [(xs[i], py + (kyron_vals[i] / 100.0) * ph) for i in range(4)]
    c_pts = [(xs[i], py + (client_vals[i] / 100.0) * ph) for i in range(4)]

    # Shaded area under Client Ownership curve
    c.saveState()
    c.setFillColor(TEAL)
    c.setFillAlpha(0.11)
    area = c.beginPath()
    area.moveTo(xs[0], py)
    for xpt, ypt in c_pts:
        area.lineTo(xpt, ypt)
    area.lineTo(xs[-1], py)
    area.close()
    c.drawPath(area, stroke=0, fill=1)
    c.restoreState()

    # Kyron curve (dashed Navy)
    c.saveState()
    c.setStrokeColor(NAVY)
    c.setLineWidth(2.2)
    c.setDash(5, 3)
    for i in range(3):
        c.line(k_pts[i][0], k_pts[i][1], k_pts[i + 1][0], k_pts[i + 1][1])
    c.restoreState()

    # Client curve (solid Teal)
    c.saveState()
    c.setStrokeColor(TEAL)
    c.setLineWidth(2.6)
    for i in range(3):
        c.line(c_pts[i][0], c_pts[i][1], c_pts[i + 1][0], c_pts[i + 1][1])
    c.restoreState()

    # Data nodes and non-overlapping percentage labels
    for i in range(4):
        kx, ky = k_pts[i]
        cx_p, cy_p = c_pts[i]
        c.saveState()

        # Kyron dot & label (place above dot when >=40%, or above dot at 10% right end to stay clear of 0% axis)
        c.setFillColor(NAVY)
        c.setStrokeColor(WHITE)
        c.setLineWidth(1.2)
        c.circle(kx, ky, 4.4, stroke=1, fill=1)
        c.setFont(FONTS["mono_bold"], 7.8)
        c.setFillColor(NAVY)
        if kyron_vals[i] == 40:
            c.drawCentredString(kx, ky - 14, f"{kyron_vals[i]}%")
        elif kyron_vals[i] == 10:
            c.drawCentredString(kx, ky + 9, f"{kyron_vals[i]}%")
        else:
            c.drawCentredString(kx, ky + 9, f"{kyron_vals[i]}%")

        # Client dot & label (at 10% left end, place above dot so it stays clear of 0% axis!)
        c.setFillColor(TEAL)
        c.setStrokeColor(WHITE)
        c.setLineWidth(1.4)
        c.circle(cx_p, cy_p, 4.8, stroke=1, fill=1)
        c.setFont(FONTS["mono_bold"], 7.8)
        c.setFillColor(TEAL_DARK)
        if client_vals[i] == 30:
            c.drawCentredString(cx_p, cy_p - 14, f"{client_vals[i]}%")
        else:
            c.drawCentredString(cx_p, cy_p + 9, f"{client_vals[i]}%")

        # X-axis phase labels
        c.setFont(FONTS["sans_semi"], 8)
        c.setFillColor(NAVY)
        c.drawCentredString(xs[i], py - 16, phase_names[i][0])
        c.setFont(FONTS["sans"], 7.8)
        c.setFillColor(GREY)
        c.drawCentredString(xs[i], py - 27, phase_names[i][1])
        c.restoreState()

    # Open Tufte-style phase breakdown table below chart
    y_tbl = fig_bot - 26
    y_tbl = draw_subhead(c, "What changes at each phase", y_tbl, with_rule=False)
    y_tbl -= 12

    col_phase_x = MARGIN_X
    col_kyron_x = MARGIN_X + 142
    col_client_x = MARGIN_X + 194
    col_desc_x = MARGIN_X + 248
    col_desc_w = CONTENT_W - 248

    draw_rule(c, MARGIN_X, y_tbl, PAGE_W - MARGIN_X, color=NAVY, lw=1.1)
    c.saveState()
    c.setFont(FONTS["mono_bold"], 7.2)
    c.setFillColor(GREY)
    c.drawString(col_phase_x, y_tbl - 13, "PHASE")
    c.drawString(col_kyron_x, y_tbl - 13, "KYRON")
    c.drawString(col_client_x, y_tbl - 13, "CLIENT")
    c.drawString(col_desc_x, y_tbl - 13, "OPERATIONAL SHIFT")
    c.restoreState()
    y_tbl -= 20
    draw_rule(c, MARGIN_X, y_tbl, PAGE_W - MARGIN_X, color=LINE_STRONG, lw=0.7)

    rows = [
        ("Baseline Diagnostic", "90%", "10%", "We map systems, data flows, and integrations, rank risks, and deliver the 12-month roadmap."),
        ("Joint Engineering", "70%", "30%", "We build to an agreed scope in short phases while your team reviews, tests, and gives feedback."),
        ("Shared Operations", "40%", "60%", "We run and improve the system alongside your staff, completing documentation and hands-on training."),
        ("Autonomous Ownership", "10%", "90%", "A formal transfer checklist is walked through; your internal team or chosen provider takes full control."),
    ]
    for idx, (ph_name, k_pct, c_pct, desc) in enumerate(rows):
        row_top = y_tbl - 9
        c.saveState()
        c.setFont(FONTS["sans_semi"], 8.8)
        c.setFillColor(NAVY)
        c.drawString(col_phase_x, row_top - 10, ph_name)
        c.setFont(FONTS["mono_med"], 8.4)
        c.setFillColor(GREY)
        c.drawString(col_kyron_x, row_top - 10, k_pct)
        c.setFont(FONTS["mono_bold"], 8.4)
        c.setFillColor(TEAL_DARK)
        c.drawString(col_client_x, row_top - 10, c_pct)
        c.restoreState()
        hd = draw_para(c, desc, ST["body_sm"], col_desc_x, row_top, col_desc_w)
        y_tbl = row_top - max(hd, 16) - 10
        draw_rule(c, MARGIN_X, y_tbl, PAGE_W - MARGIN_X, color=LINE, lw=0.55)

    c.showPage()


# ---------------------------------------------------------------------------
# Page 6: Architecture & Technology Stack (Clean Schematic + Typographic Ledger)
# ---------------------------------------------------------------------------

def build_page_6(c):
    draw_page_chrome(c, 6, "05", "Architecture & Stack")
    y_cur = draw_section_header(
        c,
        "05  ·  TECHNICAL OVERVIEW",
        "Integrate and extend first.<br/>Replace only when justified.",
        "New capabilities sit behind a clean integration layer connecting ERP, CRM, POS, finance, and legacy tools. Full replacement is recommended only when lifecycle cost or risk demands it.",
    )
    y_cur -= 20

    # FIG. 02 Integration Architecture Schematic
    diag_h = 128
    diag_bot = y_cur - diag_h
    draw_panel(c, MARGIN_X, diag_bot, CONTENT_W, diag_h, fill=MIST, border=LINE, lw=0.75, corners=True, corner_color=NAVY)

    ix = MARGIN_X + 18
    c.saveState()
    c.setFont(FONTS["mono_bold"], 7.3)
    c.setFillColor(NAVY)
    c.drawString(ix, y_cur - 17, "FIG. 02")
    c.setFont(FONTS["mono_med"], 7.3)
    c.setFillColor(GREY)
    c.drawRightString(PAGE_W - MARGIN_X - 18, y_cur - 17, "INTEGRATION ARCHITECTURE")
    c.restoreState()
    draw_rule(c, ix, y_cur - 24, PAGE_W - MARGIN_X - 18, color=LINE, lw=0.55)

    arrow_span = 26.0
    box_w = (CONTENT_W - 36 - 2 * arrow_span) / 3.0
    box_h = 68
    by = diag_bot + 18
    tiers = [
        ("EXISTING SYSTEMS", "ERP  ·  CRM  ·  POS", "Finance & Legacy Apps", WHITE, LINE_STRONG, BLUE, NAVY, GREY),
        ("INTEGRATION LAYER", "REST & GraphQL APIs", "Event Sync & Middleware", NAVY, NAVY, TEAL, WHITE, ON_DARK_BODY),
        ("SHARED DATA & APPS", "Warehouse & Dashboards", "New Portals & AI Tools", WHITE, LINE_STRONG, BLUE, NAVY, GREY),
    ]
    for i, (t_head, line1, line2, fill_c, brd_c, head_c, l1_c, l2_c) in enumerate(tiers):
        bx = ix + i * (box_w + arrow_span)
        draw_panel(c, bx, by, box_w, box_h, fill=fill_c, border=brd_c, lw=0.8)
        if i == 1:
            c.saveState()
            c.setFillColor(TEAL)
            c.rect(bx, by + box_h - 2, box_w, 2, stroke=0, fill=1)
            c.restoreState()
        c.saveState()
        c.setFont(FONTS["mono_bold"], 6.9)
        c.setFillColor(head_c)
        c.drawCentredString(bx + box_w / 2.0, by + box_h - 17, t_head)
        c.setFont(FONTS["sans_semi"], 8.4)
        c.setFillColor(l1_c)
        c.drawCentredString(bx + box_w / 2.0, by + box_h - 35, line1)
        c.setFont(FONTS["sans"], 8.0)
        c.setFillColor(l2_c)
        c.drawCentredString(bx + box_w / 2.0, by + box_h - 49, line2)
        c.restoreState()

        if i < 2:
            ax1 = bx + box_w + 5
            ax2 = bx + box_w + arrow_span - 5
            ay = by + box_h / 2.0
            draw_arrow_right(c, ax1, ay, ax2, color=TEAL, lw=1.4, head=3.5)

    # Standard Technology Stack (Open Horizontal-Hairline Table)
    y_tbl = diag_bot - 22
    y_tbl = draw_subhead(c, "Standard technology stack", y_tbl, with_rule=False)
    y_tbl -= 5
    h_note = draw_para(
        c,
        "We use widely supported tools so any qualified engineer can maintain the system. Deviations require an Architecture Decision Record (rationale, lifecycle cost, owner, and exit path) and your approval.",
        ST["body_sm"],
        MARGIN_X,
        y_tbl,
        420,
    )
    y_tbl -= h_note + 12

    draw_rule(c, MARGIN_X, y_tbl, PAGE_W - MARGIN_X, color=NAVY, lw=1.1)
    c.saveState()
    c.setFont(FONTS["mono_bold"], 7.2)
    c.setFillColor(GREY)
    c.drawString(MARGIN_X, y_tbl - 12, "LAYER")
    c.drawString(MARGIN_X + 128, y_tbl - 12, "DEFAULT CHOICE")
    c.restoreState()
    y_tbl -= 18
    draw_rule(c, MARGIN_X, y_tbl, PAGE_W - MARGIN_X, color=LINE_STRONG, lw=0.7)

    stack = [
        ("Frontend", "Next.js (React); Vue 3 where justified"),
        ("Backend", "NestJS (TypeScript); Python for data and machine-learning workloads"),
        ("Database", "Managed PostgreSQL with Prisma"),
        ("Analytics", "BigQuery, warehouse-first"),
        ("Infrastructure", "Google Cloud (Cloud Run and managed services); AWS or Azure when required"),
        ("AI", "Provider-neutral model selection based on quality, privacy, latency, and cost"),
    ]
    r_h = 24
    for layer, default_val in stack:
        ry_bot = y_tbl - r_h
        c.saveState()
        c.setFont(FONTS["sans_semi"], 8.5)
        c.setFillColor(NAVY)
        c.drawString(MARGIN_X, ry_bot + 8, layer)
        c.setFont(FONTS["sans"], 8.5)
        c.setFillColor(SLATE)
        c.drawString(MARGIN_X + 128, ry_bot + 8, default_val)
        c.restoreState()
        draw_rule(c, MARGIN_X, ry_bot, PAGE_W - MARGIN_X, color=LINE, lw=0.5)
        y_tbl = ry_bot

    # Working Bench — Clean Typographic Specification Ledger (eliminates 30 tiny pill boxes)
    y_tools = y_tbl - 24
    y_tools = draw_subhead(c, "Working bench", y_tools, with_rule=False)
    y_tools -= 3
    h_wb = draw_para(
        c,
        "Additional tools in regular production use across our team, adopted only when the project justifies them.",
        ST["muted"],
        MARGIN_X,
        y_tools,
        420,
    )
    y_tools -= h_wb + 10
    draw_rule(c, MARGIN_X, y_tools, PAGE_W - MARGIN_X, color=LINE_STRONG, lw=0.7)

    tool_groups = [
        ("Frontend", ["Astro", "Next.js", "Vue", "Vite", "Tailwind CSS", "Bootstrap"]),
        ("Backend & Data", ["Node.js", "NestJS", "Fastify", "Express.js", "PostgreSQL", "Supabase", "Neon", "Snowflake", "BigQuery"]),
        ("Cloud, Ops & Security", ["Google Cloud", "Cloudflare", "Render", "Railway", "Docker", "Snyk", "Semgrep", "Veracode", "Strix AI"]),
        ("AI Models & Compute", ["Claude", "Gemini", "ChatGPT", "DeepSeek", "GLM", "NVIDIA"]),
    ]
    for grp_name, items in tool_groups:
        row_top = y_tools - 7
        c.saveState()
        c.setFont(FONTS["sans_semi"], 8.3)
        c.setFillColor(NAVY)
        c.drawString(MARGIN_X, row_top - 9, grp_name)
        c.restoreState()

        joined = format_dot_wrapped_lines(c, items, FONTS["mono"], 7.7, CONTENT_W - 128)
        hl = draw_para(c, joined, ST["mono_list"], MARGIN_X + 128, row_top, CONTENT_W - 128)
        y_tools = row_top - max(hl, 13) - 7
        draw_rule(c, MARGIN_X, y_tools, PAGE_W - MARGIN_X, color=LINE, lw=0.5)

    c.showPage()


# ---------------------------------------------------------------------------
# Page 7: Delivery, Security & AI Governance (Open 2x2 Architectural Quadrants)
# ---------------------------------------------------------------------------

def build_page_7(c):
    draw_page_chrome(c, 7, "06", "Operations & Governance")
    y_cur = draw_section_header(
        c,
        "06  ·  DELIVERY, SECURITY & GOVERNANCE",
        "Production-ready operations,<br/>privacy, and AI controls.",
        "Security, operational monitoring, and clear ownership are built into every project from day one, not bolted on after launch.",
    )
    y_cur -= 28

    blocks = [
        (
            "01",
            "Delivery & Operations",
            [
                "Automated CI/CD pipelines and infrastructure as code for repeatable deployments.",
                "Containerized workloads across separate development, staging, and production environments.",
                "Monitoring, centralized logging, alerting, and tested backup and recovery procedures in place before go-live.",
            ],
        ),
        (
            "02",
            "Security & Data Protection",
            [
                "Access follows the principle of least privilege. Diagnostic access is read-only and revoked upon completion.",
                "Client data is never sent to any AI provider without written approval of its use, storage, and location.",
                "Personal data handling is reviewed against Indonesia Law No. 27 of 2022 on Personal Data Protection (UU PDP) on every project.",
            ],
        ),
        (
            "03",
            "AI Governance",
            [
                "Every AI feature has a named owner responsible for its behavior and maintenance.",
                "An evaluation suite measures output quality against real test cases before and after changes.",
                "Each feature runs under an agreed cost budget and can be switched off cleanly with a fallback to the standard process.",
            ],
        ),
        (
            "04",
            "Full Ownership & IP",
            [
                "Source code, architecture documentation, and Diagnostic outputs belong to your business upon full payment.",
                "Full Git repository access, environment runbooks, and architecture decision records are handed over directly.",
                "No proprietary runtime lock-in: any competent engineering team can pick up, modify, and run the system.",
            ],
        ),
    ]

    gutter_x = 34.0
    col_w = (CONTENT_W - gutter_x) / 2.0

    for row in range(2):
        row_max_h = 0
        for col in range(2):
            idx = row * 2 + col
            num, title, bullets = blocks[idx]
            cx = MARGIN_X + col * (col_w + gutter_x)
            cy_top = y_cur

            draw_rule(c, cx, cy_top, cx + col_w, color=LINE_STRONG, lw=0.8)
            c.saveState()
            c.setFillColor(NAVY)
            c.rect(cx, cy_top - 0.6, 28, 1.8, stroke=0, fill=1)
            c.setFont(FONTS["mono_bold"], 8)
            c.setFillColor(BLUE)
            c.drawString(cx, cy_top - 18, num)
            c.restoreState()

            ht = draw_para(c, title, ST["h2"], cx, cy_top - 28, col_w)
            by = cy_top - 28 - ht - 12

            for btext in bullets:
                c.saveState()
                c.setFillColor(TEAL)
                c.rect(cx, by - 7.5, 4.5, 4.5, stroke=0, fill=1)
                c.restoreState()
                hb = draw_para(c, btext, ST["body"], cx + 13, by, col_w - 13)
                by -= hb + 10

            consumed = cy_top - by
            row_max_h = max(row_max_h, consumed)

        y_cur -= row_max_h + 28

    # Bottom reassurance callout (2-column split on dark Navy band)
    bar_bot = 72
    bar_h = 74
    draw_panel(c, MARGIN_X, bar_bot, CONTENT_W, bar_h, fill=NAVY, border=None)
    c.saveState()
    c.setFillColor(TEAL)
    c.rect(MARGIN_X, bar_bot + bar_h - 2, CONTENT_W, 2, stroke=0, fill=1)
    c.setFont(FONTS["mono_bold"], 7.2)
    c.setFillColor(TEAL)
    c.drawString(MARGIN_X + 20, bar_bot + bar_h - 20, "GOVERNANCE STANDARD")
    c.setFont(FONTS["sans_bold"], 11)
    c.setFillColor(WHITE)
    c.drawString(MARGIN_X + 20, bar_bot + bar_h - 37, "Architecture Decision")
    c.drawString(MARGIN_X + 20, bar_bot + bar_h - 51, "Records (ADRs)")
    c.restoreState()

    draw_para(
        c,
        "Every major technical choice — database, hosting, third-party API, or AI model — is documented with its rationale, expected lifecycle cost, and exit path before implementation.",
        ST["dark_sm"],
        MARGIN_X + 178,
        bar_bot + bar_h - 19,
        CONTENT_W - 198,
    )
    c.showPage()


# ---------------------------------------------------------------------------
# Page 8: Engagement Options (4-Column Executive Comparison Matrix)
# ---------------------------------------------------------------------------

def build_page_8(c):
    draw_page_chrome(c, 8, "07", "Engagement Options")
    y_cur = draw_section_header(
        c,
        "07  ·  ENGAGEMENT MODELS",
        "Five ways to work together.",
        "Many clients start with the 15-day Technology Diagnostic and then choose the ongoing model that fits their roadmap and team.",
    )
    y_cur -= 24

    models = [
        (
            "Technology Diagnostic",
            "Priorities and technical scope are not yet defined.",
            "Full system assessment, risk register, 90-day action plan, and 12-month roadmap delivered in 15 business days.",
            "Fixed fee, confirmed after scoping",
            True,
        ),
        (
            "Project",
            "The requirement and deliverables are clearly defined.",
            "Design, engineering, testing, and launch of a specific system or integration to an agreed scope and timeline.",
            "Fixed price per agreed scope",
            False,
        ),
        (
            "Technology Retainer",
            "Ongoing development, fixes, and technical advice are needed.",
            "A monthly allocation of engineering time for continuous improvements, integrations, and advisory support.",
            "Monthly retainer",
            False,
        ),
        (
            "Managed Services",
            "Systems must stay reliable without an internal IT team.",
            "24/7 monitoring, maintenance, security updates, backups, and user support under an agreed service level.",
            "Monthly fee by scope & SLA",
            False,
        ),
        (
            "Dedicated Team",
            "A substantial roadmap or digital product is in active build.",
            "An assigned Kyron Engineering team working directly to your priorities alongside your stakeholders.",
            "Monthly, based on team size",
            False,
        ),
    ]

    # Column geometry (total = 499.27 pt)
    c1_x, c1_w = MARGIN_X + 10, 114.0
    c2_x, c2_w = MARGIN_X + 134, 112.0
    c3_x, c3_w = MARGIN_X + 256, 146.0
    c4_x, c4_w = MARGIN_X + 414, CONTENT_W - 422

    # Matrix Header
    draw_rule(c, MARGIN_X, y_cur, PAGE_W - MARGIN_X, color=NAVY, lw=1.2)
    c.saveState()
    c.setFont(FONTS["mono_bold"], 7.2)
    c.setFillColor(GREY)
    c.drawString(c1_x, y_cur - 14, "MODEL")
    c.drawString(c2_x, y_cur - 14, "SUITABLE WHEN")
    c.drawString(c3_x, y_cur - 14, "SCOPE")
    c.drawString(c4_x, y_cur - 14, "COMMERCIAL BASIS")
    c.restoreState()
    y_cur -= 22
    draw_rule(c, MARGIN_X, y_cur, PAGE_W - MARGIN_X, color=LINE_STRONG, lw=0.7)

    for name, suitable, scope, basis, featured in models:
        pad_top = 14 if not featured else 26
        pad_bot = 14

        h1 = measure_para(c, name, ST["h3"], c1_w)
        h2 = measure_para(c, suitable, ST["body_sm"], c2_w)
        h3 = measure_para(c, scope, ST["body_sm"], c3_w)
        h4 = measure_para(c, basis, ST["muted"], c4_w)
        content_h = max(h1, h2, h3, h4)
        row_h = pad_top + content_h + pad_bot
        ry_bot = y_cur - row_h

        if featured:
            draw_panel(c, MARGIN_X, ry_bot, CONTENT_W, row_h, fill=TEAL_SOFT, border=None)
            draw_rule(c, MARGIN_X, y_cur, PAGE_W - MARGIN_X, color=TEAL, lw=1.5)
            c.saveState()
            c.setFont(FONTS["mono_bold"], 6.8)
            c.setFillColor(TEAL_DARK)
            c.drawString(c1_x, y_cur - 15, "RECOMMENDED START")
            c.restoreState()

        text_top = y_cur - pad_top
        draw_para(c, name, ST["h3"], c1_x, text_top, c1_w)
        draw_para(c, suitable, ST["body_sm"], c2_x, text_top, c2_w)
        draw_para(c, scope, ST["body_sm"], c3_x, text_top, c3_w)
        draw_para(c, basis, ST["muted"], c4_x, text_top, c4_w)

        draw_rule(c, MARGIN_X, ry_bot, PAGE_W - MARGIN_X, color=TEAL if featured else LINE, lw=0.8 if featured else 0.55)
        y_cur = ry_bot

    # Commercial clarity note
    note_bot = 72
    note_h = 62
    draw_panel(c, MARGIN_X, note_bot, CONTENT_W, note_h, fill=MIST, border=LINE, lw=0.7)
    draw_para(c, "Commercial clarity", ST["h3"], MARGIN_X + 18, note_bot + note_h - 15, 118)
    draw_para(
        c,
        "All fees are confirmed in writing once scope is agreed. The Technology Diagnostic is billed 50% at kickoff and 50% on presentation of findings, with no obligation to proceed further.",
        ST["body_sm"],
        MARGIN_X + 144,
        note_bot + note_h - 15,
        CONTENT_W - 162,
    )
    c.showPage()


# ---------------------------------------------------------------------------
# Page 9: Why Kyron — Commitments, Principles & Grouped Metrics
# ---------------------------------------------------------------------------

def build_page_9(c):
    draw_page_chrome(c, 9, "08", "Commitments & Metrics")
    y_cur = draw_section_header(
        c,
        "08  ·  WHY KYRON ENGINEERING",
        "Accountable leadership. Measurable proof.",
        "Both founders are directly involved in every engagement: one owns the client relationship and delivery, the other owns architecture and technical quality.",
        max_title_w=CONTENT_W,
    )
    y_cur -= 20

    # 1. Four Commitments — Open Tufte-style 3-column table
    y_cur = draw_subhead(c, "Our four commitments", y_cur, with_rule=False)
    y_cur -= 10

    c1_x, c1_w = MARGIN_X, 136.0
    c2_x, c2_w = MARGIN_X + 148, 192.0
    c3_x, c3_w = MARGIN_X + 352, CONTENT_W - 352

    draw_rule(c, MARGIN_X, y_cur, PAGE_W - MARGIN_X, color=NAVY, lw=1.1)
    c.saveState()
    c.setFont(FONTS["mono_bold"], 7.1)
    c.setFillColor(GREY)
    c.drawString(c1_x, y_cur - 12, "COMMITMENT")
    c.drawString(c2_x, y_cur - 12, "WHAT IT MEANS")
    c.drawString(c3_x, y_cur - 12, "HOW WE PROVE IT")
    c.restoreState()
    y_cur -= 18
    draw_rule(c, MARGIN_X, y_cur, PAGE_W - MARGIN_X, color=LINE_STRONG, lw=0.7)

    commitments = [
        ("We stay until it runs smoothly", "We do not disappear at launch. We monitor, fix issues fast, and keep improving.", "Service recovery time tracked from day one"),
        ("Knowledge stays with you", "Every system comes with clear guides so know-how stays in the business.", "Documentation reviewed and signed off each stage"),
        ("The right tools, not trendy ones", "We recommend what fits; often the simplest option delivers the best value.", "Every option includes cost and expected return"),
        ("A transfer that actually works", "Your staff or next provider is walked through running and fixing the system.", "A formal transfer checklist in the contract"),
    ]
    for comm, means, proof in commitments:
        rt = y_cur - 7
        h1 = draw_para(c, f"<b>{comm}</b>", ST["body_sm"], c1_x, rt, c1_w)
        h2 = draw_para(c, means, ST["body_sm"], c2_x, rt, c2_w)
        h3 = draw_para(c, proof, ST["muted"], c3_x, rt, c3_w)
        y_cur = rt - max(h1, h2, h3) - 8
        draw_rule(c, MARGIN_X, y_cur, PAGE_W - MARGIN_X, color=LINE, lw=0.5)

    # 2. Five Engineering Principles — Two-column split rows
    y_cur -= 20
    y_cur = draw_subhead(c, "Five engineering principles", y_cur, with_rule=False)
    y_cur -= 8
    draw_rule(c, MARGIN_X, y_cur, PAGE_W - MARGIN_X, color=LINE_STRONG, lw=0.6)

    principles = [
        ("01", "Keep it simple", "No extra complexity until there is a real operational reason for it."),
        ("02", "Running it is part of the job", "Monitoring, backups, cloud budgets, and recovery plans are included, not extras."),
        ("03", "Clear communication", "Plain-language updates and no jargon, so decision-makers know where things stand."),
        ("04", "Standard, proven technology", "Well-supported tools so any qualified engineer can pick up the codebase."),
        ("05", "Security from day one", "Access controls, encryption, and regular updates are built in from the start."),
    ]
    for num, phead, pbody in principles:
        rt = y_cur - 6
        c.saveState()
        c.setFont(FONTS["mono_bold"], 7.8)
        c.setFillColor(BLUE)
        c.drawString(MARGIN_X, rt - 9, num)
        c.restoreState()
        hp1 = draw_para(c, f"<b>{phead}</b>", ST["body_sm"], MARGIN_X + 24, rt, 152)
        hp2 = draw_para(c, pbody, ST["body_sm"], MARGIN_X + 186, rt, CONTENT_W - 186)
        y_cur = rt - max(hp1, hp2) - 6
        draw_rule(c, MARGIN_X, y_cur, PAGE_W - MARGIN_X, color=LINE, lw=0.5)

    # 3. How We Measure Progress — 2 Grouped Columns of 4 Items (DORA vs Operational)
    y_cur -= 20
    y_cur = draw_subhead(c, "How we measure progress", y_cur, with_rule=False)
    y_cur -= 12

    dora_metrics = [
        ("Lead time", "How long a change takes to go live"),
        ("Release frequency", "How often updates ship to production"),
        ("Change failure rate", "How often an update causes an issue"),
        ("Recovery time", "How fast service is restored after an issue"),
    ]
    ops_metrics = [
        ("Rework rate", "How much work has to be redone"),
        ("Uptime", "Percentage of time the system is available"),
        ("Response time", "How quickly support requests are answered"),
        ("Transfer readiness", "Completeness of docs & transfer checklist"),
    ]

    gutter_m = 28.0
    m_col_w = (CONTENT_W - gutter_m) / 2.0

    groups = [
        (MARGIN_X, "DELIVERY VELOCITY & STABILITY (DORA)", TEAL, TEAL_DARK, dora_metrics),
        (MARGIN_X + m_col_w + gutter_m, "SERVICE & HANDOVER HEALTH (OPERATIONAL)", NAVY, BLUE, ops_metrics),
    ]
    for gx, g_label, bar_col, txt_col, items in groups:
        gy = y_cur
        c.saveState()
        c.setFillColor(bar_col)
        c.rect(gx, gy - 1.5, m_col_w, 1.8, stroke=0, fill=1)
        c.setFont(FONTS["mono_bold"], 7.1)
        c.setFillColor(txt_col)
        c.drawString(gx, gy - 14, g_label)
        c.restoreState()
        gy -= 20
        draw_rule(c, gx, gy, gx + m_col_w, color=LINE_STRONG, lw=0.6)

        for mname, mdesc in items:
            rt = gy - 5
            hm1 = draw_para(c, f"<b>{mname}</b>", ST["body_sm"], gx, rt, 96)
            hm2 = draw_para(c, mdesc, ST["muted"], gx + 102, rt, m_col_w - 102)
            gy = rt - max(hm1, hm2) - 5
            draw_rule(c, gx, gy, gx + m_col_w, color=LINE, lw=0.45)

    c.showPage()


# ---------------------------------------------------------------------------
# Page 10: Next Steps & Back Cover (Persuade Mode, Bookend Symmetry)
# ---------------------------------------------------------------------------

def build_page_10(c):
    c.setFillColor(NAVY_DEEP)
    c.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)

    back_img = ASSETS_DIR / "back_visual.png"
    if back_img.exists():
        draw_cropped_image(c, back_img, 0, 0, PAGE_W, PAGE_H)

    # Scrims for crystal-clear reading contrast across steps and contact block
    draw_vertical_scrim(c, 0, PAGE_H - 420, PAGE_W, 420, NAVY_DEEP, alpha_bottom=0.15, alpha_top=0.55)
    draw_vertical_scrim(c, 0, 0, PAGE_W, 360, NAVY_DEEP, alpha_bottom=0.88, alpha_top=0.15)
    draw_blueprint_grid(c, 0, 0, PAGE_W, PAGE_H, step=36, color=WHITE, lw=0.3, alpha=0.045)

    # Running top bookend header matching Page 1
    top_y = PAGE_H - 58
    c.saveState()
    c.setFont(FONTS["sans_semi"], 8.5)
    c.setFillColor(ON_DARK_PRIMARY)
    c.drawString(MARGIN_X, top_y, "Kyron Engineering")
    c.setFont(FONTS["mono_med"], 8)
    c.setFillColor(TEAL)
    c.drawRightString(PAGE_W - MARGIN_X, top_y, "09  /  NEXT STEPS")
    c.restoreState()
    draw_rule(c, MARGIN_X, PAGE_H - 74, PAGE_W - MARGIN_X, color=WHITE, lw=0.6, alpha=0.18)

    # Hero Title
    y_cur = PAGE_H - 118
    back_h1 = ParagraphStyle(
        "back_h1",
        fontName=FONTS["sans_bold"],
        fontSize=28,
        leading=33,
        textColor=WHITE,
    )
    ht = draw_para(c, "Start with a 30-minute conversation.", back_h1, MARGIN_X, y_cur, 430)
    y_cur -= ht + 12

    h_sub = draw_para(
        c,
        "We review your current systems, priorities, and constraints directly, with no sales pitch and no obligation.",
        ST["dark_lead"],
        MARGIN_X,
        y_cur,
        380,
    )
    y_cur -= h_sub + 36

    # 3 Onboarding Steps
    steps = [
        ("01", "Introductory meeting", "A 30 to 45 minute discussion of your business operations and immediate priorities."),
        ("02", "Scope confirmation", "We provide a written scope and fixed fee for the Technology Diagnostic or your defined project."),
        ("03", "Kickoff", "Work begins within 15 business days of written approval."),
    ]
    for num, stitle, sdesc in steps:
        draw_rule(c, MARGIN_X, y_cur, PAGE_W - MARGIN_X, color=WHITE, lw=0.6, alpha=0.18)
        c.saveState()
        c.setFont(FONTS["mono_bold"], 10.5)
        c.setFillColor(TEAL)
        c.drawString(MARGIN_X, y_cur - 25, num)
        c.setFont(FONTS["sans_bold"], 12)
        c.setFillColor(WHITE)
        c.drawString(MARGIN_X + 38, y_cur - 25, stitle)
        c.restoreState()
        hs = draw_para(c, sdesc, ST["dark_body"], MARGIN_X + 38, y_cur - 34, 435)
        y_cur -= max(hs + 50, 74)

    draw_rule(c, MARGIN_X, y_cur, PAGE_W - MARGIN_X, color=WHITE, lw=0.6, alpha=0.18)

    # Architectural Contact Card
    card_h = 186
    card_bot = 116
    c.saveState()
    c.setFillColor(NAVY)
    c.setFillAlpha(0.92)
    c.setStrokeColor(colors.HexColor("#2c4c72"))
    c.setLineWidth(0.8)
    c.rect(MARGIN_X, card_bot, CONTENT_W, card_h, stroke=1, fill=1)
    c.restoreState()
    draw_corners(c, MARGIN_X, card_bot, CONTENT_W, card_h, size=10, color=TEAL, lw=1.5)

    cx = MARGIN_X + 24
    cy = card_bot + card_h - 26
    c.saveState()
    c.setFont(FONTS["mono_bold"], 7.6)
    c.setFillColor(TEAL)
    c.drawString(cx, cy, "DIRECT CONTACT")
    c.setFont(FONTS["sans_bold"], 14.5)
    c.setFillColor(WHITE)
    c.drawString(cx, cy - 24, "Kyron Engineering Technology Solutions")
    c.setFont(FONTS["sans"], 10)
    c.setFillColor(ON_DARK_BODY)
    c.drawString(cx, cy - 44, "Vanezza Angelica A   ·   Co-Founder & CEO")
    c.restoreState()

    draw_rule(c, cx, cy - 60, MARGIN_X + CONTENT_W - 24, color=WHITE, lw=0.6, alpha=0.18)

    c.saveState()
    c.setFont(FONTS["mono_bold"], 7.2)
    c.setFillColor(TEAL)
    c.drawString(cx, cy - 82, "EMAIL")
    c.drawString(cx + 186, cy - 82, "PHONE / WHATSAPP")
    c.drawString(cx + 340, cy - 82, "WEBSITE")

    c.setFont(FONTS["sans_semi"], 9.3)
    c.setFillColor(WHITE)
    c.drawString(cx, cy - 99, "vanezza@kyronengineering.com")
    c.drawString(cx + 186, cy - 99, "+62-812-3853-3523")
    c.drawString(cx + 340, cy - 99, "kyronengineering.com")

    c.setFont(FONTS["sans"], 8.3)
    c.setFillColor(ON_DARK_MUTED)
    c.drawString(cx, cy - 126, "Serving clients across Southeast Asia and globally")
    c.restoreState()

    # Bottom footer wordmark
    draw_rule(c, MARGIN_X, 74, PAGE_W - MARGIN_X, color=WHITE, lw=0.6, alpha=0.18)
    draw_wordmark(c, MARGIN_X, 34, mark_size=22, dark_bg=True)
    c.saveState()
    c.setFont(FONTS["mono_bold"], 8)
    c.setFillColor(TEAL)
    c.drawRightString(PAGE_W - MARGIN_X, 41, "WE BUILD   ·   WE TEACH   ·   YOU OWN.")
    c.restoreState()
    c.showPage()


def main():
    c = canvas.Canvas(str(OUT_PDF), pagesize=A4)
    c.setTitle("Kyron Engineering — Company Profile 2026")
    c.setAuthor("Kyron Engineering Technology Solutions")
    c.setSubject(
        "Technology built for independence. Services, 15-day Diagnostic, Architecture, Governance, and Engagement Options."
    )

    build_page_1(c)
    build_page_2(c)
    build_page_3(c)
    build_page_4(c)
    build_page_5(c)
    build_page_6(c)
    build_page_7(c)
    build_page_8(c)
    build_page_9(c)
    build_page_10(c)

    c.save()
    print(f"Generated {OUT_PDF}")


if __name__ == "__main__":
    main()
