"""Render 1200x630 Brolgo preview images.
Usage: python3 make_og.py <fonts_dir> <out_dir> <jobs.json>
jobs.json: [{"slug": "...", "eyebrow": "...", "title": "..."}]
Logo artwork is read from /brand/logo.svg and /brand/icon.svg in this repo.
"""
import json, sys, html, os, re
from playwright.sync_api import sync_playwright
from PIL import Image

fonts, out, jobs = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3]))
F = fonts + "/@fontsource"
BRAND = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "brand")
def inner(name, ink, dot):
    s = open(os.path.join(BRAND, name)).read()
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    paths = re.findall(r'd="([^"]+)"', s)
    return vb, f'<path fill="{ink}" d="{paths[0]}"/><path fill="{dot}" d="{paths[1]}"/>'
LOGO_VB, LOGO = inner("logo.svg", "#141414", "#DB001B")
ICON_VB, ICON = inner("icon.svg", "#141414", "#141414")

def page(eyebrow, title):
    return f'''<html><head><style>
@font-face{{font-family:MS;font-weight:500;src:url(file://{F}/montserrat/files/montserrat-latin-500-normal.woff2)}}
@font-face{{font-family:MS;font-weight:700;src:url(file://{F}/montserrat/files/montserrat-latin-700-normal.woff2)}}
@font-face{{font-family:JBM;font-weight:500;src:url(file://{F}/jetbrains-mono/files/jetbrains-mono-latin-500-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}
body{{width:1200px;height:630px;background:#F4F1E9;font-family:MS;color:#141414;position:relative;overflow:hidden}}
.wm{{position:absolute;right:-40px;bottom:-90px;height:560px;opacity:.06}}
.logo{{position:absolute;left:72px;top:60px;height:54px}}
.box{{position:absolute;left:72px;right:200px;top:170px;bottom:120px;display:flex;flex-direction:column;justify-content:center}}
.eb{{font-family:JBM;font-weight:500;font-size:22px;letter-spacing:.08em;text-transform:uppercase;color:#B80017;margin-bottom:22px}}
h1 em{{font-style:normal;color:#DB001B}}
h1{{font-weight:700;letter-spacing:-.025em;line-height:1.08;font-size:70px}}
.foot{{position:absolute;left:72px;bottom:56px;font-family:JBM;font-size:22px;color:#4A4844;display:flex;align-items:center;gap:14px}}
.foot i{{width:16px;height:16px;background:#DB001B;border-radius:50%;display:block}}
</style></head><body>
<svg class="wm" viewBox="{ICON_VB}">{ICON}</svg>
<svg class="logo" viewBox="{LOGO_VB}">{LOGO}</svg>
<div class="box"><p class="eb">{html.escape(eyebrow)}</p><h1 id="t">{title}</h1></div>
<div class="foot"><i></i>brolgo.com.au</div>
<script>
document.fonts.ready.then(()=>{{const b=document.querySelector('.box'),t=document.getElementById('t');let s=70;
while((t.scrollHeight+60>b.clientHeight||t.scrollWidth>b.clientWidth)&&s>40){{s-=2;t.style.fontSize=s+'px'}}document.body.dataset.done=1}});
</script></body></html>'''

os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    tmp = os.path.join(out, "_tmp.html")
    for j in jobs:
        open(tmp, "w").write(page(j["eyebrow"], j["title"]))
        pg.goto("file://" + tmp)
        pg.wait_for_selector("body[data-done]")
        png = os.path.join(out, j["slug"] + ".png")
        pg.screenshot(path=png)
        jpg = os.path.join(out, j["slug"] + ".jpg")
        Image.open(png).convert("RGB").save(jpg, quality=86, progressive=True)
        os.remove(png)
        print(j["slug"], os.path.getsize(jpg) // 1024, "KB")
    os.remove(tmp)
    b.close()
