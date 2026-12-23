"""Renders the link preview images and the phone icon. Needs: pip install playwright."""
import csv, pathlib, base64
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent
b = lambda p: base64.b64encode((R / p).read_bytes()).decode()
D = [(float(r["quebec"]), float(r["ontario"])) for r in csv.DictReader(open(R / "assets/data/unemployment-quebec-ontario.csv"))]
ridge = lambda k: "M0 230 " + " ".join(f"L{i*1200/49:.1f} {230-r[k]*14:.1f}" for i, r in enumerate(D)) + " L1200 230Z"
FONT = f"@font-face{{font-family:S;src:url(data:font/woff2;base64,{b('assets/fonts/source-serif-4.woff2')});font-weight:200 900}}@font-face{{font-family:I;src:url(data:font/woff2;base64,{b('assets/fonts/inter.woff2')});font-weight:100 900}}"
BASE = f"<style>{FONT}*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:630px;overflow:hidden;position:relative;background:linear-gradient(#dcebe8,#f4f8f7 80%);color:#12241d;font-family:I}}h1{{font:600 84px/1.05 S;letter-spacing:-.02em}}p{{font-size:33px;line-height:1.4;color:#4b5e56;margin-top:24px}}.c{{position:absolute;left:72px;top:92px;width:680px}}svg{{position:absolute;left:0;bottom:0}}</style>"
RIDGE = f'<svg width="1200" height="230"><path d="{ridge(1)}" fill="#9cc0b3"/><path d="{ridge(0)}" fill="#123c2e"/></svg>'
SUN = f'<div style="position:absolute;right:90px;top:112px;width:330px;height:330px;border-radius:50%;background:#f2b544;padding:13px;box-shadow:0 0 0 28px #f2b54450,0 0 0 62px #f2b54424"><img style="width:100%;border-radius:50%" src="data:image/webp;base64,{b("assets/img/portrait.webp")}"></div>'
PAGES = {
  "og-home": BASE + SUN + '<div class="c"><h1>Issam Abdo Ahmad</h1><p>Applied economist in Montréal<br>Research, teaching, hiking</p></div>' + RIDGE,
  "og-teaching": BASE + SUN + '<div class="c"><h1>Economics,<br>one on one</h1><p>Online or in Montréal, $50 per hour<br>Free 15 minute consultation</p></div>' + RIDGE,
  "og-hiking": BASE + f'<div style="position:absolute;inset:0;background:url(data:image/webp;base64,{b("assets/img/mtlroadtrips-cover.webp")}) center/cover"></div><div style="position:absolute;left:0;top:0;bottom:0;width:560px;background:#123c2e"></div><div class="c" style="left:60px;top:200px;width:460px"><h1 style="color:#fff;font-size:70px">MTLRoadTrips</h1><p style="color:#cfe3da">Group hikes around Québec, from Montréal</p></div>'}
with sync_playwright() as p:
    pg = p.chromium.launch().new_page(viewport={"width": 1200, "height": 630})
    for n, h in PAGES.items():
        pg.set_content(h); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(200); pg.screenshot(path=R / f"assets/img/{n}.jpg", type="jpeg", quality=88)
    pg.set_viewport_size({"width": 180, "height": 180})
    pg.set_content(f'<body style="margin:0;background:#123c2e">{(R / "assets/img/icon.svg").read_text().replace("<svg ", "<svg width=180 height=180 ")}'); pg.screenshot(path=R / "assets/img/icon-180.png")
