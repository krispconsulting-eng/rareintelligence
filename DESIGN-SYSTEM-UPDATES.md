# Deep Signal: design system updates

**Rare Intelligence · amendment to Deep Signal v2**
**Date:** 11 December 2026
**Status:** Live on the website (merged in pull request 20). Brand guidelines page updated. Philosophy document still to update.

---

## 1. Summary

Two changes have gone into the Rare Intelligence website:

1. **No lines.** Borders, outlines, divider rules and decorative dashes are gone. Surfaces now separate through navy tone and shadow alone.
2. **No zebra stripe on the website.** The diagonal pinstripe texture has been removed from every page and from the React hero component.

A naming correction also landed: **Warm Grey is now Cool Grey**, as the philosophy document already recommended.

The first change sits comfortably inside Deep Signal v2, which already names surface depth as "the primary rhythm of the system". The second contradicts it. Section V of the philosophy document calls the zebra "the single recurring texture of the system", and the Do list says "subtle zebra texture on every panel". Section 5 below sets out the decision that needs making.

---

## 2. New principle: separation without lines

> Surfaces separate by navy tone and shadow, never by outlines or rules.

This makes explicit what the three-tone navy system was already doing. A card sits on the page because it is lighter than the page, not because something draws around it. Lines were doing the same job twice, and on a dark field a 1px hairline in `#1D2F4D` adds noise without adding information.

### How hierarchy is built now

| Level | Surface | Used for |
|---|---|---|
| Base | Midnight Navy `#080F1E` | Page background |
| Content | Navy Card `#0E1C35` | Cards, stats bar, steps, resource rows, chips, social icons |
| Raised | Navy Lift `#152844` | Tiers, cards inside Navy Card bands, form inputs, hover state |
| Raised hover | `#1B3254` | Hover state for anything already on Navy Lift (see 6.1) |
| Emphasis | Gradient or Vivid Teal | Hero band, CTA banner, primary buttons |

Shadow adds depth on top of tone: `--shadow-sm` at rest, `--shadow-md` on hover, `--shadow-teal` for the one primary action.

### Interaction states without borders

| Element | Before | Now |
|---|---|---|
| Card hover | Border turned teal at 40% | Lifts 6px, surface steps up one tone, deeper shadow |
| Step hover | Border turned vivid teal | Slides 4px right, surface steps up one tone |
| Resource row hover | Border turned teal at 40% | Lifts 3px, surface steps up one tone |
| Featured tier ("Most popular") | 2px vivid teal border | Teal badge, brighter surface gradient, teal glow |
| Ghost button | 1.5px translucent outline | Soft translucent fill (`rgba(238,248,247,0.09)`), teal tint on hover |
| Nav link, active | Teal underline | Teal text only |
| Social icons | Hairline circle | Filled Navy Card circle, vivid teal on hover |
| Testimonial play button | Hairline circle | Filled Navy Lift circle, brighter on hover |

### What was removed

- **Borders on surfaces:** cards, stats bar, steps, tiers, resource rows, chips, icon tiles, numbered pillar badges, the glass caption panel, form inputs, social icons, testimonial controls.
- **Rules:** under the sticky header, above the footer, between footer columns and the copyright line, the gradient rule on top of the testimonial band, the edge of the mobile menu.
- **Decorative lines:** the teal dash before every eyebrow label, the teal underline on nav links.
- **Brand page:** borders on swatches, logo cards, colourway tiles and logo sheet cells; the dividers between type specimens (now separate tiles); the vertical divider in the voice table (now two tones).
- **Logo options page:** card borders, the rule between stage and caption, the outline on the navy swatch.

### What stays, on purpose

- **The vivid teal ring on the RI badge.** It is part of the logo, not a layout line.
- **Keyboard focus ring on form inputs.** A 2px vivid teal outline appears on `:focus-visible`. This is the one sanctioned outline: an accessibility state, not decoration. Previously inputs had `outline: none` and no visible focus at all, which failed WCAG 2.4.7.
- **Underlined links in small legal and form notes.** Text links inside body copy keep their underline so they read as links without relying on colour alone.
- **The testimonial progress bar.** It is a control showing elapsed time, not a divider.

---

## 3. Zebra stripe: removed from the website

Removed from:

- the page background (fixed pinstripe across every page)
- the testimonial band
- the image panel in "Less noise. More signal."
- the CTA banner
- the React hero component (`RareIntelligenceHero.jsx`)

Still present:

- the `--zebra-light` and `--zebra-hero` tokens in `assets/css/brand.css`, now unused
- the faint zebra texture inside the RI badge artwork (part of the logo files)
- the mascot illustration in the home hero
- the brand guidelines page, which still describes the stripe (see section 7)

---

## 4. Colour: Warm Grey renamed Cool Grey

`#8BA8A5` is a grey-teal, not a warm grey. The token is now `--cool-grey`. The old `--warm-grey` name still works as an alias, so nothing breaks.

Usage rule, unchanged from the critique notes: **Cool Grey is secondary text only.** It passes AA on Midnight Navy and the navy surfaces, but on Cobalt or Ocean use it only at 18pt and above, or 14pt bold and above.

---

## 5. Decision: the zebra stays, for print and social

**Decided 11 December 2026: Option B.** The zebra stays in the brand for slides, social tiles, print and banners. The website stays flat. The brand page (section 06) and the `--zebra` tokens now say so, and the tokens are set to the philosophy document's spec: white 8 to 15% on dark, navy 6 to 10% on light.

The options as originally considered:

The website no longer carries the stripe. The philosophy document still treats it as core. These need to agree before the document goes to a designer, or the designer will build the texture back in.

**Option A: drop the zebra from the system entirely.**
The brand rests on the palette, the gradient and typography. The zebra survives only in the logo badge and the mascot. Simplest, and consistent with the website now.

**Option B: keep the zebra, but not on the website.**
Reserve the stripe for print, slides, social templates and large banner artwork, where it reads at scale and does not compete with body text. The website stays flat.

**Option C: restore it on the website.**
Revert the removal, ideally at the 8 to 15% opacity the philosophy document specifies (the site was running at 5 to 8%, below spec).

**Recommendation: Option B.** The zebra carries real meaning for the rare disease community, and section II of the philosophy document names it as the "hidden thread". Losing it everywhere throws away the one element that tells an insider this brand is theirs. On screen, behind small body text, it competes with legibility for very little gain. In a slide title, a social tile or a conference banner it does its job well.

---

## 6. Loose ends in the build

### 6.1 Two hover colours sit outside the palette

`#1B3254` (hover for anything on Navy Lift) and `#1E3A5F` (top of the featured tier gradient) are not in the 12-colour palette. Either formalise one as a fourth navy step, for example **Navy Lift Hover**, and replace the other with it, or pull both back to existing tokens. A designer working from the palette alone will not find them.

### 6.2 Pre-existing off-palette colour

The footer uses `#060B16`, darker than Midnight Navy. This predates these changes. Same choice: formalise or replace.

### 6.3 Mobile not checked by screenshot

The changes were checked at desktop width on eight pages, and the Vercel preview built cleanly. Mobile widths have not been screenshotted.

---

## 7. Documents that now need updating

### Philosophy document (Deep Signal v2)

| Section | Current text | Change |
|---|---|---|
| I, paragraph 3 | "The texture beneath everything is a fine diagonal zebra stripe … present at low opacity across panels." | Rewrite to match the option chosen in section 5. |
| I, paragraph 4 | "Surface depth is the primary rhythm of the system." | Keep. Add: "Surfaces separate by tone and shadow, never by outlines or rules." |
| III, colour table | "Cool Grey" | Already correct. Add the hover tone if formalised (6.1). |
| V, The Zebra | Whole section | Rewrite or scope to print and social, per section 5. |
| VII, Do list | "Subtle zebra texture on every panel" | Remove, or scope to non-web formats. |
| VII, Do list | (none) | Add: "Separate surfaces with navy tone and shadow." |
| VII, Don't list | (none) | Add: "Borders, hairlines or divider rules between surfaces." |

### Brand guidelines page (`brand.html`)

- **Principle card "Texture is felt, not seen":** remove or rewrite.
- **Section 06, "The zebra whispers":** remove or rewrite. It also quotes 10 to 20% opacity, which disagrees with the philosophy document's 8 to 15%.
- **Do / Don't cards:** add the no-lines rule.
- **Swatch grid:** add any formalised hover tone.

### Tokens (`assets/css/brand.css`)

- Delete `--zebra-light` and `--zebra-hero` under Option A, or keep them and document that they are not for web use under Option B.

### Designer brief

Any deliverable that shows cards, panels or tables should say: **no outlines, no hairlines, no divider rules.** Without that line, most designers will add them by default.

---

## 8. Other open items from the review

- **White testimonial cards.** Resolved by section 8: white is now a sanctioned surface, so the white cards stay.
- **Zebra opacity disagreement.** Three different figures across the brand page (10 to 20%), the philosophy document (8 to 15%) and the old CSS (5 to 8%). Settles itself once section 5 is decided.

## 8. More white: navy and white share the page

**Decided 11 December 2026.** An all-dark site read as heavy and less approachable for a sector audience. The site now alternates:

| Surface | Background | Used for |
| --- | --- | --- |
| Hero, page heroes | Midnight Navy `#080F1E` | Opening statement on every page |
| Content sections (`.section`, `.section-sm`) | White `#FFFFFF` | Reading, cards, steps, resources |
| Tinted step (`.section-cream2`) | Ghost `#EEF8F7` | A second light tone; cards inside turn white |
| Feature bands (`.section-plum`), footer | Navy Card `#0E1C35`, `#060B16` | Quotes, newsletter, close of page |
| Gradient panels, featured tier, CTA banners | Brand gradient / navy | Dark islands inside light sections |

Still no lines. On white, cards separate by the Ghost tint and a soft navy shadow (6 to 14% opacity, not the black shadows used on navy).

Contrast rules on light grounds: body text Midnight Navy, secondary text Slate `#3B4A5E`, links, eyebrows and accent text in Ocean `#0E7FA8` (vivid teal as text fails contrast on white). Teal button fills stay vivid teal with navy text.

How it is built: `styles.css` re-scopes the Deep Signal tokens inside light sections (`--ghost` becomes the text colour, `--navy-card` becomes the tint), so every component follows without its own light variant. Dark islands restore the dark tokens.
