"""Builds preview pictures and share pages. Run after adding a puzzle to puzzles.js:
     pip install playwright pillow && python3 tools/make_share.py
   Makes s/<id>.html + s/<id>.jpg for each puzzle, s/site.jpg for the front page, and s/pages.js."""
import html, io, json, pathlib, re, subprocess
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://mjmaloft.github.io/puzzles/"
OUT = ROOT / "s"; OUT.mkdir(exist_ok=True)
FRONT = "rice-lake-sunrise"   # picture used for the front page
W, H = 1200, 630
puzzles = json.loads(subprocess.check_output(["node", "-e",
    "global.window={};require('./puzzles.js');console.log(JSON.stringify(window.PUZZLES))"], cwd=ROOT))
PAGE = """<!DOCTYPE html><meta charset=utf-8><style>@font-face{font-family:Fredoka;font-weight:600;src:url(data:font/woff2;base64,FONT)}
body{margin:0;width:1200px;height:630px;position:relative;overflow:hidden;font-family:Fredoka,sans-serif;font-weight:600;color:#fff;background:#1d1829}
canvas{position:absolute;inset:0}.t{position:absolute;left:60px;right:60px;top:38px;text-align:center;font-size:92px;line-height:1;text-shadow:0 3px 18px rgba(0,0,0,.6)}
.b{position:absolute;left:50%;transform:translateX(-50%);bottom:44px;background:#1d1829;border-radius:22px;padding:18px 34px 20px;font-size:46px;line-height:1.1;white-space:nowrap}.b span{color:#ff7a59}</style>
<canvas id=c width=1200 height=630></canvas><script>
const TAB=[[.30,0],[.45,.05],[.40,.10],[.30,.20],[.40,.26],[.50,.26],[.60,.26],[.70,.20],[.60,.10],[.55,.05],[.70,0],[1,0]];
window.go=async(src,front)=>{const im=new Image();im.src=src;await im.decode();const g=c.getContext('2d'),W=1200,H=630,s=Math.max(W/im.width,H/im.height);
g.drawImage(im,(W-im.width*s)/2,(H-im.height*s)/2,im.width*s,im.height*s);
const cols=8,rows=4,cw=W/cols,ch=H/rows,S=Math.min(cw,ch);let seed=279;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
const line=(ax,ay,ux,uy,L)=>{const q=rnd()<.5?1:-1,pt=(t,h)=>{const a=L/2+(t-.5)*S;return[ax+ux*a+uy*h*S*q,ay+uy*a+ux*h*S*q]};
g.moveTo(ax,ay);g.lineTo(...pt(0,0));for(let i=0;i<TAB.length;i+=3)g.bezierCurveTo(...pt(...TAB[i]),...pt(...TAB[i+1]),...pt(...TAB[i+2]));g.lineTo(ax+ux*L,ay+uy*L)};
g.beginPath();for(let y=1;y<rows;y++)for(let x=0;x<cols;x++)line(x*cw,y*ch,1,0,cw);for(let x=1;x<cols;x++)for(let y=0;y<rows;y++)line(x*cw,y*ch,0,1,ch);
g.lineWidth=3;g.strokeStyle='rgba(0,0,0,.5)';g.stroke();g.translate(-1.5,-1.5);g.lineWidth=2;g.strokeStyle='rgba(255,255,255,.6)';g.stroke();
if(front)document.body.insertAdjacentHTML('beforeend','<div class=t>Solve the flight</div><div class=b>MJM Aloft <span>Puzzles</span></div>');
await document.fonts.load('600 40px Fredoka');await document.fonts.ready}</script>"""
import base64
PAGE = PAGE.replace('FONT', base64.b64encode((ROOT / 'tools/fredoka-600.woff2').read_bytes()).decode())
def source(p):
    # full picture, scaled down once, handed to the page as data
    f = ROOT / (p.get("print") or p["poster"])
    im = Image.open(f).convert("RGB"); im.thumbnail((2400, 2400))
    b = io.BytesIO(); im.save(b, "JPEG", quality=92)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
with sync_playwright() as pw:
    br = pw.chromium.launch(); pg = br.new_page(viewport={"width": W, "height": H})
    for p in puzzles + [None]:
        front = p is None
        q = next(x for x in puzzles if x["id"] == FRONT) if front else p
        pg.set_content(PAGE); pg.evaluate("([s,f])=>go(s,f)", [source(q), front])
        pg.screenshot(path=str(OUT / (("site" if front else p["id"]) + ".jpg")), type="jpeg", quality=82)
    br.close()
for p in puzzles:
    title = re.sub(r" \(still photo\)$", "", p["title"])
    video = p["clip"].lower().endswith((".mp4", ".m4v", ".webm", ".mov"))
    kind = "A jigsaw puzzle where every piece keeps playing." if video else "A jigsaw puzzle from " + ("a phone photo." if p.get("from") == "phone" else "a drone photo.")
    e = lambda s: html.escape(s, quote=True)
    desc = " ".join(x for x in [kind, (p.get("place") + ".") if p.get("place") else "", "Free, no sign-in."] if x)
    pid = p["id"]
    (OUT / f"{pid}.html").write_text(f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} · MJM Aloft Puzzle</title>
<meta name="description" content="{e(desc)}">
<meta property="og:type" content="website"><meta property="og:site_name" content="MJM Aloft Puzzles">
<meta property="og:title" content="Can you solve it? {e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}s/{pid}.html">
<meta property="og:image" content="{SITE}s/{pid}.jpg"><meta property="og:image:width" content="{W}"><meta property="og:image:height" content="{H}">
<meta property="og:image:alt" content="{e(title)}, cut into jigsaw pieces">
<meta name="twitter:card" content="summary_large_image">
<style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#1d1829;font:18px system-ui,sans-serif}}a{{color:#7cc6ff}}</style>
<script>{{const q=new URLSearchParams(location.search),still=q.get('v')==='still';q.delete('v');q.set('via','share');location.replace('../play.html?'+q+'#{pid}'+(still?'--still':''))}}</script>
</head><body><a href="../play.html#{pid}">Open the puzzle: {e(title)}</a></body></html>
""")
(OUT / "pages.js").write_text("// Made by tools/make_share.py\nwindow.SHARE_PAGES = " + json.dumps([p["id"] for p in puzzles]) + ";\n")
