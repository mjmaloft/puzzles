// Sharing: phones open their own share sheet, computers copy the message and link.
// s/<id>.html is a small page that gives a shared puzzle its own preview picture.
// tools/make_share.py builds those pages and s/pages.js (the list of ids that have one).
window.mjmShare = async function (btn, o) {
  const label = btn.textContent, say = t => { btn.textContent = t; setTimeout(() => { btn.textContent = label }, 2500) };
  window.mjmTrack('share/' + (o.id || 'site'), 'Pressed Share: ' + (o.title || 'the site'));
  if (navigator.share && matchMedia('(pointer:coarse)').matches) {
    try { await navigator.share({ title: 'MJM Aloft Puzzles', text: o.text, url: o.url }); return }
    catch (e) { if (e && e.name === 'AbortError') return }
  }
  try { await navigator.clipboard.writeText(o.text + ' ' + o.url); say('Link copied!') }
  catch (e) { prompt('Copy this link to share:', o.url) }
};
window.mjmShareUrl = function (id, opts) {
  const base = new URL('.', location.href).href.split(/[?#]/)[0];
  if (!id) return base;
  const still = id.endsWith('--still'), main = still ? id.slice(0, -7) : id, q = new URLSearchParams(opts || {});
  if (!(window.SHARE_PAGES || []).includes(main)) return base + 'play.html#' + encodeURIComponent(id);
  if (still) q.set('v', 'still');
  const s = q.toString();
  return base + 's/' + encodeURIComponent(main) + '.html' + (s ? '?' + s : '');
};
