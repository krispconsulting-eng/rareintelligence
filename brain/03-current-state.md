# Current state

As at 1 January 2027.

## Website

- Live at https://rareintelligence.vercel.app/ (Vercel, static HTML, deploys from `main`). No custom domain yet.
- Only the files listed in `.vercelignore` are published; brand and planning files stay private.
- Pages: home (`index.html`), `privacy`, `policies`, `independence`, `editorial`, `ai`, `terms`, `accessibility`. Old page addresses redirect to the home page (`vercel.json`).
- Home page, top to bottom: hero with rolling Australian figures; six areas (Science, Policy, Access, Community, Genomics, Responsible AI); three ways to learn (peer education, workshops, team training), all "Register your interest"; Rare Signal sign-up; Work with us.
- Figures on the site are Australian only: about two million Australians live with a rare disease (Department of Health); diagnosis figures from Molster et al., Orphanet Journal of Rare Diseases, 2016.
- Styles and scripts: `assets/css/ri.css`, `assets/js/ri.js`. Sign-up form: `api/subscribe.js`.
- The site shows six areas, not the five pillars. Kris has not decided whether to change it.

- Independence and conflict-of-interest policy is published (`independence.html`), with privacy, AI use, editorial standards, terms and accessibility.
- All contact goes to info@krispierce.com.au.

## Newsletter

- Rare Signal: design and writing template exist (`brand/newsletter/`). No issue has been recorded as sent.
- Sign-up on the site is an email link to info@krispierce.com.au. The form endpoint writes to the Notion CRM once `NOTION_TOKEN` and `NOTION_CONTACTS_DB` are set in Vercel; until then it falls back to email.

## Social

- LinkedIn company page is live; launch posted by Kris on 12 December 2026.
- Tile library: `brand/social/tiles/`. Avatar, cover and launch images: `brand/social/`.

## Automations

Four scheduled tasks run in the cloud and draft only: pillar signals and CRM/events (Mondays), changemakers and SEO review (monthly). Details, Notion databases and the event announcement steps: `brand/automations/README.md`.

## Brand

- Brand system v1 and logo (italic Blue "Rare", roman Ink "Intelligence") approved. (Kris, 11 December 2026)
- Illustration approach adopted. (Kris, 12 December 2026)
- The `rare-intelligence` skill lives in `.claude/skills/rare-intelligence/`; the uploadable copy is `brand/skill/rare-intelligence.skill.zip`. When brand files 03 or 04 change, copy them into the skill's `references/` and rebuild the zip.

## Launch plan

Reviewed 1 January 2027: `brand/05-LAUNCH-PLAN.md`. Next in order: trade mark searches, business name, domain; then a date and price for the From Evidence to Action pilot; then the email platform and the first Rare Signal.
