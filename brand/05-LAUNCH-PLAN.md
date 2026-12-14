# Rare Intelligence · Launch plan

**Status:** draft for Kris, 11 December 2026.
**Covers:** the steps to set up the business, and the plan for a shell website.
**Done already:** brand foundation, positioning, voice, brand system v1 and logo v1 (all approved).

Items marked **[Decision]** need your call. Items marked **[Check]** are facts I can't verify from here.

---

## Part 1: Building the business

Five stages, in order. Each stage unlocks the next, so the website can go live early (stage 3) without waiting for everything else.

### Stage 1. Foundations (weeks 1 to 2)

1. **Legal home.** Rare Intelligence is an initiative of Kris Pierce Consulting. Register "Rare Intelligence" as a business name under the KPC entity, so contracts and invoices can carry it. **[Check]** whether it's already registered, and that it's free on the ASIC register.
2. **Trademark search.** Search "Rare Intelligence" on IP Australia (class 41 for education and training; 35 and 42 if you'll offer advisory or digital products). Do this before money goes into print or signage.
3. **Domain and email.** Confirm the domain the site will live on, and set up a hello@ or info@ address on it. **[Check]** which domain the Vercel project currently points to.
4. **Independence and conflict-of-interest policy.** This is the biggest risk and the biggest differentiator. It needs to say how your HTA, MSAC and Genomics Australia roles are kept separate from paid work, what RI will and won't accept from industry, and how sponsorship is disclosed. Publish it on the site.

### Stage 2. The offer (weeks 2 to 6)

5. **Define the first three programmes.** The brief lists formats (briefings, masterclasses, training, workshops, commissioned programmes) but not products. For each programme: who it's for, what they get, the format, the duration, the price and the first date. **[Decision]**
6. **Pricing approach.** The positioning recommends premium pricing for industry and government, and tiered or subsidised pricing for patient organisations. **[Decision]**
7. **Delivery set-up.** Where sessions run (Zoom, Teams, in person), how people book and pay, and what they receive afterwards.

### Stage 3. The shell website (weeks 3 to 6)

See Part 2. It can go live before stage 2 is finished: programmes appear as "register your interest" until dates and prices exist.

### Stage 4. Launch (weeks 6 to 8)

8. **LinkedIn company page** set up with the new avatar and cover (`brand/logo/`).
9. **First newsletter issue:** one piece of genuinely useful intelligence. Authority is earned in public first.
10. **Direct outreach:** a short list of patient organisations (the credibility base) and industry contacts (the revenue base), each told what RI is and offered one specific thing.

### Stage 5. Grow (months 3 to 6)

11. **Pilot one programme,** for example a masterclass, with a small group. Collect feedback and permission to quote.
12. **Publish regularly:** a newsletter or briefing, plus LinkedIn posts.
13. **Expand the website** with programme pages, an archive of briefings, evidence and testimonials, once there is real material to show.

---

## Part 2: The shell website

### What it is

One homepage with five sections, plus a privacy page and the independence policy. Every other page on the current site is retired. It's built on brand system v1: white-led, Instrument Serif and Geist, one Blue, one statistic, no lines.

A single page is the right call for now. It loads fast, has nothing half-finished, and puts every visitor one scroll from "Work with us". Pages can be split out later without redesigning anything.

### The page, top to bottom

| Section | What it says | Content source | Status |
| --- | --- | --- | --- |
| **Header** | Logo, links to each section, a "Work with us" button | Approved logo | Ready |
| **1. Who we are** | Headline, one paragraph on what RI is, the 300 million statistic with its source, and Kris's standing in two lines | Positioning statement, brand voice | I draft, you approve |
| **2. Objectives** | Three objectives built on Knowledge, Insight and Capability, one short paragraph each | Brand pillars | I draft, you approve |
| **3. Programmes** | Three programme areas: Intelligence (briefings and publications), Education (masterclasses, training, workshops), Capability (commissioned programmes, including responsible AI). Each has "Register your interest" until dates and prices exist | Positioning, LinkedIn brief | I draft; you confirm the three areas **[Decision]** |
| **4. Newsletter** | One line on what subscribers get and how often, an email field and a button | Needs a newsletter tool | **[Decision]** tool and frequency |
| **5. Work with us** | Who RI works with (patient organisations, industry, government, research), what a first conversation covers, and a contact form or email | Positioning, key messages | I draft; you confirm how enquiries arrive **[Decision]** |
| **Footer (Ink)** | "An initiative of Kris Pierce Consulting", ABN, links to privacy and independence, LinkedIn | Endorsed logo | Needs ABN |

### Building it: steps

1. **Copy.** I write every section in the approved voice and you approve it. I won't invent claims, numbers or testimonials; any gap stays a visible placeholder.
2. **Build.** A fresh homepage from the brand system tokens, mobile first, with the motion rules (one reveal, a counting statistic, reduced-motion respected).
3. **Newsletter and contact.** Connect the newsletter tool's sign-up form and an enquiry route. Under the Spam Act 2003, sign-ups need clear consent, the sender identified and a working unsubscribe link. Every reputable tool handles this.
4. **Retire the old site.** Remove the old pages (membership, courses, masterclass, impact, testimonials, resources, brand, logo options) and the old logo files, and redirect their addresses to the homepage so no link breaks.
5. **Basics.** Page title and description, social share image, favicon, privacy page, independence page, analytics if you want it **[Decision]**.
6. **Checks.** Accessibility (contrast, keyboard, screen reader labels), speed, and how it looks on phone, tablet and desktop. Screenshots for you.
7. **Your sign-off on the preview link, then live.**

### Decisions I need from you

1. **Three programme areas:** are Intelligence, Education and Capability the right three, or do you have three named programmes already?
2. **Newsletter tool:** any preference? If not, I'll recommend one that suits a static site and Australian consent rules. And how often: **decided, no fixed cadence** (Kris, 14 December 2026). The briefing goes out when there is something worth sending; the site never promises a frequency.
3. **Enquiries:** a contact form (needs a form service) or a plain email link? The email link is simplest and costs nothing.
4. **Photo of you:** include one in "Who we are", or keep it text only for now?
5. **Independence policy:** shall I draft it for you to edit? It should be live when the site is.
6. **Domain and ABN:** which domain, and the KPC ABN for the footer.

## Part 3: Website backlog

Things to add when the content exists. Each one waits for a trigger; none should go live with empty or invented content. Check this list whenever new content is published.

| Add | Trigger | Notes |
| --- | --- | --- |
| **Photography** in the hero, founder panel and programme tiles (currently colour and type) | First commissioned or licensed photos | Use the photography brief in the brand system (section 8). Tint towards Blue. Photo of Kris first. |
| **Photos on the "What we follow" carousel** | Licensed or commissioned photos, one per area | Set each card's `data-photo` in index.html; the big word then hides behind the photo's glass panel. |
| ~~**Latest briefings row**~~ | Dropped (Kris, 14 December 2026) | No blog or dated briefings list on the site: with no fixed cadence it would look stale between issues. If past issues need a home, use the email platform's own archive page and link to it. |
| **Work and impact row**: the active card widens to show a summary and button | First client work that can be named | Only with the client's permission. |
| **Figure badges** on case-study cards (for example "3 programmes delivered") | Real, sourced results | Never estimated or rounded up. |
| **Independence page** linked from the footer and Work with us | Kris supplies the policy | Replaces the "Policy to come" placeholder. |
| **ABN** in the footer | Kris supplies it | Replaces the placeholder. |
| **Newsletter provider** connected to the form | Kris chooses the tool | Set `data-endpoint` and name the provider on the privacy page. |
| **Zebra** in social and awareness-day content | Kris's decision | Recommendation: never in the logo or on the website. |

Deliberately not adopted from bcg.com: bouncy button easing, a split two-capsule header.
