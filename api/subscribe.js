// Rare Signal sign-up: adds the subscriber to the Rare Intelligence CRM (Notion Contacts).
// Needs two Vercel environment variables: NOTION_TOKEN (an internal integration token
// with access to the CRM page) and NOTION_CONTACTS_DB (the Contacts database id).
// Without them it answers 503 and the page falls back to email, so no sign-up is lost.

const NOTION = 'https://api.notion.com/v1';
const EMAIL_RE = /^[^\s@]{1,64}@[^\s@]{1,190}\.[^\s@]{2,24}$/;

async function notion(path, token, body) {
  const r = await fetch(NOTION + path, {
    method: 'POST',
    headers: { Authorization: 'Bearer ' + token, 'Notion-Version': '2022-06-28', 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  });
  if (!r.ok) throw new Error('Notion ' + r.status);
  return r.json();
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') { res.setHeader('Allow', 'POST'); return res.status(405).json({ ok: false }); }

  let body = req.body;
  if (typeof body === 'string') { try { body = JSON.parse(body); } catch (e) { body = {}; } }
  body = body || {};
  if (body.company) return res.status(200).json({ ok: true }); // honeypot: quietly ignore bots

  const email = String(body.email || '').trim().toLowerCase();
  if (!EMAIL_RE.test(email)) return res.status(400).json({ ok: false, error: 'invalid_email' });

  const token = process.env.NOTION_TOKEN, db = process.env.NOTION_CONTACTS_DB;
  if (!token || !db) return res.status(503).json({ ok: false, error: 'not_configured' });

  try {
    const found = await notion('/databases/' + db + '/query', token, { filter: { property: 'Email', email: { equals: email } }, page_size: 1 });
    if (found.results && found.results.length) return res.status(200).json({ ok: true, existing: true });
    const today = new Date().toISOString().slice(0, 10);
    await notion('/pages', token, {
      parent: { database_id: db },
      properties: {
        Name: { title: [{ text: { content: email } }] },
        Email: { email: email },
        Type: { select: { name: 'Subscriber' } },
        Interest: { multi_select: [{ name: 'Rare Signal' }] },
        Source: { select: { name: 'Website form' } },
        'Consent to email': { checkbox: true },
        'First contact': { date: { start: today } },
      },
    });
    return res.status(200).json({ ok: true });
  } catch (e) {
    console.error('subscribe failed', e.message);
    return res.status(502).json({ ok: false, error: 'crm_unavailable' });
  }
};
