"""Render 1200x630 Brolgo preview images.
Usage: python3 make_og.py <fonts_dir> <out_dir> <jobs.json>
jobs.json: [{"slug": "...", "eyebrow": "...", "title": "..."}]
"""
import json, sys, html, os
from playwright.sync_api import sync_playwright
from PIL import Image

fonts, out, jobs = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3]))
F = fonts + "/@fontsource"
MARK = ('<g transform="translate(-80,-28) scale(2.78)"><circle cx="36" cy="13" r="8.5" fill="#D9472B"/>'
        '<rect x="30" y="27" width="12" height="63" rx="6" fill="#2B3440"/>'
        '<circle cx="60" cy="66" r="18" fill="none" stroke="#2B3440" stroke-width="12"/></g>')

def page(eyebrow, title):
    return f'''<html><head><style>
@font-face{{font-family:PJS;font-weight:500;src:url(file://{F}/plus-jakarta-sans/files/plus-jakarta-sans-latin-500-normal.woff2)}}
@font-face{{font-family:PJS;font-weight:800;src:url(file://{F}/plus-jakarta-sans/files/plus-jakarta-sans-latin-800-normal.woff2)}}
@font-face{{font-family:JBM;font-weight:500;src:url(file://{F}/jetbrains-mono/files/jetbrains-mono-latin-500-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}
body{{width:1200px;height:630px;background:#F6F5F2;font-family:PJS;color:#2B3440;position:relative;overflow:hidden}}
.wm{{position:absolute;right:-70px;bottom:-110px;width:520px;height:520px;opacity:.07}}
.logo{{position:absolute;left:72px;top:60px;width:150px;height:60px}}
.box{{position:absolute;left:72px;right:200px;top:170px;bottom:120px;display:flex;flex-direction:column;justify-content:center}}
.eb{{font-family:JBM;font-weight:500;font-size:22px;letter-spacing:.08em;text-transform:uppercase;color:#B5361E;margin-bottom:22px}}
h1 em{{font-style:normal;color:#D9472B}}
h1{{font-weight:800;letter-spacing:-.035em;line-height:1.06;font-size:76px}}
.foot{{position:absolute;left:72px;bottom:56px;font-family:JBM;font-size:22px;color:#4A525D;display:flex;align-items:center;gap:14px}}
.foot i{{width:44px;height:5px;background:#D9472B;border-radius:3px;display:block}}
</style></head><body>
<svg class="wm" viewBox="35.5 23.0 519.0 519.0"><g transform="translate(-17,18) scale(5.6)" fill="#2B3440"><circle cx="36" cy="13" r="8.5"/><rect x="30" y="27" width="12" height="63" rx="6"/><circle cx="60" cy="66" r="18" fill="none" stroke="#2B3440" stroke-width="12"/></g></svg>
<svg class="logo" viewBox="0 -20 750 300">{MARK}<text x="162" y="222" font-family="PJS" font-weight="800" font-size="240" letter-spacing="-8" fill="#2B3440">rolgo</text></svg>
<div class="box"><p class="eb">{html.escape(eyebrow)}</p><h1 id="t">{title}</h1></div>
<div class="foot"><i></i>brolgo.com.au</div>
<script>
document.fonts.ready.then(()=>{{const b=document.querySelector('.box'),t=document.getElementById('t');let s=76;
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
        fam = pg.evaluate("getComputedStyle(document.getElementById('t')).fontFamily")
        png = os.path.join(out, j["slug"] + ".png")
        pg.screenshot(path=png)
        jpg = os.path.join(out, j["slug"] + ".jpg")
        Image.open(png).convert("RGB").save(jpg, quality=86, optimize=True, progressive=True)
        os.remove(png)
        print(j["slug"], fam, os.path.getsize(jpg) // 1024, "KB")
    os.remove(tmp)
    b.close()
