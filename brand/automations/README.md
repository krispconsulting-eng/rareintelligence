# Rare Intelligence automations

Internal. Not published (see .vercelignore).

## CRM: Notion
Page: Rare Intelligence > Rare Intelligence CRM and signals
https://app.notion.com/p/436a5163e45d810dadd8c066e7eaea80

| Database | Data source | Filled by |
|---|---|---|
| Contacts | collection://436a5163-e45d-815a-b5ee-000bbb0b490a | Website form (api/subscribe.js), weekly CRM run from Gmail |
| Signals | collection://436a5163-e45d-81a6-b1a4-000b518eb813 | Weekly pillar scan |
| Changemakers | collection://436a5163-e45d-8170-8a87-000bb8790743 | Monthly changemaker shortlist |
| Events | collection://436a5163-e45d-81b8-a6ad-000b54ff682e | Kris adds; weekly run drafts announcements |
| SEO reviews | collection://436a5163-e45d-81a6-86b1-000b88779ec0 | Monthly SEO review |

## Switching on the website form
1. Notion > Settings > Connections > Develop or manage integrations > New internal integration "Rare Intelligence website". Capabilities: read and insert content only.
2. On the CRM page: ... > Connections > add "Rare Intelligence website".
3. Vercel > rareintelligence > Settings > Environment Variables (Production):
   - NOTION_TOKEN = the integration secret
   - NOTION_CONTACTS_DB = 436a5163e45d810581c3e677de57e672
4. Redeploy. Until then the form answers 503 and falls back to email, and the weekly CRM run picks the email up.

## Scheduled tasks (cloud, Brisbane time)
- Rare Intelligence pillar signals: Mondays 6:17
- Rare Intelligence CRM and events: Mondays 7:43
- Rare Intelligence changemakers: 2nd of each month 6:23
- Rare Intelligence SEO review: 3rd of each month 6:41

All draft only. Nothing is published, sent or merged without Kris.

## Announcing an event
1. Add a row to Events: name, date, format, location, kind, host, summary, registration link, price, sponsor (if any).
2. Set Status to Ready to announce.
3. The Monday run fills Website copy, Rare Signal copy and Social copy, picks the matching social tile from brand/social/tiles, opens a draft PR adding the event to the site, and sets Status to Announcements drafted.
4. Review, merge the PR, post the social copy, set Status to Announced.
Rules: name any sponsor; no prescription medicine promotion; brand voice and tile guardrails in brand/04-BRAND-SYSTEM.md.
