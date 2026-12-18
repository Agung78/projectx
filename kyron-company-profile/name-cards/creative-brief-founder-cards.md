# Art Direction Brief — Kyron Engineering Founder Business Cards

**Project:** Kyron Engineering Founder Business Cards (Vanezza Angelica A & Agung Denisa)  
**Project type:** Print & Digital Identity Collateral (Mixed: Vector Typography + Architectural Brand Artwork)  
**Channel(s):** In-person executive handoff (90 × 54 mm physical print) & digital PDF sharing  
**Date briefed:** 2026-12-18  
**Brand system source:** `Kyron_Engineering_Company_Profile_2026.pdf` / `kyronengineering.com`  

---

## 0. Audit of Prior Deliverable

Evaluating the previous iteration (`build_cards.py` v1) against the Art Direction framework:

1. **Weak story / premise on the front face:** The front showed only the stacked logo, a cropped isometric illustration, and a redundant `kyronengineering.com` footer (already present on the back). It failed to communicate Kyron's core proposition: *"Technology built for independence."* / *"WE BUILD · WE TEACH · YOU OWN."*
2. **Zero front-to-back tonal contrast:** Both faces sat on light `#f5f8fd` paper, losing the tactile authority and dark-to-light contrast established in the 2026 Company Profile cover/back-cover system.
3. **Cropped micro-raster artifacting:** The front cropped `Gemini_Generated_Image_09cb56cc56459ceb.jpeg`, slicing through the green isometric cubes on the right edge and introducing fine wiring details that muddy at 90 × 54 mm print scale.
4. **Visible raster seams & stray crosshair on the back:** The back face's raster grid strip left horizontal band seams and a stray crosshair mark directly beside the top-right K-mark.
5. **Trim-tolerance hazard:** A `1.8 pt` (0.63 mm) split bar along the top trim edge of the back face sits inside standard ±0.5 mm guillotine tolerance, risking an uneven sliver cut.
6. **Over-dense QR code:** `barLevel="M"` combined with verbose URLs produced high module density inside a ~17.6 mm physical box, reducing scan reliability in dim conference lighting.

---

## 1. Project Context (The Story)

**Why this project exists:**  
Kyron Engineering builds software, system integrations, and automation for growing businesses and transfers full ownership to the client's team. Founder business cards are a primary first-touch artifact in executive meetings across Southeast Asia and globally.

**The big idea (one sentence):**  
*Architecture you hand over, not a black box you rent.*

**Emotional through-line:**  
Calm structural authority. The card should feel like a precision engineering blueprint—deliberate, transparent, and built to outlast the meeting.

**Role of the brand & takeaway:**  
The recipient walks away remembering two things: who the accountable founder is, and Kyron's three-part promise (*We Build · We Teach · You Own*).

**What this concept rejects:**  
- Generic "modern/minimal" SaaS cards with a centered logo on flat white.  
- Over-rendered isometric server/chip illustrations that look like stock tech templates.  
- Dark-on-dark gradients with low contrast or decorative foil/glow gimmicks.

---

## 2. Audience

**Primary audience:**  
Founders, COOs, CFOs, and operations leaders at mid-market businesses evaluating an engineering partner without wanting long-term vendor lock-in.

**What they currently feel about the category:**  
Skeptical of agencies and contractors that overcomplicate stacks, disappear after launch, or hold source code hostage.

**What we want them to feel after seeing this:**  
Confidence that Kyron Engineering is structured, transparent, and accountable from day one.

---

## 3. Look & Visual Treatment

### Front Face — Deep Architectural Navy (`#0a1e36`)
- **Surface & artwork:** Full-bleed deep architectural navy (`#0a1e36`) carrying the isometric system architecture illustration (`assets/Gemini_Generated_Image_09cb56cc56459ceb.jpeg`), cropped cleanly to the core stack + glowing teal cubes (`22%–78%` height) and converted into a dark-navy architectural blueprint schematic (blueprint steel linework + glowing teal accents on `#0a1e36`).
- **Tonal blend:** Left 35% and top/bottom 8% of the artwork are cosine-feathered into `#0a1e36` so the left typography column sits on a uniform, seamless deep-navy ground (>12:1 contrast), with zero hard edges or banding.
- **Typography & lockup:**
  - Mid-left: White/teal K-mark (`17 pt`) + `Kyron Engineering` wordmark (`Plus Jakarta Sans` Bold / Regular).
  - Precision rule: `18 × 1.3 pt` teal (`#00C49F`) accent bar beneath the wordmark.
  - Bottom-left signature: `"WE BUILD  ·  WE TEACH  ·  YOU OWN."` (`JetBrains Mono` Medium, `4.7 pt`, `#00C49F`, tracked `+0.45 pt`).

### Back Face — Crisp Blueprint Paper (`#f5f8fd`)
- **Surface & grid:** Full-bleed `#f5f8fd` paper with a razor-sharp **30° isometric vector** drafting grid (`7.5 mm` pitch, `±30°` + vertical lines, `0.25 pt` `#e8eef6` hairlines) centered on the card—echoing the front's isometric geometry while eliminating raster seams and stray crosshairs.
- **Header:** Founder name (`Plus Jakarta Sans` Bold, `13.5 pt`, `#0f2a4a`) and role (`Plus Jakarta Sans` SemiBold, `7.4 pt`, `#00856b`) top-left; K-mark (`14.5 pt`) top-right.
- **Precision divider:** `20 pt` teal (`#00C49F`, `1.2 pt`) accent cap leading into a `0.5 pt` `#dce3ec` hairline spanning the left column.
- **Contact block:** 4 structured rows (`MAIL`, `TEL`, `WEB`, `IN`) with `JetBrains Mono` SemiBold `5.2 pt` muted labels (`#7b8a9c`) and `Plus Jakarta Sans` `7.0 pt` `#1f2933` values.
- **vCard QR block:** Bottom-right `56 × 56 pt` white quiet-zone box (`0.45 pt` `#dce3ec` border + `#0f2a4a` corner registration marks) housing a `48 × 48 pt` vector QR (`barLevel="L"`, compact vCard 3.0 payload) and `"SAVE CONTACT"` mono caption (`4.5 pt`, `#526071`).

---

## 4. Execution & Specifications

### Formats & Variants
| Variant | Trim / Sheet Size | Bleed & Marks | Output File |
|---|---|---|---|
| Digital Card (Vanezza) | 90 × 54 mm (2 pp) | Exact trim | `Kyron_Card_Vanezza_Angelica.pdf` |
| Digital Card (Agung) | 90 × 54 mm (2 pp) | Exact trim | `Kyron_Card_Agung_Denisa.pdf` |
| Print Individual (each) | 106 × 70 mm (2 pp) | 3 mm bleed + 0.35 pt crop marks | `Kyron_Card_<Founder>_Print.pdf` |
| Print Combined | 106 × 70 mm (4 pp) | 3 mm bleed + 0.35 pt crop marks | `Kyron_Founder_Cards_All_Print.pdf` |
| Previews & Showcase | 360 DPI PNG (~1276 × 765 px) | Front/back + 2×2 showcase | `preview/*.png` |

### Color Palette
- `NAVY_DEEP`: `#0a1e36` (front ground)
- `NAVY`: `#0f2a4a` (back headings, K-mark, QR modules, corner marks)
- `TEAL`: `#00C49F` (accent bar, K-mark slash, pillar signature)
- `TEAL_DARK`: `#00856b` (founder role on light paper)
- `PAPER_BG`: `#f5f8fd` (back ground)
- `ON_DARK_PRIMARY`: `#f1f5f9` (front headline)
- `SLATE`: `#1f2933` (back contact values)
- `GREY` / `GREY_MUTED`: `#526071` / `#7b8a9c` (captions & mono labels)

### What to Avoid (Hard Constraints)
- **No trim-edge hairlines** (< 2 mm) that fail under ±0.5 mm guillotine cut tolerance.
- **No raster background strips** on the back face; use pure vector drafting lines.
- **No cropped isometric illustrations** that collide with card edges or muddy at 90 × 54 mm.
- **No redundant URLs** on the front face; keep the front focused on brand premise and pillars.
- **No text over the glass prism** on the lower-right of the front face.

---

## 5. Standards & Verification

**Technical bar:**
- All typography, K-mark, drafting grid, registration marks, and QR codes rendered as pure vectors.
- Embedded front artwork ≥ 300 DPI at 96 × 60 mm bleed dimensions.
- Exact trim (90.0 × 54.0 mm) and print sheet (106.0 × 70.0 mm) verified programmatically via PyMuPDF.
- Contact strings programmatically asserted not to overflow `max_val_w` before the QR quiet zone.

**Creative approval bar:**
- High front-to-back contrast echoing the 2026 Company Profile.
- Generous `7.0 mm` safe margin on all four edges.
- Clean QR module density with unobstructed `4 pt` inner quiet zone.
