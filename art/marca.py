"""Gera ícones PNG e a imagem de compartilhamento 1200x630. Rode depois de art/gerar.py."""
import base64
from pathlib import Path
from playwright.sync_api import sync_playwright

R = Path(__file__).resolve().parent.parent
P = R / "public"
uri = lambda f, m: f"data:{m};base64," + base64.b64encode((P / f).read_bytes()).decode()
def arte_social(chamada, indicacao):
    return f"""<style>
@font-face{{font-family:C;font-weight:700;src:url({uri('fonts/cormorant-garamond-latin-700-normal.woff2','font/woff2')})}}
@font-face{{font-family:C;font-style:italic;font-weight:500;src:url({uri('fonts/cormorant-garamond-latin-500-italic.woff2','font/woff2')})}}
@font-face{{font-family:S;font-weight:600;src:url({uri('fonts/source-sans-3-latin-600-normal.woff2','font/woff2')})}}
body{{margin:0;width:1200px;height:630px;overflow:hidden;background:#181716;color:#F2E6CF}}
img{{position:absolute;width:1200px;height:675px;top:-30px}}
div{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(13,17,20,.93),rgba(13,17,20,.75) 40%,rgba(13,17,20,0) 66%)}}
main{{position:absolute;left:72px;top:84px}}
h1{{margin:0;font:700 142px/.82 C;text-transform:uppercase}}
p{{margin:30px 0 0;font:italic 500 52px/1 C;color:#D8AF66}}
small{{display:block;margin-top:28px;font:600 25px S;color:#8BBAC5}}
</style><img src="{uri('img/encruzilhada-1920.webp','image/webp')}"><div></div>
<main><h1>Delta<br>Blues</h1><p>{chamada}</p><small>{indicacao}</small></main>"""


SOCIAIS = (("og.jpg", "Toda canção tem um preço", "RPG de mesa • Horror sobrenatural • d6"),
           ("og-en.jpg", "Every song has a price", "Tabletop RPG • Supernatural horror • d6"))
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    for arquivo, chamada, indicacao in SOCIAIS:
        pg.set_content(arte_social(chamada, indicacao)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
        pg.screenshot(path=str(P / arquivo), type="jpeg", quality=82)
    for nome, n in (("favicon-32.png", 32), ("apple-touch-icon.png", 180)):
        pg.set_viewport_size({"width": n, "height": n})
        pg.set_content(f'<body style="margin:0"><img width="{n}" height="{n}" src="{uri("favicon.svg","image/svg+xml")}">')
        pg.wait_for_timeout(150); pg.screenshot(path=str(P / nome))
    b.close()
