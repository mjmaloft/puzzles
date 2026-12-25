// MJM Aloft puzzle usage counter (GoatCounter: free, no cookies, no personal data).
// Dashboard: https://<code>.goatcounter.com  (sign in there to see the numbers)
// Counts page views plus these events per puzzle:
//   open/<id>   someone opened the puzzle page
//   start/<id>  they pressed Start (or Play & record)
//   solve/<id>  they finished it
//   share/<id>       someone pressed Share (share/site is the front page)
//   from-share/<id>  someone arrived from a shared link
// Your-own-photo puzzles show up as start/my-puzzle and solve/my-puzzle.
// Set the code to "" to switch counting off.
window.MJM_STATS_CODE = "mjmaloft";
(function () {
  var code = window.MJM_STATS_CODE, q = [];
  window.mjmTrack = function () {};
  if (!code || /[?&]autosolve/.test(location.search)) return;
  function ready() { return window.goatcounter && typeof window.goatcounter.count === "function"; }
  function send(e) { try { window.goatcounter.count(e); } catch (_) {} }
  window.mjmTrack = function (name, title) {
    var e = { path: String(name), title: String(title || name), event: true };
    if (ready()) send(e); else q.push(e);
  };
  var s = document.createElement("script");
  s.async = true;
  s.src = "https://gc.zgo.at/count.js";
  s.setAttribute("data-goatcounter", "https://" + code + ".goatcounter.com/count");
  s.onload = function () { while (q.length) send(q.shift()); };
  document.head.appendChild(s);
})();
