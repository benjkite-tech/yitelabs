// Latest X posts for the Thinking section on benkite.co.
// Needs X_BEARER_TOKEN set in Vercel. X_USER_ID is optional and saves a lookup.
// Without a token it answers with no posts and the page keeps the ones typed into index.html.
const USERNAME = 'bjkite1';
const API = 'https://api.x.com/2';
let userId = process.env.X_USER_ID || '';

const httpUrl = u => (typeof u === 'string' && /^https?:\/\//.test(u) ? u : null);

async function x(path, token) {
  const r = await fetch(API + path, { headers: { Authorization: 'Bearer ' + token }, signal: AbortSignal.timeout(5000) });
  if (!r.ok) throw new Error('X API ' + r.status);
  return r.json();
}

function tidy(t) {
  const full = t.note_tweet && t.note_tweet.text ? t.note_tweet : t;
  const urls = (full.entities && full.entities.urls) || (t.entities && t.entities.urls) || [];
  const quoted = (t.referenced_tweets || []).find(r => r.type === 'quoted');
  let text = full.text || '';
  const links = [];
  for (const u of urls) {
    text = text.split(u.url).join('');
    const href = httpUrl(u.unwound_url || u.expanded_url);
    if (!href || /\/status\/\d+/.test(href) && /(x|twitter)\.com\//.test(href)) continue;
    if (!links.some(l => l.href === href)) links.push({ href, label: u.title || u.display_url || href });
  }
  return { id: t.id, date: t.created_at, text: text.replace(/[ \t]+\n/g, '\n').trim(), links, quotedId: quoted && quoted.id };
}

module.exports = async (req, res) => {
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  const token = process.env.X_BEARER_TOKEN;
  if (!token) {
    res.setHeader('Cache-Control', 'public, s-maxage=600');
    return res.status(200).send(JSON.stringify({ posts: [], note: 'X_BEARER_TOKEN not set' }));
  }
  try {
    if (!userId) userId = (await x('/users/by/username/' + USERNAME, token)).data.id;
    const d = await x('/users/' + userId + '/tweets?max_results=15&exclude=replies,retweets' +
      '&tweet.fields=created_at,entities,note_tweet,referenced_tweets' +
      '&expansions=referenced_tweets.id,referenced_tweets.id.author_id&user.fields=name,username', token);
    const inc = d.includes || {}, tweets = inc.tweets || [], users = inc.users || [];
    const posts = (d.data || []).map(tidy).map(p => {
      const q = p.quotedId && tweets.find(t => t.id === p.quotedId);
      const a = q && users.find(u => u.id === q.author_id);
      delete p.quotedId;
      if (q && a) p.quote = { name: a.name, username: a.username, text: tidy(q).text.slice(0, 280), url: 'https://x.com/' + a.username + '/status/' + q.id };
      return p;
    });
    res.setHeader('Cache-Control', 'public, s-maxage=3600, stale-while-revalidate=86400');
    return res.status(200).send(JSON.stringify({ posts }));
  } catch (e) {
    res.setHeader('Cache-Control', 'public, s-maxage=300');
    return res.status(502).send(JSON.stringify({ error: 'X unavailable' }));
  }
};
