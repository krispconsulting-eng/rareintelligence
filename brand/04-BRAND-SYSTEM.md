# Rare Intelligence · Brand system v1

**Status:** APPROVED as v1 by Kris, 11 December 2026. Logo (step 2): Route B APPROVED as v1 by Kris, 11 December 2026; files in `brand/logo/`. Next: step 3, the website.
**Decisions so far (Kris, 11 December 2026):**
- Direction A, Editorial Authority, with Direction B's oversized statistic.
- Type option 2: Instrument Serif with Geist.
- White-led balance, in line with the McKinsey and BCG reference.

**Logo:** Route B, an italic Blue "Rare" and a roman Ink "Intelligence". See section 10. The dot field from Route D was tried as a supporting graphic and retired (section 11).

**Visual reference:** `brand/system/brand-system.html` and its nine `brand-system-*.png` pages
**Voice:** `brand/03-BRAND-VOICE.md`

Nothing from the previous visual system carries forward. Deep Signal, the teal, the logo v2 files and the website's white-section patch are all retired.

---

## 1. Theme

**Composed and authoritative.**

The strategy-firm register, white-led, with a third of the density. Instrument Serif gives it presence and Geist gives it clarity. There is one confident blue, and Ink is used once per page. The bold device is a single very large, sourced statistic.

What it should feel like to a senior reader in government, pharma or a patient organisation: *this is an institution that has done the reading, and it will tell me plainly what matters.*

## 2. Two rules above all others

1. **No lines.** No borders, rules, dividers, outlines or hairlines. Separate elements with space, a change of surface or a label. The keyboard focus ring is the one exception, because accessibility requires it.
2. **Every number is sourced.** No source, no statistic. The source sits directly under the figure.

## 3. Colour

| Name | Hex | Role |
|---|---|---|
| White | `#FFFFFF` | The default surface: heroes, content, documents |
| Paper | `#F6F4EF` | Alternate light surface; separates sections without lines |
| Stone | `#ECE8DF` | Raised surface on Paper, in place of a border |
| Ink | `#0E1726` | All text on light; one anchor band per page |
| Ink 2 | `#1A2538` | Raised surface on Ink |
| Blue | `#2A4FD6` | Buttons, links, labels, statistics, italic emphasis |
| Blue Deep | `#1E3BA8` | Hover and pressed state for Blue |
| Sky | `#9DB4FF` | The accent on Ink only |
| Slate | `#454B57` | Secondary text on light |
| Mist | `#C9CDD6` | Secondary text on Ink |
| Grey | `#8A90A0` | Captions on Ink only |

**Balance.** Across a typical page or deck: White 50%, Paper 25%, Ink 15%, Blue 8%, Sky 2%. Ink appears once per page, or once per deck section. That one appearance is a closing band, a statistic panel or the footer. Heroes are White.

**Readability** (WCAG 2.2 AA: 4.5:1 for body text, 3:1 for large text and interface graphics):

| Text | Surface | Ratio |
|---|---|---|
| Ink | White · Paper · Stone | 18.0 · 16.3 · 14.7 |
| Slate | White · Paper · Stone | 8.8 · 8.0 · 7.2 |
| Blue | White · Paper · Stone | 6.6 · 6.0 · 5.4 |
| Blue Deep | White · Paper | 9.4 · 8.5 |
| White | Blue | 6.6 |
| Paper | Ink · Ink 2 | 16.3 · 14.0 |
| Mist | Ink · Ink 2 | 11.3 · 9.7 |
| Sky | Ink · Ink 2 | 8.9 · 7.6 |
| Grey | Ink · Ink 2 | 5.6 · 4.8 |

**Banned pairings:**
- Sky or Mist on any light surface (1.3 to 2.0).
- Blue on Ink (2.7).
- Ink on Blue (2.7).
- Grey on any light surface (2.6 to 3.2).

## 4. Typography

| Family | Role | Weights | Licence |
|---|---|---|---|
| Instrument Serif | Display, headings, statistics | Regular, Italic | SIL Open Font License, free for commercial use |
| Geist | Body, card headings, interface, tables, buttons | 400, 500, 600 | SIL Open Font License |
| Geist Mono | Labels, numbering, data captions only | 500 | SIL Open Font License |

All three come from Google Fonts. Geist and Geist Mono are one family, so labels and body text match.

**Scale** (desktop · mobile, px)

| Token | Face | Size | Line height | Tracking |
|---|---|---|---|---|
| display | Instrument Serif | 128 · 56 | 0.92 | −2.5% |
| stat | Instrument Serif | 200 · 96 | 0.85 | −3% |
| h1 | Instrument Serif | 96 · 48 | 0.95 | −2.5% |
| h2 | Instrument Serif | 64 · 38 | 1.0 | −1.5% |
| h3 | Geist 600 | 20 · 18 | 1.3 | −1% |
| lead | Geist 400 | 21 · 19 | 1.55 | 0 |
| body | Geist 400 | 17 · 17 | 1.65 | 0 |
| small | Geist 500 | 14 · 14 | 1.5 | 0 |
| label | Geist Mono 500, uppercase | 12 · 12 | 1.4 | +16% |

**Rules**
- Instrument Serif has one weight, so hierarchy comes from size and space. It is never bolded or faux-bolded.
- One italic emphasis per headline at most: Blue on light, Sky on Ink.
- Instrument Serif is never used below 28 px. Card headings and anything smaller use Geist.
- Sentence case everywhere, except the brand statement "Knowledge. Insight. Capability."
- Body text runs at 60 to 72 characters per line.
- Figures are lining.

**Fallbacks** for Word, PowerPoint on other people's machines, and email: Georgia for Instrument Serif, Arial for Geist, Consolas for Geist Mono. **[Recommendation]** Supply branded slide and document templates with the fonts embedded, so fallbacks are rarely needed.

## 5. The statistic

- One statistic per view: page section, slide or post.
- Instrument Serif at `stat` size.
- Blue on White or Paper by default. Paper on Ink when it is the page's one Ink moment.
- Caption in the label style directly beneath it, then the source in `small`.
- No plus signs or decorative symbols. Write "more than" in the caption.
- Counts up once, over 1.2 seconds, the first time it scrolls into view.

**Approved figure so far:** more than 300 million people worldwide live with a rare disease. Source: Nguengang Wakap S et al., *Estimating cumulative point prevalence of rare diseases: analysis of the Orphanet database*, European Journal of Human Genetics, 2020. The paper's range is 263 to 446 million; "more than 300 million" is the widely used conservative reading. Any other figure needs a source before use.

## 6. Layout

- **Grid:** 12 columns, 24 px gutters, 96 px outer margins at 1440 px, content maximum 1248 px.
- **Spacing:** 8 px base: 4, 8, 12, 16, 24, 32, 48, 64, 96, 120, 160.
- **Section padding:** 120 px desktop, 72 px mobile.
- **Rhythm:** a White hero, then White and Paper sections alternating, then Ink once near the end.
- **Corners:** square. No rounding on buttons, images or surfaces.
- **Breakpoints:** 480, 768, 1024, 1280, 1440. Mobile first. Display and statistic sizes halve on mobile.
- **Density:** one idea per section.

## 7. Motion

| Token | Value | Use |
|---|---|---|
| fast | 200 ms, standard ease | Hover and focus colour changes |
| base | 400 ms, out ease | Sections and images fade up 16 px |
| reveal | 700 ms, out ease, 80 ms stagger | Headlines, line by line |
| count | 1200 ms, out ease | The statistic, once |

Easings: standard `cubic-bezier(0.2, 0, 0, 1)`; out `cubic-bezier(0.16, 1, 0.3, 1)`. Things arrive once and stay still. Nothing loops, auto-plays, parallaxes or follows the cursor.

**Reduced motion:** with `prefers-reduced-motion: reduce`, everything appears in its final state at once.

## 8. Imagery

**Photography** shows the sector at work: people in conversation, presenting, at a table, in a lab or a clinic. Use calm natural light, a slightly cool grade, and room around the subject for type. Consent is recorded for every identifiable person. People are shown as experts, not as cases.

**Avoid:** DNA helixes, glowing brains, circuit-board heads; the stock "patient in a hospital bed"; hands holding pills; anything that reads as a medicine advertisement; AI-generated people presented as real.

**Charts:** use Ink, Blue and Sky, with Slate for context series. Label series directly. No gridlines beyond a faint baseline. Every chart carries its source.

**Illustration** leads on the website and in social (Kris, 12 December 2026). The approach is "one landscape, six views": every image is a scene in the same flat, layered country. Four rules:

1. **One landscape.** Flat shapes in layers: far hills, near hills, foreground. No outlines, gradients, textures or stripe patterns.
2. **One subject.** A single built or grown thing carries the topic: Science an observatory, Policy a signpost, Access a bridge, Community a town, Genomics a tree, Responsible AI a lighthouse. New topics get a new subject in the same landscape.
3. **One point.** One round Amber light in every image (a sun, a moon or a lamp). It is the full stop from the icon, lit.
4. **Blue leads.** At least half of every image is Blue, Sky or Pale. Amber, Sage and Lilac support. Nothing darker than deep blue; no black.

Illustration colours, used in illustration only (type, buttons and layout stay in the section 3 palette): Amber `#F2B544` and Glow `#FBE3AE` for the point and anything it lights; Sage `#A6CBA8` and Fern `#5E9A78` for land and trees; Lilac `#B7A5EE` for roofs and distant hills. Orange and coral belong to Rare and Raw and are not used.

Each illustration is drawn once at 4:5 (1080 x 1350) as a vector file with the sky kept clear for a headline. Square, card and banner crops come from that master. Files and the generator are in `brand/illustration/`; the sheet is `brand/illustration/illustration-sheet.html`.

The zebra does not appear in these scenes (Kris, 12 December 2026). People are drawn small and plain, as figures in the landscape.

**Photography** is for social posts about real people and real events, always with a Blue panel, and never combined with illustration in one image.

**Abstract imagery:** none. 3D glass-ribbon renders were tried and retired (Kris, 11 December 2026).

No photographs have been commissioned or licensed yet.

### Photography brief

For a photographer or a stock search, not an AI image generator (no AI-generated people presented as real).

Documentary photograph, natural window light, slightly cool colour grade, muted palette with no saturated colour except incidental blue. Subjects: two people in conversation across a table with papers; a panel discussion seen from the side; a person presenting to a small group; hands annotating a printed report. Australian setting. People shown as experts at work, mid-action, not posed and not looking at the camera. Shallow depth of field. Leave the lower third or one side clear for a text panel. Portrait 4:5 for cards, landscape 3:2 for features. On the website, photos are tinted towards Blue.

Exclude: DNA helixes, glowing brains, circuit imagery, hospital beds, hands holding pills, lab coats posed with arms folded, anything resembling a medicine advertisement.

### Chart and statistic tile spec

**Chart:** series in Ink #0E1726, Blue #2A4FD6 and Sky #9DB4FF, with Slate #454B57 for context series. White background. Label each series directly at the end of its line or bar; no legend. No gridlines except a faint baseline. Axis labels Geist 14 px Slate; title Instrument Serif 38 px Ink, sentence case. Source line beneath, Geist 13 px Slate. No shadows or gradients.

**Statistic tile (social), 1080 × 1080:** White background, generous padding. Top: Geist Mono 12 px uppercase label in Blue. Centre: one number in Instrument Serif at about 150 px, Blue. Beneath: a one-line serif headline at 30 px with one italic Blue word. Bottom: logo left, source right in 11 px Slate. Nothing else. Every number is real and sourced.

## 9. Applications

| Asset | Format | Notes |
|---|---|---|
| Website | 1440 desktop, mobile first | White hero with headline and statistic; Ink footer |
| LinkedIn posts | 1080 × 1080 or 1080 × 1350 | Use the social tile library (section 9a); one statistic or one headline; logo bottom left |
| Rare Signal newsletter | Email, 720 px design width | See section 9b |
| Slides | 16:9 | White content slides; Ink only for section dividers; mono label top left; logo bottom right |
| Reports and briefings | A4 | White cover with statistic; Ink back cover; serif headings, Geist body |
| Email signature | HTML | Name in Geist 600, role in Slate, logo image, no lines |

LinkedIn and social avatar: `ri-icon-blue.svg`, chosen by Kris for presence in a feed (11 December 2026). LinkedIn cover: Paper, primary logo left, headline right. Favicon: `ri-favicon.svg`, circular since 12 December 2026 (Kris found the square harsh); `ri-icon-blue-circle.svg` is the matching circular avatar. Home-screen icons stay square because iOS and Android apply their own mask.

## 9a. Social tiles (Kris, 14 December 2026)

Every social post starts from the tile library, never from a blank canvas. The library is the "Rare Intelligence social tiles" design canvas in Claude (https://claude.ai/artifact/Scb7GNL3umq16kM2yQureF); its source files are in `brand/social/tiles/`.

| Row | Tiles | Size |
|---|---|---|
| Core | Statistic, Headline, Quote, Brand statement | 1080 × 1080 |
| Rare Signal | New issue, Fault Lines, Changemaker, Upcoming event | 1080 × 1350 |
| The six topics | Science, Policy, Access, Community, Genomics, Responsible AI, each on its illustration with a frosted headline panel | 1080 × 1350 |
| Photography | Full-bleed photo with a Blue panel | 1080 × 1350 |
| Announcement | New course, workshop, programme or product: topic illustration in a rounded frame, Blue Deep surface, up to four fact chips, white button | 1080 × 1350 |

**Guardrails.** A tile that breaks one of these is not posted:

1. Every number carries its source on the tile. No source, no number. The only approved figure so far is in section 5.
2. One statistic or one headline per tile.
3. One italic word per headline: Blue on light, Sky on Blue.
4. No lines, borders or dividers. No black.
5. Sky, Mist and Grey never on White, Paper or Pale.
6. The logo from the supplied files only, at least 200 px wide, bottom left. Mono White on Blue.
7. Photos show real people with consent recorded, always on a Blue panel, never mixed with an illustration.
8. UK English, sentence case, no em dashes, no hype words, "intelligence" only in the name.
9. Every [bracket] placeholder is replaced before posting.
10. Alt text is written for every image.

**Announcement tile.** Used only when a course, workshop, programme or product opens, and at most once a fortnight, so it keeps its weight. It is the only tile on Blue Deep. Illustration from the offer's topic, never a photo. Up to four fact chips (length, format, date, price; "Pilot" or "Register interest" when there is no price). A sponsor is named under the label and in the first line of the post.

New tile types are added to the library first, following the same rules, then used.

## 9b. Rare Signal, the newsletter (Kris, 14 December 2026)

**Name:** Rare Signal, from Rare Intelligence. **Strapline:** What's emerging in rare disease, what holds up, and what to watch next.

**Running order, never changed:** masthead; opening note from Kris with "In this issue"; Signals (the pillar updates, in the order Science, Policy, Access, Community, Genomics, Responsible AI); Fault Lines (Kris's column on a contested issue: the case for, the case against, then her read, signed); Changemaker (who is shaking things up); Upcoming events; one line from Rare Intelligence; footer.

**Guardrails:**

1. No schedule. It is sent when there is something worth the reader's time. Neither the email nor the website ever promises a frequency.
2. Only the sections with news: two or three Signals, not six. A section with nothing worth sending is left out, never filled.
3. Every Signal says what is emerging, how well it holds up (Early signal, Building or Holds up, in words) and what to watch next, with its source.
4. Fault Lines gives each side its strongest case before "My read".
5. Changemaker photos and quotes only with the person's permission; any interest Kris has in them is named.
6. No sponsored items unless clearly labelled, and none that would breach the Medicines Australia Code of Conduct.
7. The visual rules of this document apply: no lines, serif never below 28 px, one italic word per headline.

The issue design is the "Rare Signal newsletter design" canvas in Claude (https://claude.ai/artifact/U13DAFxZXaceBRPs5t1Hxa), source in `brand/newsletter/design/`. The writing template is `brand/newsletter/rare-signal-issue-template.md`.

## 10. Logo

The logo is the name, set in Instrument Serif: "Rare" in italic Blue, "Intelligence" in roman Ink. It applies the headline rule (the italic carries the emphasis) to the name itself, so logo and page speak the same way. It is drawn as outlines, never typed as live text.

| File | Use |
|---|---|
| `ri-logo-primary.svg` | Default, on White or Paper |
| `ri-logo-reversed.svg` | On Ink: Sky and Paper |
| `ri-logo-small.svg`, `-small-reversed.svg` | Below 200 px wide (website header, email signature, slide footers). Wider letter spacing so it doesn't clog |
| `ri-logo-stacked.svg`, `-stacked-reversed.svg` | Square or tall spaces |
| `ri-logo-endorsed.svg`, `-endorsed-reversed.svg` | With "An initiative of Kris Pierce Consulting": proposals, contracts, About page |
| `ri-logo-mono-ink.svg`, `-mono-white.svg` | One-colour print and partner logo strips |
| `ri-icon-blue.svg` | The icon: white italic R and a Sky point on Blue. Social avatars (circle or square), app icon |
| `ri-icon-ink.svg`, `ri-icon-white.svg` | Icon on dark (Paper R, Sky point on Ink) and one-colour Blue on White |
| `ri-favicon.svg`, `ri-app-icon-maskable.svg` | Browser tab and home-screen icon |

Transparent PNGs of every file are in `brand/logo/png/`. The full sheet is `brand/logo/logo-sheet.html`.

**Clear space:** the height of the italic R on every side. **Minimum size:** primary 200 px or 50 mm wide; small version 120 px or 30 mm; below that, use the icon (16 px minimum).

**Colour pairs:** Blue and Ink on White, Paper or Stone. Sky and Paper on Ink or Ink 2. Single colour Ink, or single colour White on Ink or Blue. Nothing else.

**Never:** swap the colours between the words; set both words in italic; recolour outside the pairs above; stretch, rotate, outline or add effects; place it on photographs without a solid panel.

**The icon's point:** the icon is the italic R followed by one Sky point, a full stop. This is the only place a point joins a logo element. The wordmark never carries it.

## 11. Supporting graphics

The dot field (the signal) is retired (Kris, 11 December 2026). The supporting graphic is now the illustration set in section 8 (Kris, 12 December 2026). The Sky point on the icon stays. No stripe patterns.

## 11a. Website style, v2 (11 December 2026)

Kris asked for a more vibrant site in the register of bcg.com. The site now uses: a full-screen Ink hero with a slow Blue and Sky colour field; a Blue band of rolling italic words under the hero; a row of three figure tiles with proportion bars (every figure sourced); a centre-focus carousel of the six areas RI follows, five cards in view on a loop with the centre card largest (auto-advances every 6 seconds, each move taking 0.9 seconds, with pause, previous and next buttons, and stopped for reduced-motion visitors); one corner radius, 16 px on panels, tiles and images, 8 px on small chips, with pill-shaped buttons and inputs; frosted-glass panels (about 70% Paper with background blur) over imagery; oversized italic serif words on solid colour panels standing in for photography until photos exist; headlines revealed line by line, 80 ms apart; and full-width Blue, pale-blue and Ink sections. Still no borders or rules. When photography arrives, it replaces the colour fields, tinted towards Blue.

## 12. CSS tokens

```css
:root {
  --ri-white: #FFFFFF;  --ri-paper: #F6F4EF;  --ri-stone: #ECE8DF;
  --ri-ink: #0E1726;    --ri-ink-2: #1A2538;
  --ri-blue: #2A4FD6;   --ri-blue-deep: #1E3BA8; --ri-sky: #9DB4FF;
  --ri-slate: #454B57;  --ri-mist: #C9CDD6;    --ri-grey: #8A90A0;

  --ri-font-serif: 'Instrument Serif', Georgia, serif;
  --ri-font-sans: 'Geist', Arial, system-ui, sans-serif;
  --ri-font-mono: 'Geist Mono', Consolas, ui-monospace, monospace;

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

## 13. Open decisions

1. **Trademark search:** not done yet, by your decision. It's a risk: complete a search on "Rare Intelligence" (IP Australia, class 41 education and class 35/42 as relevant) before the logo is used publicly or printed.
2. **Photography:** commissioned, or licensed documentary stock.
3. **Trade marks for the newsletter:** search "Rare Signal" with IP Australia before it is used permanently.
4. **Zebra:** Kris is open to it as the rare disease mascot, but not as a stripe pattern and not inside the section 8 scene illustrations (12 December 2026). Where it does appear is still to be decided.

Settled: logo v1 approved; dot field retired (Kris, 11 December 2026); illustration approach adopted (Kris, 12 December 2026); Rare Signal and the social tile library adopted (Kris, 14 December 2026).
