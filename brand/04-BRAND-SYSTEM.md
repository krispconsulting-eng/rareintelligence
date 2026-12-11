# Rare Intelligence · Brand system v1

**Status:** ON HOLD · 11 December 2026. Kris found the type too plain and the balance too dark. Type is being re-chosen (see `brand/type/`) and the light-to-dark balance moved to mostly white. Do not use until revised.
**Direction chosen:** A, Editorial Authority, with Direction B's oversized statistic (Kris, 11 December 2026)
**Visual reference:** `brand/system/brand-system.html` and the ten `brand-system-*.png` pages
**Logo files:** `brand/logo/` (outlined SVG, PNG exports in `brand/logo/png/`)
**Voice:** `brand/03-BRAND-VOICE.md`. This document covers how the brand looks; the voice guide covers how it sounds.

Nothing from the previous visual system carries forward. That covers the Deep Signal palette, the teal, the old logo v2 files and the white-section patch on the current website. All of it is retired.

---

## 1. Theme

**Composed, authoritative intelligence.**

The strategy-firm register, with a third of the density. It uses a serif that publishes, ink and paper, one confident blue, and a lot of space. One bold device carries the energy: a single very large, sourced statistic.

What it should feel like to a senior reader in government, pharma or a patient organisation: *this is an institution that has done the reading, and it will tell me plainly what matters.*

## 2. Two rules above all others

1. **No lines.** No borders, rules, dividers, outlines or hairlines. Elements are separated by space, a change of surface or a label. The one exception is the keyboard focus ring, which accessibility requires.
2. **Every number is sourced.** No source, no statistic. The source sits directly under the figure.

## 3. Logo

| Version | File | Use |
|---|---|---|
| Primary | `ri-wordmark-ink.svg` | On White, Paper or Stone. Full stop in Blue. |
| Reversed | `ri-wordmark-paper.svg` | On Ink. Full stop in Sky. |
| Mono | `ri-wordmark-mono-ink.svg`, `ri-wordmark-mono-white.svg` | Single-colour print, embossing, partner logo strips. |
| Endorsed | `ri-endorsed-ink.svg`, `ri-endorsed-paper.svg` | Proposals, contracts, About page, anywhere the Kris Pierce Consulting relationship needs stating. |
| Monogram | `ri-monogram-ink.svg`, `ri-monogram-paper.svg` | Favicon, avatars, small spaces. |
| App icon | `ri-app-icon-maskable.svg` | Web app manifest (safe zone built in). |
| LinkedIn | `ri-linkedin-avatar.svg` | Company page avatar, 400 × 400. |

The wordmark is Fraunces SemiBold (72 pt optical size), outlined so it never depends on an installed font. The full stop is the only coloured element. It says what the brand is about: a clear statement, finished.

- **Clear space:** the height of the capital R on every side.
- **Minimum size:** wordmark 120 px wide on screen, 30 mm in print. Below that, use the monogram (minimum 24 px).
- **Never:** recolour the letters, use any full-stop colour other than the two set pairs, stretch, outline, add a shadow, set the wordmark in live text, or place it on a busy photograph.

## 4. Colour

| Name | Hex | Role |
|---|---|---|
| Ink | `#0E1726` | Heroes, anchor sections; all body text on light |
| Ink 2 | `#1A2538` | Raised surface on Ink (instead of a border) |
| Paper | `#F6F4EF` | Main reading surface; text on Ink |
| White | `#FFFFFF` | Alternate light surface: forms, data, documents |
| Stone | `#ECE8DF` | Raised surface on Paper (instead of a border) |
| Blue | `#2A4FD6` | Links, primary buttons, labels, full stop, statistics on light |
| Blue Deep | `#1E3BA8` | Hover and pressed state for Blue |
| Sky | `#9DB4FF` | The accent on Ink. Never on light surfaces |
| Slate | `#454B57` | Secondary text on light |
| Mist | `#C9CDD6` | Secondary text on Ink |
| Grey | `#8A90A0` | Captions and metadata on Ink only |

**Balance.** Across a typical page or deck: about 45% light surfaces (White and Paper), 40% Ink, 15% accent. Never stack two Ink sections. Blue is never a background bigger than a button or one statistic band.

**Readability.** Measured against WCAG 2.2 AA (4.5:1 for body text, 3:1 for large text and interface graphics).

| Text | Surface | Ratio |
|---|---|---|
| Ink | White · Paper · Stone | 18.0 · 16.3 · 14.7 |
| Slate | White · Paper · Stone | 8.8 · 8.0 · 7.2 |
| Blue | White · Paper · Stone | 6.6 · 6.0 · 5.4 |
| Blue Deep | White · Paper | 9.4 · 8.5 |
| Paper | Ink · Ink 2 | 16.3 · 14.0 |
| Mist | Ink · Ink 2 | 11.3 · 9.7 |
| Sky | Ink · Ink 2 | 8.9 · 7.6 |
| Grey | Ink · Ink 2 | 5.6 · 4.8 |
| White | Blue | 6.6 |

**Banned pairings:** Sky or Mist on any light surface (1.3 to 2.0); Blue on Ink (2.7); Ink on Blue (2.7); Grey on any light surface (2.6 to 3.2).

## 5. Typography

| Family | Role | Weights | Source |
|---|---|---|---|
| Fraunces | Display, headings, statistics, logo | 500, 600; italic 500 | Google Fonts, SIL Open Font License |
| Inter | Body, interface, tables, captions | 400, 500, 600 | Google Fonts, SIL Open Font License |
| JetBrains Mono | Labels, numbering, data captions only | 500 | Google Fonts, SIL Open Font License |

All three are free for commercial use, on the web, in print and in documents.

**Scale** (desktop · mobile, px)

| Token | Face | Size | Line height | Tracking |
|---|---|---|---|---|
| display | Fraunces 500 | 104 · 48 | 0.98 | −3% |
| stat | Fraunces 500 | 176 · 88 | 0.90 | −3.5% |
| h1 | Fraunces 500 | 76 · 40 | 1.02 | −2.5% |
| h2 | Fraunces 500 | 48 · 32 | 1.08 | −2% |
| h3 | Fraunces 600 | 26 · 22 | 1.25 | −1% |
| lead | Inter 400 | 21 · 19 | 1.55 | 0 |
| body | Inter 400 | 17 · 17 | 1.65 | 0 |
| small | Inter 500 | 14 · 14 | 1.5 | 0 |
| label | JetBrains Mono 500, uppercase | 12 · 12 | 1.4 | +16% |

**Rules**
- Sentence case everywhere, except the brand statement "Knowledge. Insight. Capability."
- One italic emphasis per headline at most, in Sky on Ink or Blue on light.
- Body text at 60 to 72 characters per line.
- Figures are always lining (`font-variant-numeric: lining-nums`), so numbers sit on the line.
- Mono is never used for sentences.

**Fallbacks.** Where the brand fonts aren't available (Word and PowerPoint on another person's computer, email): Georgia for Fraunces, Arial for Inter, Consolas for JetBrains Mono.

## 6. The statistic

The brand's bold moment, taken from Direction B and set in Fraunces so it belongs to A.

- One statistic per view: page section, slide or post.
- Fraunces 500, lining figures, `stat` size.
- Paper or Sky on Ink; Ink or Blue on light.
- Caption in mono label style directly beneath, then the source in `small`.
- No plus signs or decorative symbols. Write "More than" in the caption instead.
- Counts up once, over 1.2 seconds, the first time it scrolls into view.

**Approved figure so far:** more than 300 million people worldwide live with a rare disease. Source: Nguengang Wakap S et al., *Estimating cumulative point prevalence of rare diseases: analysis of the Orphanet database*, European Journal of Human Genetics, 2020. The paper's range is 263 to 446 million; "more than 300 million" is the widely used conservative reading.

Every other figure on the boards is a layout placeholder, including the "7,000" and the "1 in 12". Each needs a source before it is used.

## 7. Layout

- **Grid:** 12 columns, 24 px gutters, 96 px outer margins at 1440 px, content maximum 1248 px.
- **Spacing:** 8 px base: 4, 8, 12, 16, 24, 32, 48, 64, 96, 120, 160.
- **Section padding:** 120 px desktop, 72 px mobile.
- **Rhythm:** Ink hero, then light content sections, with one Ink anchor further down (a statistic or the call to action). Never two Ink sections in a row.
- **Corners:** square. No rounding on buttons, images or surfaces.
- **Breakpoints:** 480, 768, 1024, 1280, 1440. Mobile first.
- **Density:** one idea per section. If a section needs a second idea, it becomes a second section.

## 8. Motion

| Token | Value | Use |
|---|---|---|
| fast | 200 ms, standard ease | Hover and focus colour changes |
| base | 400 ms, out ease | Sections and images fade up 16 px |
| reveal | 700 ms, out ease, 80 ms stagger | Headlines, line by line |
| count | 1200 ms, out ease | The statistic, once |

Easings: standard `cubic-bezier(0.2, 0, 0, 1)`; out `cubic-bezier(0.16, 1, 0.3, 1)`.

Things arrive once and then stay still. Nothing loops, auto-plays, parallaxes or follows the cursor.

**Reduced motion:** when `prefers-reduced-motion: reduce` is set, everything appears in its final state at once. No counting, no fades and no movement.

## 9. Imagery

**Photography** shows the sector at work: people in conversation, presenting, at a table, in a lab or a clinic. It uses calm natural light with a slightly cool grade, and leaves room around the subject for type. Consent is recorded for every identifiable person. People are shown as experts, not as cases.

**Avoid:**
- DNA helixes, glowing brains and circuit-board heads;
- the stock "patient in a hospital bed";
- hands holding pills;
- anything that reads as a medicine advertisement;
- AI-generated people presented as real.

**Charts:**
- Ink, Blue and Sky, with Slate for context series.
- Label series directly instead of using legends.
- No gridlines beyond a faint baseline.
- Every chart carries its source.

**Illustration:** none for now. Typography and the statistic carry the identity.

No photographs have been commissioned or licensed. Image briefs come with the website build.

## 10. Applications

| Asset | Format | Notes |
|---|---|---|
| Website | 1440 desktop, mobile first | Ink hero with headline and statistic; light content sections |
| LinkedIn company page | Avatar 400 × 400 (monogram); cover 1128 × 191 | Cover: Ink, wordmark left, brand statement right |
| LinkedIn posts | 1080 × 1080 or 1080 × 1350 | Paper or Ink; one statistic or one headline; wordmark bottom left |
| Slides | 16:9 | White content slides, Ink section dividers, mono label top left, wordmark bottom right |
| Reports and briefings | A4 | Ink cover with statistic; White interior; Fraunces headings, Inter body |
| Email signature | HTML | Name in Inter 600, role in Slate, wordmark PNG 160 px wide, no lines |
| Favicon and app icon | 32, 180, 512 | Monogram |

## 11. CSS tokens

```css
:root {
  --ri-ink: #0E1726;      --ri-ink-2: #1A2538;
  --ri-paper: #F6F4EF;    --ri-white: #FFFFFF;    --ri-stone: #ECE8DF;
  --ri-blue: #2A4FD6;     --ri-blue-deep: #1E3BA8; --ri-sky: #9DB4FF;
  --ri-slate: #454B57;    --ri-mist: #C9CDD6;     --ri-grey: #8A90A0;

  --ri-font-serif: 'Fraunces', Georgia, serif;
  --ri-font-sans: 'Inter', Arial, system-ui, sans-serif;
  --ri-font-mono: 'JetBrains Mono', Consolas, ui-monospace, monospace;

  --ri-space-1: 4px;  --ri-space-2: 8px;  --ri-space-3: 12px; --ri-space-4: 16px;
  --ri-space-5: 24px; --ri-space-6: 32px; --ri-space-7: 48px; --ri-space-8: 64px;
  --ri-space-9: 96px; --ri-space-10: 120px; --ri-space-11: 160px;

  --ri-ease-standard: cubic-bezier(0.2, 0, 0, 1);
  --ri-ease-out: cubic-bezier(0.16, 1, 0.3, 1);
  --ri-dur-fast: 200ms; --ri-dur-base: 400ms; --ri-dur-reveal: 700ms; --ri-dur-count: 1200ms;
}
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation: none !important; transition: none !important; }
}
```

## 12. Open decisions

1. **Approve this system** as v1, or name what to change.
2. **Zebra.** Your earlier instruction kept the zebra for print and social. Your later answer was "nothing, fully fresh", so it's excluded here. Confirm it stays out, or say where it belongs.
3. **Trademark search** on "Rare Intelligence" before the logo is used publicly (voice guide, open question 5).
4. **Photography** budget and source: commissioned, or licensed documentary stock.
