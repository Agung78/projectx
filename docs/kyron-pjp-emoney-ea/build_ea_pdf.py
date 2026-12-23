#!/usr/bin/env python3
"""
Kyron Engineering Technology Solutions — Indonesia PJP E-Money Platform
Enterprise Architecture & Discovery Proposal Blueprint (2026)
10-page A4 Portrait Editorial PDF built with ReportLab, matching kyron-company-profile.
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

# Paths
OUT_DIR = Path(__file__).resolve().parent
PROFILE_DIR = OUT_DIR.parents[1] / "kyron-company-profile"
ASSETS_DIR = PROFILE_DIR / "assets"
FONTS_DIR = PROFILE_DIR / "fonts"
OUT_PDF = OUT_DIR / "Kyron_Indonesia_PJP_EMoney_EA_Blueprint_2026.pdf"

PAGE_W, PAGE_H = A4  # 595.27 x 841.89 pt
MARGIN_X = 48.0
CONTENT_W = PAGE_W - 2 * MARGIN_X  # 499.27 pt
PROSE_W = 388.0
TOTAL_PAGES = 10

# Brand Palette (from kyronengineering.com / kyron-company-profile)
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
AMBER_SOFT = colors.HexColor("#fef7e6")
AMBER_DARK = colors.HexColor("#9a5b00")
AMBER_LINE = colors.HexColor("#f0d394")
RED_SOFT = colors.HexColor("#fdf0f0")
RED_DARK = colors.HexColor("#a61b1b")
MIST = colors.HexColor("#f4f7fb")
LINE = colors.HexColor("#dce3ec")
LINE_STRONG = colors.HexColor("#c3cfde")
WHITE = colors.HexColor("#ffffff")

ON_DARK_PRIMARY = colors.HexColor("#f1f5f9")
ON_DARK_BODY = colors.HexColor("#d5e2f2")
ON_DARK_MUTED = colors.HexColor("#9db2cc")


def register_fonts():
    """Register authentic Plus Jakarta Sans & JetBrains Mono static TTFs."""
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
        sans_med = "Jakarta-Medium" if j_med.exists() else sans_reg
        sans_semi = "Jakarta-SemiBold" if j_semi.exists() else sans_bold
        if j_med.exists():
            pdfmetrics.registerFont(TTFont("Jakarta-Medium", str(j_med)))
        if j_semi.exists():
            pdfmetrics.registerFont(TTFont("Jakarta-SemiBold", str(j_semi)))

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
        mono_med = "JetBrains-Medium" if m_med.exists() else mono_reg
        mono_semi = "JetBrains-SemiBold" if m_semi.exists() else mono_med
        if m_med.exists():
            pdfmetrics.registerFont(TTFont("JetBrains-Medium", str(m_med)))
        if m_semi.exists():
            pdfmetrics.registerFont(TTFont("JetBrains-SemiBold", str(m_semi)))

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
        "h1": ParagraphStyle("h1", fontName=FONTS["sans_bold"], fontSize=20.5, leading=24.5, textColor=NAVY),
        "h2": ParagraphStyle("h2", fontName=FONTS["sans_bold"], fontSize=12.0, leading=15.5, textColor=NAVY),
        "h3": ParagraphStyle("h3", fontName=FONTS["sans_semi"], fontSize=9.4, leading=12.6, textColor=NAVY),
        "lead": ParagraphStyle("lead", fontName=FONTS["sans"], fontSize=9.6, leading=14.4, textColor=SLATE),
        "body": ParagraphStyle("body", fontName=FONTS["sans"], fontSize=8.4, leading=12.6, textColor=SLATE),
        "body_sm": ParagraphStyle("body_sm", fontName=FONTS["sans"], fontSize=7.7, leading=11.0, textColor=SLATE),
        "body_xs": ParagraphStyle("body_xs", fontName=FONTS["sans"], fontSize=7.1, leading=9.8, textColor=SLATE),
        "muted": ParagraphStyle("muted", fontName=FONTS["sans"], fontSize=7.4, leading=10.6, textColor=GREY),
        "muted_xs": ParagraphStyle("muted_xs", fontName=FONTS["sans"], fontSize=6.8, leading=9.4, textColor=GREY),
        "mono_xs": ParagraphStyle("mono_xs", fontName=FONTS["mono"], fontSize=6.4, leading=8.8, textColor=GREY),
        "dark_lead": ParagraphStyle("dark_lead", fontName=FONTS["sans"], fontSize=10.6, leading=16.0, textColor=ON_DARK_BODY),
        "dark_body": ParagraphStyle("dark_body", fontName=FONTS["sans"], fontSize=9.2, leading=14.0, textColor=ON_DARK_BODY),
    }


ST = make_styles()


# ---------------------------------------------------------------------------
# Shared Primitives
# ---------------------------------------------------------------------------

def draw_para(c, text, style, x, y_top, max_w):
    p = Paragraph(text, style)
    _, h = p.wrapOn(c, max_w, 1200)
    p.drawOn(c, x, y_top - h)
    return h


def measure_para(c, text, style, max_w):
    p = Paragraph(text, style)
    _, h = p.wrapOn(c, max_w, 1200)
    return h


def draw_rule(c, x1, y, x2, color=LINE, lw=0.6, alpha=1.0):
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(lw)
    if alpha < 1.0:
        c.setStrokeAlpha(alpha)
    c.line(x1, y, x2, y)
    c.restoreState()


def draw_corners(c, x, y_bottom, w, h, size=8, color=NAVY, lw=1.3):
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(lw)
    y_top = y_bottom + h
    c.line(x, y_top, x + size, y_top)
    c.line(x, y_top, x, y_top - size)
    xr = x + w
    c.line(xr, y_bottom, xr - size, y_bottom)
    c.line(xr, y_bottom, xr, y_bottom + size)
    c.restoreState()


def draw_panel(c, x, y_bottom, w, h, fill=MIST, border=LINE, lw=0.65, corners=False, corner_color=NAVY, radius=0):
    c.saveState()
    if fill is not None:
        c.setFillColor(fill)
    if border is not None:
        c.setStrokeColor(border)
        c.setLineWidth(lw)
    if radius > 0:
        c.roundRect(x, y_bottom, w, h, radius, stroke=1 if border else 0, fill=1 if fill else 0)
    else:
        c.rect(x, y_bottom, w, h, stroke=1 if border else 0, fill=1 if fill else 0)
    c.restoreState()
    if corners:
        draw_corners(c, x, y_bottom, w, h, size=8, color=corner_color, lw=1.25)


def draw_pill(c, x, y_bottom, text, bg=TEAL_SOFT, fg=TEAL_DARK, border=None, font_size=6.2, pad_x=6, h=13):
    tw = c.stringWidth(text, FONTS["mono_bold"], font_size)
    pw = tw + 2 * pad_x
    c.saveState()
    c.setFillColor(bg)
    if border is not None:
        c.setStrokeColor(border)
        c.setLineWidth(0.55)
    c.roundRect(x, y_bottom, pw, h, 2.2, stroke=1 if border else 0, fill=1)
    c.setFont(FONTS["mono_bold"], font_size)
    c.setFillColor(fg)
    c.drawString(x + pad_x, y_bottom + (h - font_size) / 2.0 + 0.8, text)
    c.restoreState()
    return pw


def draw_arrow(c, x1, y1, x2, y2, color=GREY_MUTED, lw=0.85, head=3.2, dashed=False, bidir=False):
    import math
    c.saveState()
    c.setStrokeColor(color)
    c.setFillColor(color)
    c.setLineWidth(lw)
    if dashed:
        c.setDash(2.5, 2.0)
    c.line(x1, y1, x2, y2)
    c.setDash()
    ang = math.atan2(y2 - y1, x2 - x1)
    for px, py, a in ([(x2, y2, ang)] + ([(x1, y1, ang + math.pi)] if bidir else [])):
        p = c.beginPath()
        p.moveTo(px, py)
        p.lineTo(px - head * math.cos(a - 0.52), py - head * math.sin(a - 0.52))
        p.lineTo(px - head * math.cos(a + 0.52), py - head * math.sin(a + 0.52))
        p.close()
        c.drawPath(p, stroke=0, fill=1)
    c.restoreState()


def draw_k_mark(c, x, y_bottom, size, dark_bg=False):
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


def draw_vertical_scrim(c, x, y_bottom, w, h, color, alpha_bottom, alpha_top, steps=36):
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


def draw_cropped_image(c, img_path, dst_x, dst_y, dst_w, dst_h):
    with Image.open(img_path) as im:
        iw, ih = im.size
    target_ratio = dst_w / float(dst_h)
    src_ratio = iw / float(ih)
    src_w, src_h = float(iw), float(ih)
    if src_ratio > target_ratio:
        src_w = src_h * target_ratio
    else:
        src_h = src_w / target_ratio
    src_x0 = (iw - src_w) / 2.0
    src_y0 = (ih - src_h) / 2.0
    scale = dst_w / src_w
    full_w, full_h = iw * scale, ih * scale
    src_bottom_px = ih - (src_y0 + src_h)
    c.saveState()
    clip = c.beginPath()
    clip.rect(dst_x, dst_y, dst_w, dst_h)
    c.clipPath(clip, stroke=0, fill=0)
    c.drawImage(str(img_path), dst_x - src_x0 * scale, dst_y - src_bottom_px * scale,
                width=full_w, height=full_h, preserveAspectRatio=False, mask="auto")
    c.restoreState()


def draw_feathered_cover_art(c, img_path, dst_x, dst_y, dst_w, dst_h, bg_rgb=(245, 248, 253)):
    im = Image.open(img_path).convert("RGB")
    iw, ih = im.size
    arr = np.array(im, dtype=np.float32)
    ax = np.ones(iw, dtype=np.float32)
    ay = np.ones(ih, dtype=np.float32)
    fade_l, fade_r, top_zero, top_full, fade_bot = 85, 75, 360, 630, 520
    ax[:fade_l] = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, fade_l, dtype=np.float32))
    ax[-fade_r:] = 0.5 - 0.5 * np.cos(np.linspace(np.pi, 0, fade_r, dtype=np.float32))
    ay[:top_zero] = 0.0
    ay[top_zero:top_full] = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, top_full - top_zero, dtype=np.float32))
    ay[-fade_bot:] = 0.5 - 0.5 * np.cos(np.linspace(np.pi, 0, fade_bot, dtype=np.float32))
    alpha = ay[:, None] * ax[None, :]
    bg = np.array(bg_rgb, dtype=np.float32)[None, None, :]
    blended = np.clip(arr * alpha[:, :, None] + bg * (1.0 - alpha[:, :, None]), 0, 255).astype(np.uint8)
    c.drawImage(ImageReader(Image.fromarray(blended, mode="RGB")),
                dst_x, dst_y, width=dst_w, height=dst_h, preserveAspectRatio=True, mask="auto")


def draw_page_chrome(c, page_num, chapter_num, section_name):
    c.saveState()
    top_y = PAGE_H - 34
    c.setFont(FONTS["sans_semi"], 7.5)
    c.setFillColor(NAVY)
    c.drawString(MARGIN_X, top_y, "Kyron Engineering")
    c.setFont(FONTS["mono_med"], 7.0)
    c.setFillColor(GREY)
    c.drawRightString(PAGE_W - MARGIN_X, top_y, f"{chapter_num}  /  {section_name.upper()}")
    draw_rule(c, MARGIN_X, top_y - 8, PAGE_W - MARGIN_X, color=LINE, lw=0.6)

    bot_y = 26
    draw_rule(c, MARGIN_X, bot_y + 13, PAGE_W - MARGIN_X, color=LINE, lw=0.6)
    c.setFont(FONTS["sans"], 7.3)
    c.setFillColor(GREY)
    c.drawString(MARGIN_X, bot_y, "kyronengineering.com   ·   Indonesia PJP E-Money EA Blueprint 2026")
    c.setFont(FONTS["mono_bold"], 7.3)
    c.setFillColor(NAVY)
    c.drawRightString(PAGE_W - MARGIN_X, bot_y, f"{page_num:02d} / {TOTAL_PAGES:02d}")
    c.restoreState()


def draw_section_header(c, chapter_tag, title, subtitle=None, y_top=None, max_title_w=465, max_sub_w=PROSE_W):
    if y_top is None:
        y_top = PAGE_H - 58
    c.saveState()
    c.setFillColor(TEAL)
    c.rect(MARGIN_X, y_top - 7.5, 14, 1.8, stroke=0, fill=1)
    c.setFont(FONTS["mono_bold"], 7.2)
    c.setFillColor(BLUE)
    c.drawString(MARGIN_X + 20, y_top - 8.5, chapter_tag.upper())
    c.restoreState()
    y_cur = y_top - 17
    y_cur -= draw_para(c, title, ST["h1"], MARGIN_X, y_cur, max_title_w)
    if subtitle:
        y_cur -= 5
        y_cur -= draw_para(c, subtitle, ST["lead"], MARGIN_X, y_cur, max_sub_w)
    return y_cur


def draw_subhead(c, title, y_top, with_rule=True):
    y_cur = y_top
    if with_rule:
        draw_rule(c, MARGIN_X, y_cur, PAGE_W - MARGIN_X, color=LINE, lw=0.6)
        y_cur -= 10
    h = draw_para(c, title, ST["h2"], MARGIN_X, y_cur, CONTENT_W)
    return y_cur - h


# ---------------------------------------------------------------------------
# Page 1: Cover
# ---------------------------------------------------------------------------

def build_page_1(c):
    cover_bg = colors.HexColor("#f5f8fd")
    c.setFillColor(cover_bg)
    c.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)

    hero_asset = ASSETS_DIR / "Gemini_Generated_Image_09cb56cc56459ceb.jpeg"
    if hero_asset.exists():
        art_w = 402.0
        art_h = art_w * (2720.0 / 1530.0)
        draw_feathered_cover_art(c, hero_asset, 140.0, -4.0, art_w, art_h, bg_rgb=(245, 248, 253))

    draw_wordmark(c, MARGIN_X, PAGE_H - 64, mark_size=24, dark_bg=False)
    c.saveState()
    c.setFont(FONTS["mono_bold"], 7.6)
    c.setFillColor(BLUE)
    c.drawRightString(PAGE_W - MARGIN_X, PAGE_H - 55, "EA BLUEPRINT  ·  2026")
    c.restoreState()
    draw_rule(c, MARGIN_X, PAGE_H - 78, PAGE_W - MARGIN_X, color=LINE_STRONG, lw=0.7)

    y_cur = PAGE_H - 104
    c.saveState()
    c.setFillColor(TEAL)
    c.rect(MARGIN_X, y_cur + 2.2, 16, 2, stroke=0, fill=1)
    c.setFont(FONTS["mono_bold"], 7.4)
    c.setFillColor(BLUE)
    c.drawString(MARGIN_X + 23, y_cur, "KYRON ENGINEERING TECHNOLOGY SOLUTIONS")
    c.restoreState()

    hero_style = ParagraphStyle("hero", fontName=FONTS["sans_bold"], fontSize=35, leading=39.5, textColor=NAVY)
    y_cur -= 14
    y_cur -= draw_para(c, "Indonesia PJP<br/>E-Money Platform.", hero_style, MARGIN_X, y_cur, CONTENT_W - 20) + 10

    cover_lead = ParagraphStyle("cover_lead", fontName=FONTS["sans"], fontSize=10.2, leading=15.0, textColor=SLATE)
    y_cur -= draw_para(
        c,
        "Enterprise architecture, scope of work, and phased delivery plan for a greenfield Bank Indonesia PJP Category 1 e-money platform.",
        cover_lead, MARGIN_X, y_cur, 435
    ) + 14

    tag_text = "DISCOVERY   ·   BUILD & OPERATE   ·   HANDOVER"
    tag_w = c.stringWidth(tag_text, FONTS["mono_bold"], 7.9) + 28
    tag_h = 25
    tag_y = y_cur - tag_h
    c.saveState()
    c.setFillColor(NAVY)
    c.rect(MARGIN_X, tag_y, tag_w, tag_h, stroke=0, fill=1)
    c.setFillColor(TEAL)
    c.rect(MARGIN_X, tag_y, 3.2, tag_h, stroke=0, fill=1)
    c.setFont(FONTS["mono_bold"], 7.9)
    c.setFillColor(WHITE)
    c.drawString(MARGIN_X + 14, tag_y + 9, tag_text)
    c.restoreState()

    # Deep Navy Base Band
    base_h = 142.0
    c.saveState()
    c.setFillColor(NAVY)
    c.rect(0, 0, PAGE_W, base_h, stroke=0, fill=1)
    c.setFillColor(TEAL)
    c.rect(0, base_h - 3.0, PAGE_W, 3.0, stroke=0, fill=1)
    c.restoreState()

    cols = [
        ("2–4 Weeks", "Phase 0 Discovery to lock PJP license scope, partner readiness, ADRs, and costed build plan."),
        ("Approach A", "Modular custom core with replaceable adapters for Indonesia's regulated payment rails."),
        ("Build & Handover", "End-to-end engineering, managed launch operations, and structured transfer to your team."),
    ]
    cw = CONTENT_W / 3.0
    col_style = ParagraphStyle("cov_col", fontName=FONTS["sans"], fontSize=8.0, leading=11.8, textColor=ON_DARK_BODY)
    for i, (head, desc) in enumerate(cols):
        cx = MARGIN_X + i * cw
        c.saveState()
        c.setFillColor(TEAL)
        c.rect(cx, base_h - 22, 16, 1.8, stroke=0, fill=1)
        c.setFont(FONTS["sans_bold"], 12.0)
        c.setFillColor(WHITE)
        c.drawString(cx, base_h - 40, head)
        c.restoreState()
        draw_para(c, desc, col_style, cx, base_h - 49, cw - 18)

    draw_rule(c, MARGIN_X, 38, PAGE_W - MARGIN_X, color=WHITE, lw=0.5, alpha=0.16)
    c.saveState()
    c.setFont(FONTS["sans"], 7.8)
    c.setFillColor(ON_DARK_MUTED)
    c.drawString(MARGIN_X, 22, "Prepared for Bank Indonesia PJP Category 1 E-Money Implementation")
    c.setFont(FONTS["mono_bold"], 7.8)
    c.setFillColor(TEAL)
    c.drawRightString(PAGE_W - MARGIN_X, 22, "www.kyronengineering.com")
    c.restoreState()
    c.showPage()


# ---------------------------------------------------------------------------
# Page 2: Executive Overview & Regulatory Fit
# ---------------------------------------------------------------------------

def build_page_2(c):
    draw_page_chrome(c, 2, "01", "Scope & Delivery Plan")
    y_cur = draw_section_header(
        c,
        "01  ·  Scope & Delivery Plan",
        "What we can do & how<br/>we execute the launch.",
        subtitle=None,
    )
    y_cur -= 14

    # Left prose + Right callout box
    left_w = 304
    right_x = MARGIN_X + left_w + 22
    right_w = CONTENT_W - left_w - 22

    h1 = draw_para(
        c,
        "As a <b>Bank Indonesia PJP (Penyedia Jasa Pembayaran) Category 1 e-money licensee</b> building from scratch, the platform must meet strict regulatory accountability across its core payment ledger, 1:1 Dana Float reconciliation, audit trails, security, and disaster recovery.",
        ST["lead"], MARGIN_X, y_cur, left_w
    )
    h2 = draw_para(
        c,
        "This proposal outlines <b>what Kyron Engineering can deliver and how we structure execution</b> — from locking scope and partner readiness in Phase 0 Discovery through core engineering, rail certification, live operations, and full team handover.",
        ST["body"], MARGIN_X, y_cur - h1 - 10, left_w
    )

    box_h = 152
    draw_panel(c, right_x, y_cur - box_h, right_w, box_h, fill=MIST, border=LINE, lw=0.6)
    c.saveState()
    c.setFillColor(TEAL)
    c.rect(right_x, y_cur - 2.0, right_w, 2.0, stroke=0, fill=1)
    c.restoreState()

    bx, by = right_x + 14, y_cur - 16
    facts = [
        ("PROJECT CONTEXT", "BI PJP Category 1 e-money holder, greenfield build (no existing apps or core infra)."),
        ("ARCHITECTURE APPROACH", "Approach A: Modular Custom Core + Local Regulated Rail Adapters."),
        ("STANDARDS ALIGNMENT", "ArchiMate 3.x · C4 Model + Structurizr DSL · arc42 (ESSENTIAL) · MADR ADRs."),
    ]
    for label, text in facts:
        c.saveState()
        c.setFont(FONTS["mono_bold"], 6.6)
        c.setFillColor(BLUE)
        c.drawString(bx, by, label)
        c.restoreState()
        by -= 9
        by -= draw_para(c, text, ST["body_xs"], bx, by, right_w - 28) + 11

    y_cur = y_cur - max(h1 + 10 + h2, box_h) - 22

    # 2x2 What We Can Do
    y_cur = draw_subhead(c, "What we can do", y_cur) - 14
    col_w = (CONTENT_W - 24) / 2.0
    pillars = [
        ("01", "Discovery & regulatory architecture",
         "Confirm PJP Cat-1 sub-activities, assess bank and switch readiness, and lock C4/arc42 blueprints, ADRs, and a costed build roadmap."),
        ("02", "Core wallet, e-KYC & ledger build",
         "Engineer mobile apps, ops portal, e-KYC onboarding, and an immutable double-entry ledger inside your own Jakarta cloud account."),
        ("03", "Regulated rails & compliance automation",
         "Integrate KBMI 4 Escrow VAs, QRIS/ASPI switching, BI-FAST, SNAP BI APIs, automated 3-way reconciliation, and BI/PPATK reporting."),
        ("04", "Managed launch ops & team handover",
         "Operate monitoring, backups, incident response, and quarterly DR drills under SLA, then train and transition full control to your team."),
    ]
    for idx, (num, ptitle, pdesc) in enumerate(pillars):
        row, col = divmod(idx, 2)
        px = MARGIN_X + col * (col_w + 24)
        py = y_cur - row * 82
        c.saveState()
        c.setFillColor(TEAL if idx % 2 == 0 else NAVY)
        c.rect(px, py - 2, 18, 2.0, stroke=0, fill=1)
        c.setFont(FONTS["mono_bold"], 7.0)
        c.setFillColor(BLUE)
        c.drawString(px + 24, py - 3.5, num)
        c.restoreState()
        ht = draw_para(c, f"<b>{ptitle}</b>", ST["h3"], px, py - 11, col_w)
        draw_para(c, pdesc, ST["body_sm"], px, py - 14 - ht, col_w)

    y_cur -= 176

    # 4-Phase Delivery Summary Table
    y_cur = draw_subhead(c, "The delivery plan — phased roadmap", y_cur) - 10
    headers = [("PHASE", 96), ("FOCUS & KEY SCOPE", 248), ("EXIT GATE / OUTCOME", CONTENT_W - 344)]
    c.saveState()
    c.setFillColor(NAVY)
    c.rect(MARGIN_X, y_cur - 19, CONTENT_W, 19, stroke=0, fill=1)
    hx = MARGIN_X + 8
    for label, hw in headers:
        c.setFont(FONTS["mono_bold"], 6.8)
        c.setFillColor(WHITE)
        c.drawString(hx, y_cur - 12.5, label)
        hx += hw
    c.restoreState()
    y_cur -= 19

    phases = [
        ("Phase 0 · Discovery", "2–4 weeks. BI PJP Cat-1 scope & PSP tier review, partner readiness, target C4/arc42 blueprint, ADR sign-off, costed roadmap.", "Client owns full EA blueprint & signed-off ADRs."),
        ("Phase 1 · Core MVP", "Mobile app, API gateway, e-KYC, immutable double-entry ledger, Escrow VA top-up, P2P transfers, ops portal, observability.", "1:1 float reconciliation proven in staging + clean pen-test."),
        ("Phase 2 · Rails & Ops", "QRIS / ASPI switching, BI-FAST, SNAP BI open APIs, AML/risk engine, automated 3-way recon, BI & PPATK reporting.", "Bank/switch certification & BI readiness review passed."),
        ("Phase 3 · Handover", "Load testing, Multi-AZ failover/DR drill, ISO 27001 evidence, runbooks, progressive training of client engineering team.", "Transfer checklist 100% signed; team runs DR solo."),
    ]
    for i, (ph, scope, gate) in enumerate(phases):
        bg = WHITE if i % 2 == 0 else MIST
        rh = 40
        draw_panel(c, MARGIN_X, y_cur - rh, CONTENT_W, rh, fill=bg, border=LINE, lw=0.45)
        draw_para(c, f"<b>{ph}</b>", ST["body_sm"], MARGIN_X + 8, y_cur - 9, 84)
        draw_para(c, scope, ST["body_xs"], MARGIN_X + 104, y_cur - 8, 238)
        draw_para(c, gate, ST["muted_xs"], MARGIN_X + 352, y_cur - 8, CONTENT_W - 360)
        y_cur -= rh

    # Status note at bottom
    y_cur -= 14
    draw_panel(c, MARGIN_X, y_cur - 34, CONTENT_W, 34, fill=BLUE_SOFT, border=colors.HexColor("#c7d9f8"), lw=0.6)
    draw_para(
        c,
        "<b>Pre-Discovery Baseline:</b> All architectural decisions in this blueprint are marked <b>PROPOSED</b>. Permitted PJP Cat-1 sub-activities, PSP tier, banking/rail partners, and peak TPS targets will be locked in Phase 0 Discovery.",
        ST["body_xs"], MARGIN_X + 12, y_cur - 8, CONTENT_W - 24
    )
    c.showPage()


# ---------------------------------------------------------------------------
# Page 3: Enterprise Capability Map (ArchiMate 3.x)
# ---------------------------------------------------------------------------

def build_page_3(c):
    draw_page_chrome(c, 3, "02", "Enterprise Capability Map")
    y_cur = draw_section_header(
        c,
        "02  ·  ArchiMate 3.x Layered View",
        "From regulatory goals to<br/>running cloud infrastructure.",
        "Every business capability maps to traceable software containers using stable ea:kyron:pjp:* identifiers.",
    )
    y_cur -= 16

    # Native Vector ArchiMate 5-Layer Diagram
    layers = [
        ("MOTIVATION", colors.HexColor("#f3effa"), colors.HexColor("#d3c4ec"), colors.HexColor("#5b3a8c"),
         ["BI PJP Compliance & 1:1 Float", "Full Client IP Ownership", "Indonesia Data Residency & HA"], "realized by"),
        ("CAPABILITIES", colors.HexColor("#fff6e8"), colors.HexColor("#f1d8ad"), colors.HexColor("#9a5b00"),
         ["Onboarding & e-KYC", "Wallet Mgmt", "Ledger & Float", "Payments / QRIS", "Risk, AML & Recon", "Reg Reporting", "Ops & Transfer"], "realized by"),
        ("BUSINESS", colors.HexColor("#fefbe8"), colors.HexColor("#ebe09e"), colors.HexColor("#7a6800"),
         ["Verify Identity & Tier", "Execute Top-Up / P2P / QRIS", "Reconcile Float & Settle", "File BI & PPATK Reports"], "served by"),
        ("APPLICATION", colors.HexColor("#edf3fe"), colors.HexColor("#bdd2f6"), BLUE,
         [
             ["mobile-app", "backoffice-portal", "api-gateway", "identity-kyc", "wallet-orchestrator"],
             ["core-ledger", "rail-adapter-hub", "risk-recon-engine", "reg-reporting"],
         ], "served by"),
        ("TECHNOLOGY", colors.HexColor("#eafaf6"), colors.HexColor("#a9e3d4"), TEAL_DARK,
         ["PostgreSQL Multi-AZ", "Event Bus (Kafka/NATS)", "Redis Cache", "Observability & WORM Logs", "Jakarta Cloud Region"], None),
    ]

    label_w = 78
    inner_x = MARGIN_X + label_w + 8
    inner_w = CONTENT_W - label_w - 16
    layer_h = 46
    gap_y = 11

    for li, (lname, bg, border, fg, items, rel_label) in enumerate(layers):
        is_multi = isinstance(items[0], list)
        cur_layer_h = 64 if is_multi else layer_h
        ly_bot = y_cur - cur_layer_h
        draw_panel(c, MARGIN_X, ly_bot, CONTENT_W, cur_layer_h, fill=bg, border=border, lw=0.7)
        # Left vertical layer tab
        c.saveState()
        c.setFillColor(fg)
        c.rect(MARGIN_X, ly_bot, 3.2, cur_layer_h, stroke=0, fill=1)
        c.setFont(FONTS["mono_bold"], 6.1)
        c.drawString(MARGIN_X + 9, ly_bot + cur_layer_h / 2.0 - 2.0, lname)
        c.restoreState()

        # Boxes inside layer (single row or 2-row grid for canonical Application slugs)
        if is_multi:
            bh = 22
            row_gap = 5
            for ri, row_items in enumerate(items):
                n = len(row_items)
                box_gap = 5.0
                bw = (inner_w - (n - 1) * box_gap) / float(n)
                by = ly_bot + 7.5 + (bh + row_gap if ri == 0 else 0)
                for j, text in enumerate(row_items):
                    bx = inner_x + j * (bw + box_gap)
                    draw_panel(c, bx, by, bw, bh, fill=WHITE, border=border, lw=0.6, radius=2)
                    st_lbl = ParagraphStyle(
                        f"am_{li}_{ri}_{j}", fontName=FONTS["mono_bold"],
                        fontSize=5.9 if len(text) > 16 else 6.2,
                        leading=7.2, textColor=NAVY, alignment=1
                    )
                    p = Paragraph(text, st_lbl)
                    _, ph = p.wrapOn(c, bw - 3, bh)
                    p.drawOn(c, bx + 1.5, by + (bh - ph) / 2.0)
        else:
            n = len(items)
            box_gap = 4.5
            bw = (inner_w - (n - 1) * box_gap) / float(n)
            bh = 28
            by = ly_bot + (cur_layer_h - bh) / 2.0
            for j, text in enumerate(items):
                bx = inner_x + j * (bw + box_gap)
                draw_panel(c, bx, by, bw, bh, fill=WHITE, border=border, lw=0.6, radius=2)
                st_lbl = ParagraphStyle(
                    f"am_{li}_{j}", fontName=FONTS["sans_semi"],
                    fontSize=6.4 if n >= 7 else 6.9,
                    leading=7.4, textColor=NAVY, alignment=1
                )
                p = Paragraph(text, st_lbl)
                _, ph = p.wrapOn(c, bw - 4, bh)
                p.drawOn(c, bx + 2, by + (bh - ph) / 2.0)

        # Connector between layers
        if rel_label:
            ay_top = ly_bot - 1
            ay_bot = ly_bot - gap_y + 1
            draw_arrow(c, MARGIN_X + CONTENT_W * 0.32, ay_bot, MARGIN_X + CONTENT_W * 0.32, ay_top, color=fg, lw=0.8, head=2.8, dashed=(li == 0))
            draw_arrow(c, MARGIN_X + CONTENT_W * 0.68, ay_bot, MARGIN_X + CONTENT_W * 0.68, ay_top, color=fg, lw=0.8, head=2.8, dashed=(li == 0))
            c.saveState()
            c.setFont(FONTS["mono_med"], 5.8)
            c.setFillColor(GREY)
            c.drawCentredString(MARGIN_X + CONTENT_W * 0.5, (ay_top + ay_bot) / 2.0 - 2.0, f"« {rel_label} »")
            c.restoreState()

        y_cur = ly_bot - gap_y

    y_cur -= 14

    # Traceability Matrix
    y_cur = draw_subhead(c, "Capability <font name='JetBrains-SemiBold'>→</font> Application <font name='JetBrains-SemiBold'>→</font> Technology Traceability", y_cur) - 10
    cols = [("CAPABILITY (URN)", 142), ("PHASE", 60), ("REALIZED BY (CONTAINERS / EXT)", 188), ("TECH HOSTING", CONTENT_W - 390)]
    c.saveState()
    c.setFillColor(NAVY)
    c.rect(MARGIN_X, y_cur - 18, CONTENT_W, 18, stroke=0, fill=1)
    hx = MARGIN_X + 6
    for label, hw in cols:
        c.setFont(FONTS["mono_bold"], 6.1)
        c.setFillColor(WHITE)
        c.drawString(hx, y_cur - 12, label)
        hx += hw
    c.restoreState()
    y_cur -= 18

    rows = [
        ("Onboarding & e-KYC\n<font color='#7b8a9c' size='5.8'>capability:onboarding-kyc</font>", "Phase 1", "mobile-app, identity-kyc, ekyc-provider", "core-db, observability"),
        ("Wallet & Account Mgmt\n<font color='#7b8a9c' size='5.8'>capability:wallet-mgmt</font>", "Phase 1", "mobile-app, api-gateway, wallet-orchestrator", "core-db, cache-store"),
        ("Immutable Ledger & Float\n<font color='#7b8a9c' size='5.8'>capability:ledger-float</font>", "Phase 1", "core-ledger, backoffice-portal", "core-db, event-bus"),
        ("Payments, Top-Up & QRIS\n<font color='#7b8a9c' size='5.8'>capability:payments-rails</font>", "Phase 1–2", "wallet-orchestrator, rail-adapter-hub, escrow-bank, qris-switch", "cache-store, event-bus"),
        ("Risk, AML & Recon\n<font color='#7b8a9c' size='5.8'>capability:risk-recon</font>", "Phase 1–2", "risk-recon-engine, backoffice-portal, aml-screening", "core-db, event-bus"),
        ("Regulatory Reporting\n<font color='#7b8a9c' size='5.8'>capability:reg-reporting</font>", "Phase 2", "reg-reporting, backoffice-portal, regulators (BI/PPATK)", "core-db, observability"),
        ("Ops & Ownership Transfer\n<font color='#7b8a9c' size='5.8'>capability:ops-transfer</font>", "Phase 1–3", "observability, backoffice-portal", "Jakarta Cloud, IaC, ADRs"),
    ]
    for i, (cap, ph, app, tech) in enumerate(rows):
        rh = 32
        bg = WHITE if i % 2 == 0 else MIST
        draw_panel(c, MARGIN_X, y_cur - rh, CONTENT_W, rh, fill=bg, border=LINE, lw=0.45)
        draw_para(c, cap.replace("\n", "<br/>"), ST["body_xs"], MARGIN_X + 6, y_cur - 6, 134)
        draw_para(c, f"<b>{ph}</b>", ST["body_xs"], MARGIN_X + 146, y_cur - 10, 56)
        draw_para(c, app, ST["mono_xs"], MARGIN_X + 206, y_cur - 8, 180)
        draw_para(c, tech, ST["muted_xs"], MARGIN_X + 394, y_cur - 8, CONTENT_W - 400)
        y_cur -= rh

    y_cur -= 10
    draw_para(
        c,
        "<i>Model note:</i> All IDs share the prefix <b>ea:kyron:pjp:*</b> and match the Structurizr DSL workspace (workspace.dsl) and arc42 documentation. Import into Archi (.archimate) if formal ArchiMate glyphs are required during regulatory submission.",
        ST["muted_xs"], MARGIN_X, y_cur, CONTENT_W
    )
    c.showPage()


# ---------------------------------------------------------------------------
# Page 4: C4 System Context & Regulatory Constraints
# ---------------------------------------------------------------------------

def build_page_4(c):
    draw_page_chrome(c, 4, "03", "System Context & Constraints")
    y_cur = draw_section_header(
        c,
        "03  ·  C4 Level 1 & arc42 §2–3",
        "System context &<br/>regulatory boundaries.",
        "Who uses the platform, which Indonesian regulated rails it connects to, and the constraints shaping the design.",
    )
    y_cur -= 16

    # Native Vector C4 System Context Diagram Panel
    diag_h = 282
    diag_bot = y_cur - diag_h
    draw_panel(c, MARGIN_X, diag_bot, CONTENT_W, diag_h, fill=MIST, border=LINE, lw=0.65, corners=True, corner_color=NAVY)
    c.saveState()
    c.setFont(FONTS["mono_bold"], 6.3)
    c.setFillColor(BLUE)
    c.drawString(MARGIN_X + 12, y_cur - 14, "C4 SYSTEM CONTEXT  ·  ea:kyron:pjp:system:emoney-platform")
    c.restoreState()

    # Left: 3 Actors
    actors = [
        ("Retail Consumer", "Wallet, top-up, P2P & QRIS", "HTTPS / Mobile"),
        ("Merchant / Partner", "QRIS accept & SNAP APIs", "HTTPS / SNAP"),
        ("Ops & Compliance", "Recon, KYC, AML & reports", "SSO + MFA"),
    ]
    ax = MARGIN_X + 14
    aw, ah = 104, 54
    ay_positions = [diag_bot + 194, diag_bot + 114, diag_bot + 34]

    # Center: Main System
    sx = MARGIN_X + 174
    sw, sh = 122, 118
    sy = diag_bot + (diag_h - sh) / 2.0 - 4
    draw_panel(c, sx, sy, sw, sh, fill=NAVY, border=NAVY_DEEP, lw=1.0, radius=4)
    c.saveState()
    c.setFillColor(TEAL)
    c.rect(sx, sy + sh - 3.0, sw, 3.0, stroke=0, fill=1)
    c.setFont(FONTS["mono_bold"], 6.0)
    c.setFillColor(TEAL)
    c.drawCentredString(sx + sw / 2.0, sy + sh - 20, "SOFTWARE SYSTEM")
    c.setFont(FONTS["sans_bold"], 10.5)
    c.setFillColor(WHITE)
    c.drawCentredString(sx + sw / 2.0, sy + sh - 38, "PJP E-Money")
    c.drawCentredString(sx + sw / 2.0, sy + sh - 52, "Platform")
    c.restoreState()
    st_sys = ParagraphStyle("sys_desc", fontName=FONTS["sans"], fontSize=6.6, leading=9.2, textColor=ON_DARK_BODY, alignment=1)
    draw_para(c, "Core ledger, wallet orchestration, e-KYC, rail adapters, recon & reporting", st_sys, sx + 10, sy + 52, sw - 20)

    for (title, desc, proto), ay in zip(actors, ay_positions):
        draw_panel(c, ax, ay, aw, ah, fill=BLUE_SOFT, border=colors.HexColor("#9dbbf0"), lw=0.75, radius=3)
        c.saveState()
        c.setFont(FONTS["mono_bold"], 5.3)
        c.setFillColor(BLUE)
        c.drawString(ax + 8, ay + ah - 11, "PERSON")
        c.setFont(FONTS["sans_bold"], 7.6)
        c.setFillColor(NAVY)
        c.drawString(ax + 8, ay + ah - 24, title)
        c.setFont(FONTS["sans"], 6.2)
        c.setFillColor(SLATE)
        c.drawString(ax + 8, ay + ah - 36, desc)
        c.restoreState()
        cy_a = ay + ah / 2.0
        target_y = sy + sh * 0.72 if ay > diag_bot + 150 else (sy + sh * 0.5 if ay > diag_bot + 90 else sy + sh * 0.28)
        draw_arrow(c, ax + aw + 2, cy_a, sx - 2, target_y, color=BLUE, lw=0.85, head=3.0)
        lx, ly = (ax + aw + sx) / 2.0, (cy_a + target_y) / 2.0 + 3.0
        lw_pill = c.stringWidth(proto, FONTS["mono"], 5.1) + 6
        c.saveState()
        c.setFillColor(MIST)
        c.rect(lx - lw_pill / 2.0, ly - 1.5, lw_pill, 7.5, stroke=0, fill=1)
        c.setFont(FONTS["mono"], 5.1)
        c.setFillColor(GREY)
        c.drawCentredString(lx, ly + 0.5, proto)
        c.restoreState()

    # Right: 6 External Systems
    exts = [
        ("Sponsor / Escrow Bank", "1:1 Float, VA & BI-FAST", "SNAP BI / SFTP"),
        ("QRIS / ASPI Switch", "QR auth & settlement", "ISO 8583 / REST"),
        ("e-KYC & Dukcapil", "OCR, liveness & NIK", "REST / HTTPS"),
        ("AML / Sanctions", "PEP & watchlist checks", "REST / HTTPS"),
        ("BI & PPATK Gateways", "Periodic & SAR filings", "Secure Portal"),
        ("Notification Providers", "OTP, SMS & push", "REST / HTTPS"),
    ]
    ex = MARGIN_X + CONTENT_W - 128
    ew, eh = 114, 34
    e_gap = 6
    e_top = diag_bot + diag_h - 32
    for i, (title, desc, proto) in enumerate(exts):
        ey = e_top - (i + 1) * eh - i * e_gap
        draw_panel(c, ex, ey, ew, eh, fill=WHITE, border=LINE_STRONG, lw=0.7, radius=2.5)
        c.saveState()
        c.setFillColor(GREY_MUTED)
        c.rect(ex, ey, 2.5, eh, stroke=0, fill=1)
        c.setFont(FONTS["sans_bold"], 6.7)
        c.setFillColor(NAVY)
        c.drawString(ex + 8, ey + eh - 12, title)
        c.setFont(FONTS["sans"], 5.9)
        c.setFillColor(GREY)
        c.drawString(ex + 8, ey + eh - 22, desc)
        c.restoreState()
        src_y = sy + sh - 12 - i * ((sh - 24) / 5.0)
        draw_arrow(c, sx + sw + 2, src_y, ex - 2, ey + eh / 2.0, color=GREY_MUTED, lw=0.75, head=2.8, bidir=(i < 2))
        lx, ly = (sx + sw + ex) / 2.0, (src_y + ey + eh / 2.0) / 2.0 - 2.0
        lw_pill = c.stringWidth(proto, FONTS["mono"], 4.8) + 6
        c.saveState()
        c.setFillColor(MIST)
        c.rect(lx - lw_pill / 2.0, ly - 1.0, lw_pill, 6.8, stroke=0, fill=1)
        c.setFont(FONTS["mono"], 4.8)
        c.setFillColor(GREY)
        c.drawCentredString(lx, ly + 0.8, proto)
        c.restoreState()

    y_cur = diag_bot - 22

    # 2x3 Regulatory & Architectural Constraints Grid
    y_cur = draw_subhead(c, "Regulatory & architectural constraints (arc42 §2)", y_cur) - 12
    cw = (CONTENT_W - 20) / 2.0
    constraints = [
        ("BI PBI 23/6/PBI/2021 (PJP Category 1)", "Governs Category 1 e-money issuance, PSP tiering, IT risk, third-party IT reporting, and BI right-to-audit accountability."),
        ("PP 71/2019 & UU PDP No. 27/2022", "Production data and backups stay inside Indonesia (PP 71/2019), with e-KYC consent, PII encryption, and 3×24h breach controls (UU PDP)."),
        ("1:1 Dana Float & KBMI 4 Backing", "100% of user and unsettled merchant float is segregated (<font name='JetBrains-Regular'>≥</font>30% KBMI 4 bank giro, <font name='JetBrains-Regular'>≤</font>70% BI/SBN liquid assets) and reconciled daily."),
        ("National Payment Rail Standards", "SNAP BI for open APIs, QRIS / ASPI specifications for QR payments, and BI-FAST for real-time interbank transfers."),
        ("PPATK AML / CFT Obligations", "Electronic KYC (Dukcapil NIK check), sanctions/PEP screening, suspicious-transaction monitoring, and timely SAR filings."),
        ("ISO 27001 & Client Ownership", "TLS 1.3, encryption at rest, RBAC/MFA, immutable audit logs, standard tech stack, and full client ownership of code and cloud."),
    ]
    for idx, (ctitle, cdesc) in enumerate(constraints):
        r, col = divmod(idx, 2)
        cx = MARGIN_X + col * (cw + 20)
        cy = y_cur - r * 74
        draw_panel(c, cx, cy - 64, cw, 64, fill=WHITE, border=LINE, lw=0.6)
        c.saveState()
        c.setFillColor(BLUE if idx % 2 == 0 else TEAL)
        c.rect(cx, cy - 2, cw, 2.0, stroke=0, fill=1)
        c.restoreState()
        ht = draw_para(c, f"<b>{ctitle}</b>", ST["body_sm"], cx + 10, cy - 9, cw - 20)
        draw_para(c, cdesc, ST["muted_xs"], cx + 10, cy - 12 - ht, cw - 20)

    c.showPage()


# ---------------------------------------------------------------------------
# Page 5: C4 Container Architecture
# ---------------------------------------------------------------------------

def build_page_5(c):
    draw_page_chrome(c, 5, "04", "Container Architecture")
    y_cur = draw_section_header(
        c,
        "04  ·  C4 Level 2 & arc42 §4–5",
        "Modular container architecture<br/>with isolated financial core.",
        "13 deployable containers inside a single client-owned boundary. External rails stay behind replaceable adapters.",
    )
    y_cur -= 14

    # Outer System Boundary
    bound_h = 384
    bound_bot = y_cur - bound_h
    draw_panel(c, MARGIN_X, bound_bot, CONTENT_W, bound_h, fill=MIST, border=colors.HexColor("#9db2cc"), lw=0.85, corners=True, corner_color=NAVY)
    c.saveState()
    c.setFont(FONTS["mono_bold"], 6.3)
    c.setFillColor(NAVY)
    c.drawString(MARGIN_X + 12, y_cur - 14, "SYSTEM BOUNDARY  ·  PJP E-Money Platform (ea:kyron:pjp:system:emoney-platform)")
    c.restoreState()

    tiers = [
        ("CHANNELS & EDGE", BLUE_SOFT, colors.HexColor("#a9c4f2"), BLUE, [
            ("Mobile App", "Flutter / React Native", "Consumer & merchant wallet UX"),
            ("Backoffice Portal", "React / TypeScript SPA", "Maker-checker KYC, recon & audit"),
            ("API Gateway & SNAP Edge", "Kong / Envoy", "TLS, WAF, OAuth2, SNAP signing"),
        ]),
        ("CORE FINANCIAL SERVICES", WHITE, LINE_STRONG, NAVY, [
            ("Identity & e-KYC", "Backend Service", "Auth, PIN, OTP, Dukcapil adapter"),
            ("Wallet Orchestrator", "Backend Service", "Top-up, P2P, QRIS & idempotency"),
            ("Core Ledger Service", "Backend Service", "Append-only DR/CR journal API"),
            ("Rail Adapter Hub", "Backend Service", "VA, BI-FAST, QRIS & SNAP adapters"),
        ]),
        ("DATA & MESSAGING LAYER", TEAL_SOFT, colors.HexColor("#9bdccb"), TEAL_DARK, [
            ("Core Database", "PostgreSQL Multi-AZ", "Isolated ledger & app schemas"),
            ("Event Bus", "Kafka / NATS JetStream", "Durable async tx & ledger events"),
            ("Cache & Idempotency", "Redis", "Idempotency locks & rate limits"),
        ]),
        ("COMPLIANCE & OBSERVABILITY", WHITE, LINE_STRONG, TEAL_DARK, [
            ("Risk, AML & Recon Engine", "Worker / Service", "Velocity rules, AML & 3-way recon"),
            ("Regulatory Reporting", "Worker / Service", "BI periodic & PPATK SAR exports"),
            ("Observability & Audit", "OTel / Prometheus / Grafana", "Traces, alerts & immutable logs"),
        ]),
    ]

    pad_x = 12
    tier_w = CONTENT_W - 2 * pad_x
    ty_top = y_cur - 26
    tier_heights = [76, 86, 72, 76]
    tier_gap = 12

    for ti, ((tname, tbg, tborder, taccent, boxes), th) in enumerate(zip(tiers, tier_heights)):
        tbot = ty_top - th
        draw_panel(c, MARGIN_X + pad_x, tbot, tier_w, th, fill=tbg, border=tborder, lw=0.65, radius=3)
        c.saveState()
        c.setFont(FONTS["mono_bold"], 5.8)
        c.setFillColor(taccent)
        c.drawString(MARGIN_X + pad_x + 8, ty_top - 10, tname)
        c.restoreState()

        n = len(boxes)
        bgap = 8
        bw = (tier_w - 16 - (n - 1) * bgap) / float(n)
        bh = th - 24
        by = tbot + 7
        for j, (btitle, btech, bdesc) in enumerate(boxes):
            bx = MARGIN_X + pad_x + 8 + j * (bw + bgap)
            is_ledger = (btitle == "Core Ledger Service")
            draw_panel(c, bx, by, bw, bh, fill=NAVY if is_ledger else WHITE, border=NAVY if is_ledger else tborder, lw=0.8 if is_ledger else 0.65, radius=2.5)
            c.saveState()
            c.setFillColor(TEAL if is_ledger else taccent)
            c.rect(bx, by + bh - 2.2, bw, 2.2, stroke=0, fill=1)
            c.setFont(FONTS["sans_bold"], 7.4)
            c.setFillColor(WHITE if is_ledger else NAVY)
            c.drawString(bx + 7, by + bh - 15, btitle)
            c.setFont(FONTS["mono"], 5.5)
            c.setFillColor(TEAL if is_ledger else BLUE)
            c.drawString(bx + 7, by + bh - 25, f"[{btech}]")
            c.restoreState()
            st_d = ParagraphStyle(f"cd_{ti}_{j}", fontName=FONTS["sans"], fontSize=6.1, leading=8.4,
                                  textColor=ON_DARK_BODY if is_ledger else GREY)
            draw_para(c, bdesc, st_d, bx + 7, by + bh - 31, bw - 14)

        if ti < len(tiers) - 1:
            ay_top = tbot - 1
            ay_bot = tbot - tier_gap + 1
            for frac in (0.28, 0.5, 0.72):
                ax_pos = MARGIN_X + CONTENT_W * frac
                draw_arrow(c, ax_pos, ay_top, ax_pos, ay_bot, color=GREY_MUTED, lw=0.75, head=2.6)
        ty_top = tbot - tier_gap

    y_cur = bound_bot - 18

    # Solution Strategy Highlights (2 columns)
    y_cur = draw_subhead(c, "Solution strategy highlights (arc42 §4)", y_cur) - 11
    sw = (CONTENT_W - 22) / 2.0
    left_items = [
        ("<b>Own the core, isolate the rails.</b>", "The ledger, wallet orchestration, and recon rules are client-owned clean code. Banks and switches plug in via replaceable adapters."),
        ("<b>Immutable double-entry accounting.</b>", "Balances are never overwritten. Every rupiah movement creates balanced DR/CR journal lines with idempotency keys."),
    ]
    right_items = [
        ("<b>Transactional outbox + event bus.</b>", "Ledger journal commits and outbox events share one ACID transaction; risk, AML, recon, and reporting consume asynchronously."),
        ("<b>Standard, hireable technology.</b>", "PostgreSQL, Redis, Kafka/NATS, Kong/Envoy, OpenTelemetry, Flutter/RN, and React — mainstream stack for straightforward hiring and handover."),
    ]
    for col_i, items in enumerate((left_items, right_items)):
        cx = MARGIN_X + col_i * (sw + 22)
        cy = y_cur
        for htxt, btxt in items:
            c.saveState()
            c.setFillColor(TEAL)
            c.rect(cx, cy - 8, 3.0, 8.0, stroke=0, fill=1)
            c.restoreState()
            hh = draw_para(c, htxt, ST["body_sm"], cx + 9, cy, sw - 9)
            hb = draw_para(c, btxt, ST["muted_xs"], cx + 9, cy - hh - 2, sw - 9)
            cy -= hh + hb + 12

    y_cur -= 96
    draw_panel(c, MARGIN_X, y_cur - 26, CONTENT_W, 26, fill=BLUE_SOFT, border=colors.HexColor("#c7d9f8"), lw=0.55)
    draw_para(
        c,
        "<b>Single Source of Truth:</b> This C4 Container diagram matches <b>architecture/diagrams/workspace.dsl</b> (Structurizr DSL). Load it in Structurizr Lite to generate interactive views and deployment exports.",
        ST["body_xs"], MARGIN_X + 10, y_cur - 7, CONTENT_W - 20
    )
    c.showPage()


# ---------------------------------------------------------------------------
# Page 6: Runtime Flows & Indonesia Cloud Deployment
# ---------------------------------------------------------------------------

def draw_flow_strip(c, x, y_top, w, label, accent, steps, note):
    panel_h = 112
    y_bot = y_top - panel_h
    draw_panel(c, x, y_bot, w, panel_h, fill=MIST, border=LINE, lw=0.65)
    c.saveState()
    c.setFillColor(accent)
    c.rect(x, y_top - 2.0, w, 2.0, stroke=0, fill=1)
    c.setFont(FONTS["mono_bold"], 6.6)
    c.setFillColor(accent)
    c.drawString(x + 12, y_top - 15, label)
    c.restoreState()

    n = len(steps)
    gap = 12
    bw = (w - 24 - (n - 1) * gap) / float(n)
    bh = 52
    by = y_bot + 30
    for i, (step_num, stitle, ssub) in enumerate(steps):
        bx = x + 12 + i * (bw + gap)
        draw_panel(c, bx, by, bw, bh, fill=WHITE, border=LINE_STRONG, lw=0.6, radius=2.5)
        c.saveState()
        c.setFont(FONTS["mono_bold"], 5.6)
        c.setFillColor(accent)
        c.drawString(bx + 6, by + bh - 11, step_num)
        c.setFont(FONTS["sans_bold"], 6.7)
        c.setFillColor(NAVY)
        c.drawString(bx + 6, by + bh - 22, stitle)
        c.restoreState()
        st_s = ParagraphStyle(f"fs_{step_num}_{i}", fontName=FONTS["sans"], fontSize=5.8, leading=7.8, textColor=GREY)
        draw_para(c, ssub, st_s, bx + 6, by + bh - 27, bw - 12)
        if i < n - 1:
            draw_arrow(c, bx + bw + 1.5, by + bh / 2.0, bx + bw + gap - 1.5, by + bh / 2.0, color=accent, lw=0.9, head=2.8)

    draw_para(c, note, ST["muted_xs"], x + 12, y_bot + 20, w - 24)
    return y_bot


def build_page_6(c):
    draw_page_chrome(c, 6, "05", "Runtime Flows & Deployment")
    y_cur = draw_section_header(
        c,
        "05  ·  arc42 §6–7",
        "Critical payment flows &<br/>Indonesia cloud deployment.",
        "How money moves safely under retries or timeouts, and how production is segmented inside a Jakarta cloud region.",
    )
    y_cur -= 14

    # Flow 1: VA Top-Up
    y_cur = draw_flow_strip(
        c, MARGIN_X, y_cur, CONTENT_W,
        "FLOW 01  ·  IDEMPOTENT VIRTUAL ACCOUNT TOP-UP",
        TEAL_DARK,
        [
            ("01", "Escrow Bank", "User pays VA; bank sends signed webhook + bankRef"),
            ("02", "API GW & Rail Hub", "Verify HMAC/mTLS signature; normalize event"),
            ("03", "Idempotency Guard", "Redis mutex + DB UNIQUE(bankRef); dups 200 OK"),
            ("04", "Ledger + Outbox", "Atomic DR EscrowFloat / CR UserWallet + outbox"),
            ("05", "Event Bus & Recon", "Relay WalletCredited; match vs. float bank feed"),
        ],
        "<b>Invariant:</b> PostgreSQL unique key + transactional outbox guarantee exactly <b>one</b> journal entry and event even if webhooks replay or Redis evicts."
    ) - 14

    # Flow 2: QRIS Payment
    y_cur = draw_flow_strip(
        c, MARGIN_X, y_cur, CONTENT_W,
        "FLOW 02  ·  QRIS MERCHANT PAYMENT & SAFE TIMEOUT HANDLING",
        BLUE,
        [
            ("01", "Mobile App", "User scans QRIS, enters PIN; sends Idempotency-Key"),
            ("02", "Orchestrator", "Check balance, tier limits & AML velocity rules"),
            ("03", "Ledger Hold", "DR UserWallet / CR ClearingPending"),
            ("04", "QRIS / ASPI", "Route auth request to national switch partner"),
            ("05", "Finalize / Recon", "Approved: settle. Timeout: hold until T+1 recon"),
        ],
        "<b>Safety rule:</b> Never auto-refund on switch timeout. Funds stay in <b>ClearingPending</b> until inquiry API or T+1 settlement confirms the outcome."
    ) - 20

    # Deployment View
    y_cur = draw_subhead(c, "Indonesia cloud deployment zones (arc42 §7)", y_cur) - 10
    c.saveState()
    draw_para(
        c,
        "Provisioned via Terraform/IaC directly in a <b>client-owned cloud account</b> — AWS Jakarta (<b>ap-southeast-3</b>) or GCP Jakarta (<b>asia-southeast2</b>) — across three isolated environments: <b>dev</b>, <b>staging/sandbox</b>, and <b>production</b>.",
        ST["body_sm"], MARGIN_X, y_cur, CONTENT_W
    )
    c.restoreState()
    y_cur -= 28

    cols = [("NETWORK ZONE", 118), ("COMPONENTS HOSTED", 184), ("SECURITY CONTROLS", CONTENT_W - 302)]
    c.saveState()
    c.setFillColor(NAVY)
    c.rect(MARGIN_X, y_cur - 18, CONTENT_W, 18, stroke=0, fill=1)
    hx = MARGIN_X + 7
    for label, hw in cols:
        c.setFont(FONTS["mono_bold"], 6.1)
        c.setFillColor(WHITE)
        c.drawString(hx, y_cur - 12, label)
        hx += hw
    c.restoreState()
    y_cur -= 18

    zones = [
        ("Public / DMZ", "WAF, Load Balancer, API Gateway & SNAP Edge", "TLS 1.3, DDoS protection, rate limiting, mTLS/HMAC verification for bank & SNAP webhooks."),
        ("Private App Subnet", "identity-kyc, wallet-orchestrator, rail-adapter-hub, risk-recon-engine, reg-reporting", "No public IPs. Outbound calls routed via NAT Gateway with strict partner IP allow-listing."),
        ("Isolated Core Subnet", "core-ledger, core-db (PostgreSQL Multi-AZ primary + standby), event-bus, cache-store", "Reachable only from authorized internal services. Role/schema isolation & encrypted volumes."),
        ("Security & Audit Plane", "KMS / HSM key management, SSO/Bastion, Observability & append-only WORM audit bucket", "MFA + SSO + JIT privileged access. Zero shared admin accounts. Tamper-evident audit logs."),
    ]
    for i, (zname, comps, sec) in enumerate(zones):
        rh = 42
        draw_panel(c, MARGIN_X, y_cur - rh, CONTENT_W, rh, fill=WHITE if i % 2 == 0 else MIST, border=LINE, lw=0.45)
        draw_para(c, f"<b>{zname}</b>", ST["body_xs"], MARGIN_X + 7, y_cur - 12, 108)
        draw_para(c, comps, ST["mono_xs"], MARGIN_X + 125, y_cur - 9, 174)
        draw_para(c, sec, ST["muted_xs"], MARGIN_X + 308, y_cur - 9, CONTENT_W - 316)
        y_cur -= rh

    # Backup & DR Metrics Row
    y_cur -= 16
    dr_items = [
        ("RTO TARGET", "< 60 min", "Goal < 15 min on AZ failover"),
        ("RPO TARGET", "< 5 min", "0 lost committed ledger entries"),
        ("BACKUPS", "PITR + Cross-AZ", "Encrypted backups inside Indonesia"),
        ("DR DRILLS", "Quarterly", "Scheduled restore verification"),
    ]
    dw = (CONTENT_W - 24) / 4.0
    for i, (lbl, val, sub) in enumerate(dr_items):
        dx = MARGIN_X + i * (dw + 8)
        draw_panel(c, dx, y_cur - 54, dw, 54, fill=NAVY if i < 2 else MIST, border=NAVY if i < 2 else LINE, lw=0.6)
        c.saveState()
        c.setFillColor(TEAL)
        c.rect(dx, y_cur - 2.0, dw, 2.0, stroke=0, fill=1)
        c.setFont(FONTS["mono_bold"], 5.8)
        c.setFillColor(TEAL if i < 2 else BLUE)
        c.drawString(dx + 9, y_cur - 14, lbl)
        c.setFont(FONTS["sans_bold"], 12.0)
        c.setFillColor(WHITE if i < 2 else NAVY)
        c.drawString(dx + 9, y_cur - 31, val)
        c.setFont(FONTS["sans"], 6.1)
        c.setFillColor(ON_DARK_BODY if i < 2 else GREY)
        c.drawString(dx + 9, y_cur - 44, sub)
        c.restoreState()

    c.showPage()


# ---------------------------------------------------------------------------
# Page 7: Architecture Decision Records (MADR ADRs)
# ---------------------------------------------------------------------------

def build_page_7(c):
    draw_page_chrome(c, 7, "06", "Architecture Decisions")
    y_cur = draw_section_header(
        c,
        "06  ·  MADR Decision Records",
        "Key architecture decisions<br/>& explicit trade-offs.",
        "Every significant choice is documented with considered alternatives so future engineers and auditors see the reasoning.",
    )
    y_cur -= 16

    adrs = [
        (
            "ADR-0001", "Use a modular custom core with local regulated rail adapters",
            "PROPOSED  ·  2026-12-22",
            "Decide the build-vs-buy boundary for a greenfield PJP e-money platform where the licensee cannot outsource regulatory accountability.",
            "<b>Option 1 — Modular Custom Core + Local Rail Adapters (Chosen).</b> Zero licensing lock-in, full IP ownership, transparent BI auditability, replaceable adapters for Escrow Bank, QRIS, BI-FAST, and e-KYC.",
            "<b>Option 2 — Open-Core Ledger (Formance/TigerBeetle):</b> Retained as a Phase 0 Discovery checkpoint if timeline or peak TPS demands it.  <b>Option 3 — Commercial White-Label Core (Rejected):</b> Permanent lock-in, per-tx fees, black-box risk during BI audits.",
            "Higher Phase 1 effort on ledger & recon engine, offset by full long-term ownership and clean handover."
        ),
        (
            "ADR-0002", "Build an immutable double-entry ledger on PostgreSQL",
            "PROPOSED  ·  2026-12-22",
            "Select the accounting model and database for <b>ea:kyron:pjp:container:core-ledger</b> to guarantee 1:1 float accuracy and survive duplicate callbacks.",
            "<b>Option 1 — Append-Only Double-Entry Schema on PostgreSQL Multi-AZ (Chosen).</b> Strict ACID transactions (DR = CR), native SQL reconciliation views, mature PITR backups, familiar skill set for client engineers.",
            "<b>Option 2 — Specialized Ledger DB (TigerBeetle/Formance):</b> Great throughput, higher ops learning curve before volume justifies it.  <b>Option 3 — Mutable NoSQL Balance (Rejected):</b> Unacceptable race-condition & silent float drift risk.",
            "Hot global clearing accounts need locking/sharding at extreme scale; clean API allows future swap."
        ),
        (
            "ADR-0003", "Host production on an Indonesia cloud region with Multi-AZ & DR",
            "PROPOSED  ·  2026-12-22",
            "Select hosting that meets PP 71/2019, UU PDP (Law 27/2022), and BI data-residency & audit rules without slow DC procurement.",
            "<b>Option 1 — Public Cloud Indonesia Region (AWS Jakarta ap-southeast-3 or GCP Jakarta asia-southeast2) (Chosen).</b> Client-owned cloud account provisioned via Terraform/IaC with Multi-AZ & cross-AZ backups inside Indonesia.",
            "<b>Option 2 — Singapore Region (Rejected):</b> Fails Indonesia primary data-residency expectations.  <b>Option 3 — On-Prem Colocation DC + DRC (Deferred):</b> High upfront CapEx & slow procurement for a greenfield launch.",
            "Verify exact managed-service SKU availability and unit pricing in Jakarta region during Discovery."
        ),
    ]

    for num, title, status, ctx, chosen, others, trade in adrs:
        card_h = 188
        y_bot = y_cur - card_h
        draw_panel(c, MARGIN_X, y_bot, CONTENT_W, card_h, fill=WHITE, border=LINE_STRONG, lw=0.7, corners=True, corner_color=NAVY)
        c.saveState()
        c.setFillColor(TEAL)
        c.rect(MARGIN_X, y_cur - 2.5, CONTENT_W, 2.5, stroke=0, fill=1)
        c.setFont(FONTS["mono_bold"], 8.0)
        c.setFillColor(BLUE)
        c.drawString(MARGIN_X + 14, y_cur - 19, num)
        c.restoreState()

        # Status pill top-right
        pw = c.stringWidth(status, FONTS["mono_bold"], 6.0) + 12
        draw_pill(c, MARGIN_X + CONTENT_W - pw - 14, y_cur - 22, status, bg=AMBER_SOFT, fg=AMBER_DARK, border=AMBER_LINE, font_size=6.0, pad_x=6, h=13)

        ht = draw_para(c, f"<b>{title}</b>", ST["h2"], MARGIN_X + 14, y_cur - 27, CONTENT_W - 28)
        cy = y_cur - 32 - ht
        draw_rule(c, MARGIN_X + 14, cy, MARGIN_X + CONTENT_W - 14, color=LINE, lw=0.5)
        cy -= 9

        # Context
        c.saveState()
        c.setFont(FONTS["mono_bold"], 5.9)
        c.setFillColor(GREY)
        c.drawString(MARGIN_X + 14, cy - 5, "CONTEXT")
        c.restoreState()
        cy -= draw_para(c, ctx, ST["body_xs"], MARGIN_X + 78, cy + 2, CONTENT_W - 92) + 8

        # Decision
        c.saveState()
        c.setFont(FONTS["mono_bold"], 5.9)
        c.setFillColor(TEAL_DARK)
        c.drawString(MARGIN_X + 14, cy - 5, "DECISION")
        c.restoreState()
        cy -= draw_para(c, chosen, ST["body_xs"], MARGIN_X + 78, cy + 2, CONTENT_W - 92) + 8

        # Alternatives
        c.saveState()
        c.setFont(FONTS["mono_bold"], 5.9)
        c.setFillColor(GREY)
        c.drawString(MARGIN_X + 14, cy - 5, "OPTIONS")
        c.restoreState()
        cy -= draw_para(c, others, ST["muted_xs"], MARGIN_X + 78, cy + 2, CONTENT_W - 92) + 8

        # Trade-off strip
        draw_panel(c, MARGIN_X + 14, y_bot + 10, CONTENT_W - 28, 24, fill=MIST, border=LINE, lw=0.45)
        draw_para(c, f"<b>Key Trade-off / Follow-up:</b> {trade}", ST["muted_xs"], MARGIN_X + 22, y_bot + 26, CONTENT_W - 44)

        y_cur = y_bot - 14

    c.showPage()


# ---------------------------------------------------------------------------
# Page 8: Quality Requirements, Risks & Kyron 8 Proof Metrics
# ---------------------------------------------------------------------------

def build_page_8(c):
    draw_page_chrome(c, 8, "07", "Quality, Risks & Metrics")
    y_cur = draw_section_header(
        c,
        "07  ·  arc42 §10–11 & Delivery Metrics",
        "Measurable quality goals,<br/>key risks & proof of progress.",
        "Testable acceptance scenarios for critical system qualities, key pre-Discovery risks, and ongoing delivery and operational KPIs.",
    )
    y_cur -= 14

    # Quality Scenarios Table
    cols = [("ID", 34), ("ATTRIBUTE", 92), ("MEASURABLE SCENARIO (STIMULUS / RESPONSE / MEASURE)", CONTENT_W - 126)]
    c.saveState()
    c.setFillColor(NAVY)
    c.rect(MARGIN_X, y_cur - 18, CONTENT_W, 18, stroke=0, fill=1)
    hx = MARGIN_X + 6
    for label, hw in cols:
        c.setFont(FONTS["mono_bold"], 6.1)
        c.setFillColor(WHITE)
        c.drawString(hx, y_cur - 12, label)
        hx += hw
    c.restoreState()
    y_cur -= 18

    qas = [
        ("QA-1", "Ledger Integrity", "Concurrent duplicate VA webhook arrives <font name='JetBrains-Regular'>→</font> system locks on bankRef and returns idempotent 200 OK <font name='JetBrains-Regular'>→</font> <b>0 duplicate credits</b>."),
        ("QA-2", "Float Accuracy", "Daily T+1 recon compares SUM(user wallets + merchant payable + pending) vs. KBMI 4 Float Giro <font name='JetBrains-Regular'>→</font> <b>Rp 0 variance</b> or P1 alert in <b>< 5 min</b>."),
        ("QA-3", "Payment Latency", "Internal P2P transfer submitted at target peak TPS (TBD in Discovery) <font name='JetBrains-Regular'>→</font> <b>p95 < 500 ms</b>, p99 < 1,000 ms."),
        ("QA-4", "Disaster Recovery", "Primary AZ hosting core-db fails under load <font name='JetBrains-Regular'>→</font> standby promotes automatically <font name='JetBrains-Regular'>→</font> <b>RTO < 60 min</b>, RPO < 5 min (0 lost entries)."),
        ("QA-5", "Auditability", "BI auditor requests history of a disputed tx <font name='JetBrains-Regular'>→</font> ops searches correlationId in portal <font name='JetBrains-Regular'>→</font> full trace returned in <b>< 2 min</b>."),
        ("QA-6", "Transferability", "New client engineer follows repo runbook in Phase 3 <font name='JetBrains-Regular'>→</font> executes deploy & recovery drill solo in <b>< 1 working day</b>."),
    ]
    for i, (qid, attr, scen) in enumerate(qas):
        rh = 29
        draw_panel(c, MARGIN_X, y_cur - rh, CONTENT_W, rh, fill=WHITE if i % 2 == 0 else MIST, border=LINE, lw=0.45)
        draw_para(c, f"<b>{qid}</b>", ST["body_xs"], MARGIN_X + 6, y_cur - 9, 30)
        draw_para(c, f"<b>{attr}</b>", ST["body_xs"], MARGIN_X + 40, y_cur - 9, 86)
        draw_para(c, scen, ST["muted_xs"], MARGIN_X + 132, y_cur - 7, CONTENT_W - 138)
        y_cur -= rh

    y_cur -= 18

    # Risks & Mitigations
    y_cur = draw_subhead(c, "Pre-Discovery risks & mitigations", y_cur) - 10
    risks = [
        ("HIGH", RED_SOFT, RED_DARK, "PJP Cat-1 sub-scope & BI audit gates unconfirmed", "Hold Phase 1 scope lock until BI Cat-1 license letter & CISS gates are reviewed in Week 1."),
        ("HIGH", RED_SOFT, RED_DARK, "Bank & QRIS switch certification lead times", "Decouple rails in rail-adapter-hub; use mock/sandbox adapters so core build proceeds in parallel."),
        ("HIGH", RED_SOFT, RED_DARK, "Unknown / timeout payment rail states", "Never auto-refund on timeout; move funds to ClearingPending until inquiry API or T+1 recon resolves."),
        ("MED", AMBER_SOFT, AMBER_DARK, "Hot-account contention at hyper-scale TPS", "Abstract ledger behind core-ledger API; benchmark in Phase 1; TigerBeetle/Formance option documented."),
        ("MED", AMBER_SOFT, AMBER_DARK, "Client lacks in-house ops team at launch", "Kyron operates Phase 1–2 under explicit SLA while hiring & training run in parallel for Phase 3."),
    ]
    for i, (sev, sbg, sfg, risk, mit) in enumerate(risks):
        rh = 26
        draw_panel(c, MARGIN_X, y_cur - rh, CONTENT_W, rh, fill=WHITE if i % 2 == 0 else MIST, border=LINE, lw=0.45)
        draw_pill(c, MARGIN_X + 7, y_cur - 19.5, sev, bg=sbg, fg=sfg, font_size=5.6, pad_x=5, h=12)
        draw_para(c, f"<b>{risk}</b>", ST["body_xs"], MARGIN_X + 46, y_cur - 8, 178)
        draw_para(c, mit, ST["muted_xs"], MARGIN_X + 232, y_cur - 7, CONTENT_W - 238)
        y_cur -= rh

    y_cur -= 20

    # Kyron's 8 Proof Metrics (Signature 2-column layout)
    y_cur = draw_subhead(c, "Delivery & operational KPIs tracked across phases", y_cur) - 10
    dora_metrics = [
        ("01 Lead time", "Time from approved compliance/product change to live."),
        ("02 Release frequency", "How steadily and safely improvements ship."),
        ("03 Change failure rate", "How often a release causes an incident or rollback."),
        ("04 Recovery time", "How fast payment service recovers after an outage."),
    ]
    ops_metrics = [
        ("05 Rework rate", "Engineering effort lost to defects or unclear scope."),
        ("06 Uptime", "Availability of core wallet, top-up & payment flows."),
        ("07 Response time", "How quickly P1/P2 ops & compliance requests are met."),
        ("08 Transfer readiness", "% completion of docs, runbooks & handover checklist."),
    ]
    m_gap = 24
    m_col_w = (CONTENT_W - m_gap) / 2.0
    groups = [
        (MARGIN_X, "DELIVERY VELOCITY & STABILITY (DORA)", TEAL, TEAL_DARK, dora_metrics),
        (MARGIN_X + m_col_w + m_gap, "SERVICE & HANDOVER HEALTH (OPERATIONAL)", NAVY, BLUE, ops_metrics),
    ]
    for gx, glabel, bar_col, txt_col, items in groups:
        gy = y_cur
        c.saveState()
        c.setFillColor(bar_col)
        c.rect(gx, gy - 1.5, m_col_w, 1.8, stroke=0, fill=1)
        c.setFont(FONTS["mono_bold"], 6.4)
        c.setFillColor(txt_col)
        c.drawString(gx, gy - 12, glabel)
        c.restoreState()
        gy -= 17
        draw_rule(c, gx, gy, gx + m_col_w, color=LINE_STRONG, lw=0.6)
        for mname, mdesc in items:
            rt = gy - 5
            hm1 = draw_para(c, f"<b>{mname}</b>", ST["body_xs"], gx, rt, 92)
            hm2 = draw_para(c, mdesc, ST["muted_xs"], gx + 96, rt, m_col_w - 96)
            gy = rt - max(hm1, hm2) - 5
            draw_rule(c, gx, gy, gx + m_col_w, color=LINE, lw=0.45)

    c.showPage()


# ---------------------------------------------------------------------------
# Page 9: Discovery Offer & Client Checklist
# ---------------------------------------------------------------------------

def build_page_9(c):
    draw_page_chrome(c, 9, "08", "Phase 0 Discovery & Checklist")
    y_cur = draw_section_header(
        c,
        "08  ·  TOGAF ADM Phase A/B + Phase 0 Plan",
        "Phase 0 plan: 2–4 week<br/>Discovery & architecture lock.",
        "In Weeks 1–4 we confirm license scope, partner readiness, and architecture decisions before locking Phase 1–3 build estimates.",
    )
    y_cur -= 16

    # Signature Corner-Bracketed Discovery Box
    box_h = 200
    box_bot = y_cur - box_h
    draw_panel(c, MARGIN_X, box_bot, CONTENT_W, box_h, fill=MIST, border=LINE_STRONG, lw=0.75, corners=True, corner_color=NAVY)
    c.saveState()
    c.setFont(FONTS["mono_bold"], 6.6)
    c.setFillColor(BLUE)
    c.drawString(MARGIN_X + 16, y_cur - 16, "PHASE 0 SCOPE  ·  FIXED FEE  ·  2–4 WEEKS")
    c.setFont(FONTS["sans_bold"], 13.5)
    c.setFillColor(NAVY)
    c.drawString(MARGIN_X + 16, y_cur - 34, "Phase 0 Discovery Schedule (Weeks 1–4)")
    c.restoreState()

    # Segmented Timeline Bar
    bar_x = MARGIN_X + 16
    bar_w = CONTENT_W - 32
    bar_y = y_cur - 60
    bar_h = 18
    segs = [
        ("WEEK 1  ·  01 UNDERSTAND", 0.34, NAVY),
        ("WEEK 2  ·  02 PRIORITISE", 0.33, BLUE),
        ("WEEKS 3–4  ·  03 DELIVERY PLAN", 0.33, TEAL_DARK),
    ]
    sx = bar_x
    for slabel, frac, scol in segs:
        sw = bar_w * frac - 2
        c.saveState()
        c.setFillColor(scol)
        c.rect(sx, bar_y, sw, bar_h, stroke=0, fill=1)
        c.setFont(FONTS["mono_bold"], 5.8)
        c.setFillColor(WHITE)
        c.drawCentredString(sx + sw / 2.0, bar_y + 6.2, slabel)
        c.restoreState()
        sx += sw + 3

    # Step Descriptions
    step_cols = [
        ("01 · Understand", "Review BI PJP Cat-1 license & PSP tier, map product goals, audit KBMI 4 bank/rail contracts, check UU PDP & compliance gaps."),
        ("02 · Prioritise", "Rank security & delivery risks, separate Day-1 MVP from Phase 2+, run build-vs-buy ADR checkpoints (ledger & e-KYC)."),
        ("03 · Delivery Plan", "Finalize target C4 & deployment architecture, estimate phase timelines, cloud BOM & team size, define transfer checklist."),
    ]
    sc_w = (bar_w - 24) / 3.0
    for i, (stitle, sdesc) in enumerate(step_cols):
        cx = bar_x + i * (sc_w + 12)
        draw_para(c, f"<b>{stitle}</b>", ST["body_sm"], cx, bar_y - 10, sc_w)
        draw_para(c, sdesc, ST["muted_xs"], cx, bar_y - 24, sc_w)

    draw_rule(c, bar_x, box_bot + 54, bar_x + bar_w, color=LINE_STRONG, lw=0.6)
    c.saveState()
    c.setFont(FONTS["mono_bold"], 6.0)
    c.setFillColor(BLUE)
    c.drawString(bar_x, box_bot + 40, "PHASE 0 DELIVERABLES (CLIENT-OWNED)")
    c.restoreState()
    owns = [("01", "Partner Readiness Matrix"), ("02", "Risk Register & Scope"), ("03", "Signed-Off ADRs & C4"), ("04", "Costed Phased Roadmap")]
    ow = bar_w / 4.0
    for i, (onum, otxt) in enumerate(owns):
        ox = bar_x + i * ow
        c.saveState()
        c.setFillColor(TEAL)
        c.rect(ox, box_bot + 29, 10, 1.5, stroke=0, fill=1)
        c.setFont(FONTS["mono_bold"], 6.0)
        c.setFillColor(BLUE)
        c.drawString(ox + 14, box_bot + 27.5, onum)
        c.setFont(FONTS["sans_semi"], 7.4)
        c.setFillColor(NAVY)
        c.drawString(ox, box_bot + 14, otxt)
        c.restoreState()

    y_cur = box_bot - 22

    # 2x2 Client Discovery Checklist Cards
    y_cur = draw_subhead(c, "Discovery inputs checklist (to review at kickoff)", y_cur) - 12
    cw = (CONTENT_W - 18) / 2.0
    ch = 148
    groups = [
        ("A", "License & Regulatory Scope", [
            "Permitted PJP Cat-1 activities (e-money, QRIS acquiring, remittance)",
            "PSP tier (PSPU/PSPK), BI pilot caps, CISS audit & go-live deadlines",
            "Server-based only vs. chip/card-based e-money",
            "Open-loop vs. closed-loop spending scope on Day 1",
            "Unregistered vs. registered wallet tiers & balance limits",
            "ISO 27001, UU PDP privacy/DPO controls & MLRO/Compliance Officer",
        ]),
        ("B", "Product & Market Scope", [
            "Primary Day-1 user segment (retail, SME, corporate)",
            "Mandatory Day-1 flows: VA Top-up, P2P, QRIS, PPOB",
            "Cash-out / BI-FAST & merchant settlement dashboard",
            "Open API / SNAP BI partner integration requirements",
            "12-month target users, active wallets, peak TPS & GTV",
            "Android-first vs. simultaneous iOS + Android launch",
        ]),
        ("C", "Banking & Local Rail Partners", [
            "KBMI 4 Sponsor / Escrow Bank status for 1:1 Dana Float & VA",
            "QRIS / ASPI switching partner(s) selected or pending",
            "e-KYC & Dukcapil verification vendor (OCR / liveness)",
            "AML / CFT, PEP & sanctions screening provider",
            "SNAP BI sandbox credentials & bilateral partner specs",
            "Approved SMS, OTP, email & push notification vendors",
        ]),
        ("D", "Ops, Security & Ownership Transfer", [
            "Existing in-house engineering, SRE, ops or support staff",
            "Target ownership-transfer horizon (6 / 12 / 24 months)",
            "Required uptime SLA & support hours (e.g., 24x7 P1)",
            "Preferred Indonesia cloud region (AWS vs. GCP Jakarta)",
            "Target go-live window & Phase 1 budget envelope",
            "Key decision-makers for weekly Discovery checkpoints",
        ]),
    ]
    for idx, (code, gtitle, items) in enumerate(groups):
        r, col = divmod(idx, 2)
        gx = MARGIN_X + col * (cw + 18)
        gy_top = y_cur - r * (ch + 14)
        draw_panel(c, gx, gy_top - ch, cw, ch, fill=WHITE, border=LINE, lw=0.6)
        c.saveState()
        c.setFillColor(TEAL if idx in (0, 3) else BLUE)
        c.rect(gx, gy_top - 2.0, cw, 2.0, stroke=0, fill=1)
        c.setFont(FONTS["mono_bold"], 6.6)
        c.setFillColor(BLUE)
        c.drawString(gx + 10, gy_top - 15, f"{code}  ·")
        c.setFont(FONTS["sans_bold"], 8.4)
        c.setFillColor(NAVY)
        c.drawString(gx + 28, gy_top - 15, gtitle)
        c.restoreState()
        draw_rule(c, gx + 10, gy_top - 22, gx + cw - 10, color=LINE, lw=0.45)

        iy = gy_top - 30
        for item in items:
            c.saveState()
            c.setStrokeColor(LINE_STRONG)
            c.setLineWidth(0.65)
            c.rect(gx + 11, iy - 7.5, 6.2, 6.2, stroke=1, fill=0)
            c.restoreState()
            ih = draw_para(c, item, ST["body_xs"], gx + 23, iy + 0.5, cw - 33)
            iy -= max(ih, 12.5) + 5.0

    c.showPage()


# ---------------------------------------------------------------------------
# Page 10: Next Steps & Back Cover
# ---------------------------------------------------------------------------

def build_page_10(c):
    c.setFillColor(NAVY_DEEP)
    c.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)

    back_img = ASSETS_DIR / "back_visual.png"
    if back_img.exists():
        draw_cropped_image(c, back_img, 0, 0, PAGE_W, PAGE_H)

    draw_vertical_scrim(c, 0, PAGE_H - 420, PAGE_W, 420, NAVY_DEEP, alpha_bottom=0.15, alpha_top=0.55)
    draw_vertical_scrim(c, 0, 0, PAGE_W, 360, NAVY_DEEP, alpha_bottom=0.88, alpha_top=0.15)
    draw_blueprint_grid(c, 0, 0, PAGE_W, PAGE_H, step=36, color=WHITE, lw=0.3, alpha=0.045)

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

    y_cur = PAGE_H - 118
    back_h1 = ParagraphStyle("back_h1", fontName=FONTS["sans_bold"], fontSize=27.5, leading=32.5, textColor=WHITE)
    y_cur -= draw_para(c, "Next steps to kick off<br/>Phase 0 Discovery.", back_h1, MARGIN_X, y_cur, 440) + 12
    y_cur -= draw_para(
        c,
        "Once we align on your Day-1 scope and available partner inputs, we finalize the Phase 0 schedule and begin Discovery.",
        ST["dark_lead"], MARGIN_X, y_cur, 395
    ) + 34

    steps = [
        ("01", "Align on PJP scope & checklist inputs", "A 30 to 45 minute working session to review your Day-1 e-money flows, PJP Category 1 scope, and current bank/switch status."),
        ("02", "Finalize Phase 0 statement of work", "Confirm the 2–4 week Discovery schedule, stakeholder sessions, deliverables, and fixed-fee SOW."),
        ("03", "Kick off Discovery & lock build plan", "Begin Weeks 1–4 Discovery within 15 business days of sign-off to deliver signed-off ADRs, C4 architecture, and a costed roadmap."),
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
    c.setTitle("Kyron Engineering — Indonesia PJP E-Money EA Blueprint 2026")
    c.setAuthor("Kyron Engineering Technology Solutions")
    c.setSubject(
        "Enterprise Architecture & Discovery Proposal Blueprint for a greenfield Bank Indonesia PJP e-money platform."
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
