"""Gera as ilustrações originais de Delta Blues (SVG -> WebP/AVIF com grão de impressão).
Uso: python3 art/gerar.py   (requer rsvg-convert, Pillow e numpy)"""
import io, math, random, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "img"; OUT.mkdir(parents=True, exist_ok=True)
SRC = ROOT / "art" / "svg"; SRC.mkdir(parents=True, exist_ok=True)

CARVAO, INDIGO, HAINT, PERG, FERR, OURO = "#181716", "#233747", "#8BBAC5", "#F2E6CF", "#A54B37", "#D8AF66"

def svg(w, h, body, defs=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{defs}</defs>{body}</svg>'

def raster(markup):
    p = subprocess.run(["rsvg-convert", "-f", "png"], input=markup.encode(), capture_output=True, check=True)
    return Image.open(io.BytesIO(p.stdout)).convert("RGBA")

def lg(i, stops, x1=0, y1=0, x2=0, y2=1):
    s = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    return f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{s}</linearGradient>'

def rg(i, stops):
    s = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    return f'<radialGradient id="{i}">{s}</radialGradient>'

def path(d, fill="none", extra=""):
    return f'<path d="{d}" fill="{fill}" {extra}/>'

def poly(pts, fill, extra=""):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}" {extra}/>'

def line(x1, y1, x2, y2, c, w, extra=""):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w:.2f}" stroke-linecap="round" {extra}/>'

def circle(x, y, r, c, extra=""):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{c}" {extra}/>'

def ellipse(x, y, rx, ry, c, extra=""):
    return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{c}" {extra}/>'

def limb(pts, w, c):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

def grade(img, grain=9, seed=7):
    """Grão de filme + fibras de papel, discretos."""
    rng = np.random.default_rng(seed)
    a = np.asarray(img.convert("RGB")).astype(np.float32)
    h, w, _ = a.shape
    fine = rng.normal(0, grain, (h, w)).astype(np.float32)
    small = rng.normal(0, 1, (h // 6, w // 6))
    blot = np.asarray(Image.fromarray(((small * 28) + 128).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) - 128
    a += (fine + blot * 0.16)[..., None]
    # vinheta
    yy, xx = np.mgrid[0:h, 0:w]
    d = ((xx / w - .5) ** 2 + (yy / h - .5) ** 2)
    a *= (1 - d * 0.35)[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def save(img, name, widths, q=74):
    for wd in widths:
        im = img.resize((wd, round(img.height * wd / img.width)), Image.LANCZOS)
        im.save(OUT / f"{name}-{wd}.webp", "WEBP", quality=q, method=6)
        im.save(OUT / f"{name}-{wd}.avif", "AVIF", quality=52)

# ---------------------------------------------------------------- encruzilhada
def crossroads(W, H, vx, hz, moon, fig_h, name, seed=3):
    r = random.Random(seed)
    S = H / 1350
    defs = (lg("sky", [(0, "#0f1820", 1), (.38, INDIGO, 1), (.68, "#4b4a52", 1), (.86, "#8d5443", 1), (1, "#d09a5c", 1)])
            + rg("halo", [(0, OURO, .55), (.45, OURO, .18), (1, OURO, 0)])
            + lg("ground", [(0, "#3a2c27", 1), (.3, "#221d1b", 1), (1, "#121110", 1)])
            + lg("road", [(0, "#b07b52", 1), (.25, "#6e4636", 1), (1, "#33241f", 1)]))
    b = f'<rect width="{W}" height="{hz+4}" fill="url(#sky)"/>'
    for _ in range(int(W * hz / 9000)):
        y = r.random() ** 1.6 * hz * .62
        b += circle(r.random() * W, y, r.choice([.8, 1, 1.2, 1.9]) * S, PERG, f'opacity="{r.uniform(.15,.7):.2f}"')
    mx, my, mr = moon
    b += circle(mx, my, mr * 3.1, "url(#halo)")
    b += circle(mx, my, mr, "#ecd29a")
    for cx, cy, cr in [(-.3, -.25, .2), (.28, .1, .28), (-.12, .42, .13), (.4, -.4, .09)]:
        b += circle(mx + cx * mr, my + cy * mr, cr * mr, "#d5b06c", 'opacity=".55"')
    # nuvens em faixas de serigrafia
    for i, (yy, th, col, op) in enumerate([(.60, 13, "#39414d", .9), (.665, 7, "#3d3f49", .85), (.755, 17, "#6a4a47", .75), (.84, 8, "#7d4b40", .7), (.47, 8, INDIGO, .8)]):
        y = hz * yy; x = -100
        while x < W:
            L = r.uniform(180, 620) * S
            b += f'<rect x="{x:.0f}" y="{y + r.uniform(-9,9)*S:.0f}" width="{L:.0f}" height="{th*S*r.uniform(.5,1.2):.1f}" rx="{th*S/2:.1f}" fill="{col}" opacity="{op}"/>'
            x += L + r.uniform(60, 520) * S
    # linha de mata
    def trees(base, amp, col, step):
        s_ = poly([(0, base - 5), (W, base - 5), (W, base + 8), (0, base + 8)], col); x = 0
        while x < W + step:
            near = max(0, 1 - abs(x - vx) / (W * .09))
            clump = .55 + .45 * math.sin(x / (170 * S) + base) * math.sin(x / (67 * S))
            hh = amp * r.uniform(.3, 1) * max(.2, clump) * (1 - near * .82)
            if r.random() < .08:
                s_ += poly([(x - step * .45, base), (x, base - hh * 1.7), (x + step * .45, base)], col)
            for _ in range(3):
                s_ += ellipse(x + r.uniform(-step, step) * .6, base - hh * r.uniform(.15, .6), step * r.uniform(.4, .85), hh * r.uniform(.25, .5) + 2, col)
            x += step * .7
        return s_
    b += trees(hz, 62 * S, "#3b3437", 26 * S)
    b += trees(hz + 4 * S, 34 * S, "#25201f", 19 * S)
    b += f'<rect y="{hz}" width="{W}" height="{H-hz}" fill="url(#ground)"/>'
    depth = H - hz
    # sulcos do algodoal
    for k in range(-26, 27):
        if abs(k) < 3: continue
        xb = vx + k * 190 * S
        b += poly([(vx, hz), (xb - 36 * S, H), (xb + 36 * S, H)], "#171413", 'opacity=".75"')
    for k in range(-26, 27):
        if abs(k) < 3: continue
        xb = vx + (k + .5) * 190 * S
        t = .08
        while t < 1.02:
            x = vx + (xb - vx) * t; y = hz + depth * t
            if -20 < x < W + 20:
                for _ in range(int(2 + t * 6)):
                    px = x + r.gauss(0, 20 * t * S); py = y + r.gauss(0, 11 * t * S)
                    b += line(px, py + 3 * t * S, px + r.uniform(-8, 8) * t * S, py + 22 * t * S, "#4a3a2e", 1.6 * t * S)
                    if r.random() < .75:
                        b += circle(px, py, (0.7 + 4.4 * t) * S * r.uniform(.6, 1), PERG, f'opacity="{.18 + .42*(1-t) + r.uniform(0,.15):.2f}"')
            t *= 1.17
    # estrada principal
    half = W * .27 if W > H else W * .48
    b += poly([(vx - 4 * S, hz), (vx + 4 * S, hz), (vx + half, H), (vx - half, H)], "url(#road)")
    # estrada transversal
    cy = hz + depth * .34; th = depth * .075
    b += path(f"M0 {cy-th*.55} C {W*.3} {cy-th*.75}, {W*.7} {cy-th*.35}, {W} {cy-th*.6} L {W} {cy+th*.75} C {W*.7} {cy+th*.95}, {W*.3} {cy+th*.55}, 0 {cy+th*.9} Z", "#694435")
    for off in (-.05, .38):
        b += path(f"M0 {cy+th*off} C {W*.3} {cy+th*(off-.2)}, {W*.7} {cy+th*(off+.2)}, {W} {cy+th*off}", "none", f'stroke="#3d2a23" stroke-width="{5*S}" opacity=".8"')
    for side in (-1, 1):
        b += poly([(vx, hz), (vx + side * half * .38, H), (vx + side * half * .47, H)], "#2d1f1b", 'opacity=".75"')
    # poças refletindo o céu
    for _ in range(46):
        t = r.uniform(.12, 1); y = hz + depth * t
        x = vx + r.uniform(-.8, .8) * half * t
        wdt = r.uniform(14, 95) * t * S
        b += ellipse(x, y, wdt, max(1, wdt * .07), r.choice([OURO, "#c98a62", HAINT]), f'opacity="{r.uniform(.14,.4):.2f}"')
    # postes e fios
    tops = []
    for t in [1.0, .56, .33, .205, .13, .085, .056]:
        x = vx + half * 1.22 * t; base = hz + depth * t * .86
        hgt = H * .70 * t; wdt = 22 * t * S
        top = base - hgt
        b += poly([(x - wdt / 2, base), (x - wdt * .32, top), (x + wdt * .32, top), (x + wdt / 2, base)], "#14110f")
        arms = []
        for j, (dy, aw) in enumerate([(.045, 150), (.11, 120)]):
            ay = top + hgt * dy; a = aw * t * S
            b += line(x - a, ay + 4 * t * S, x + a, ay - 4 * t * S, "#14110f", 9 * t * S)
            for ox in (-.9, -.45, .45, .9):
                b += circle(x + ox * a, ay - 11 * t * S - ox * 4 * t * S, 4.2 * t * S, "#14110f")
                arms.append((x + ox * a, ay - 11 * t * S - ox * 4 * t * S))
        tops.append(arms)
    for a, c in zip(tops, tops[1:]):
        for (x1, y1), (x2, y2) in zip(a, c):
            b += path(f"M{x1:.1f} {y1:.1f} Q {(x1+x2)/2:.1f} {(y1+y2)/2 + abs(x1-x2)*.13:.1f} {x2:.1f} {y2:.1f}", "none", f'stroke="#14110f" stroke-width="{1.7*S}" opacity=".85"')
    for (x1, y1) in tops[0]:
        b += path(f"M{x1:.1f} {y1:.1f} Q {W+80} {y1+90*S} {W+420} {y1-60*S}", "none", f'stroke="#14110f" stroke-width="{2.2*S}"')
    # figura distante com estojo de violão
    fx = vx - half * .045; fy = cy + th * .35; u = fig_h / 100
    def P(x, y): return (fx + x * u, fy + y * u)
    INK = "#0c0b0b"
    b += poly([P(-7, 0), P(8, 0), P(-92, 36), P(-112, 33)], "#0c0b0b", 'opacity=".42"')
    b += limb([P(-4, -46), P(-7, -23), P(-8, -1)], 6.4 * u, INK) + limb([P(4, -46), P(6, -23), P(9, -1)], 6.4 * u, INK)
    b += path("M{} {} L{} {} L{} {} L{} {} L{} {} L{} {} Z".format(*P(-9, -79), *P(9, -79), *P(13, -36), *P(2, -40), *P(-1, -33), *P(-12, -37)), INK, f'stroke="{INK}" stroke-width="{4*u}" stroke-linejoin="round"')
    b += limb([P(-9, -76), P(-14, -61), P(-14, -45)], 4.8 * u, INK) + limb([P(9, -76), P(15, -62), P(18, -49)], 4.8 * u, INK)
    b += circle(*P(0, -87), 6.2 * u, INK)
    b += ellipse(*P(0, -91.5), 12.5 * u, 2.2 * u, INK) + path("M{} {} Q{} {} {} {} L{} {} Q{} {} {} {} Z".format(*P(-7, -92), *P(-7, -101), *P(-1, -99), *P(6, -101), *P(8, -99), *P(7, -92)), INK)
    # estojo
    b += f'<g transform="rotate(-9 {P(22,-30)[0]:.1f} {P(22,-30)[1]:.1f})">'
    b += path("M{} {} C{} {} {} {} {} {} C{} {} {} {} {} {} C{} {} {} {} {} {} C{} {} {} {} {} {} Z".format(
        *P(20, -51), *P(25, -51), *P(25, -45), *P(25, -39), *P(26, -33), *P(35, -24), *P(31, -13),
        *P(27, -3), *P(13, -3), *P(10, -13), *P(7, -24), *P(15, -33), *P(15, -39)), INK, "")
    b += "</g>"
    # contraluz
    b += line(*P(8.5, -78), *P(12, -40), OURO, .9 * u, 'opacity=".7"') + line(*P(4, -92), *P(5, -84), OURO, .9 * u, 'opacity=".6"')
    # árvore seca com barba-de-velho (moldura direita)
    def branch(x, y, ang, ln, wd, d):
        nonlocal b
        x2 = x + math.cos(ang) * ln; y2 = y + math.sin(ang) * ln
        b += line(x, y, x2, y2, "#0d0c0b", wd)
        if d > 0:
            for da in (r.uniform(-.8, -.25), r.uniform(.2, .75)):
                branch(x2, y2, ang + da, ln * r.uniform(.64, .8), wd * .6, d - 1)
        if 0 < d < 4:
            for _ in range(16):
                t = r.random(); mx_ = x + (x2 - x) * t; my_ = y + (y2 - y) * t
                L = r.uniform(16, 82) * S
                b += path(f"M{mx_:.1f} {my_:.1f} q{r.uniform(-9,9)*S:.1f} {L*.55:.1f} {r.uniform(-7,7)*S:.1f} {L:.1f}", "none", f'stroke="#141514" stroke-width="{r.uniform(1,3)*S:.1f}" opacity=".85"')
    if W > H:
        tx = W * .985
        b += poly([(tx - 55 * S, H), (tx - 24 * S, H * .42), (tx + 20 * S, H * .42), (tx + 60 * S, H)], "#0d0c0b")
        branch(tx, H * .46, -2.05, 190 * S, 34 * S, 5)
        branch(tx, H * .43, -1.35, 170 * S, 26 * S, 4)
    # capim em primeiro plano
    for _ in range(int(W * .45)):
        x = r.random() * W
        if abs(x - vx) < half * .9: continue
        hgt = r.uniform(12, 72) * S
        b += path(f"M{x:.0f} {H+4} q{r.uniform(-12,12):.0f} {-hgt*.6:.0f} {r.uniform(-26,26)*S:.0f} {-hgt:.0f}", "none", f'stroke="#0c0b0a" stroke-width="{r.uniform(1.5,3.6)*S:.1f}"')
    base_svg = svg(W, H, b, defs)
    (SRC / f"{name}.svg").write_text(base_svg)
    img = raster(base_svg)
    # névoa
    m = ""
    for _ in range(54):
        m += ellipse(r.random() * W, hz + r.gauss(26, 30) * S, r.uniform(110, 380) * S, r.uniform(7, 22) * S, r.choice(["#c9b9a0", "#a89f99", HAINT]), f'opacity="{r.uniform(.07,.2):.2f}"')
    for _ in range(14):
        m += ellipse(r.random() * W, hz + depth * r.uniform(.45, .62), r.uniform(150, 420) * S, r.uniform(8, 20) * S, "#8fa2aa", f'opacity="{r.uniform(.05,.12):.2f}"')
    fog = raster(svg(W, H, m)).filter(ImageFilter.GaussianBlur(15 * S))
    img.alpha_composite(fog)
    return grade(img)

# ---------------------------------------------------------------- pessoas (silhuetas)
INK = "#120f0e"
def head(x, y, r=17, hat=None):
    s = ellipse(x, y, r * .9, r, INK)
    if hat == "fedora":
        s += ellipse(x, y - r * .55, r * 1.75, r * .27, INK) + path(f"M{x-r} {y-r*.55} Q{x-r*1.02} {y-r*1.75} {x-r*.2} {y-r*1.4} Q{x+r*.7} {y-r*1.8} {x+r*.98} {y-r*.55} Z", INK)
    if hat == "cap":
        s += path(f"M{x-r*1.05} {y-r*.3} Q{x-r*1.1} {y-r*1.35} {x} {y-r*1.3} Q{x+r*.9} {y-r*1.3} {x+r*1.6} {y-r*.45} Z", INK)
    if hat == "cloche":
        s += path(f"M{x-r*1.15} {y+r*.15} Q{x-r*1.15} {y-r*1.5} {x} {y-r*1.35} Q{x+r*1.15} {y-r*1.4} {x+r*1.12} {y+r*.05} Q{x} {y-r*.45} {x-r*1.15} {y+r*.15} Z", INK)
    if hat == "bun":
        s += circle(x - r * .75, y - r * .65, r * .62, INK) + ellipse(x, y - r * .35, r * 1.02, r * .8, INK)
    if hat == "short":
        s += ellipse(x, y - r * .22, r * 1.0, r * .9, INK)
    return s

def torso(pts):
    d = "M" + " L".join(f"{x} {y}" for x, y in pts) + " Z"
    return path(d, INK, f'stroke="{INK}" stroke-width="9" stroke-linejoin="round"')

def juke():
    W, H = 1600, 1200; r = random.Random(11)
    defs = (lg("sky", [(0, "#101a23", 1), (.7, INDIGO, 1), (1, "#4a4348", 1)])
            + lg("lit", [(0, "#f6d692", 1), (.6, "#dfa452", 1), (1, "#a95b36", 1)])
            + rg("glow", [(0, "#eab463", .62), (.5, "#c97b45", .22), (1, "#a54b37", 0)])
            + lg("ground", [(0, "#3b2a23", 1), (1, "#131110", 1)])
            + lg("spill", [(0, "#e5ab5c", .72), (1, "#a54b37", 0)]))
    b = f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
    for _ in range(190):
        b += circle(r.random() * W, r.random() * 420, r.choice([.8, 1.1, 1.8]), PERG, f'opacity="{r.uniform(.2,.75):.2f}"')
    b += circle(1370, 150, 150, "url(#glow)", 'opacity=".5"') + circle(1370, 150, 46, "#ecd29a")
    for x in range(-40, W + 80, 46):
        hh = r.uniform(180, 390) if (x < 200 or x > 1390) else r.uniform(120, 240)
        b += ellipse(x, 812 - hh * .55, r.uniform(38, 72), hh * .55, "#14181a") + f'<rect x="{x-6}" y="{800-hh*.4}" width="12" height="{hh*.5}" fill="#14181a"/>'
    b += f'<rect y="800" width="{W}" height="400" fill="url(#ground)"/>'
    b += ellipse(790, 690, 800, 470, "url(#glow)")
    # parede
    b += poly([(250, 470), (800, 270), (1350, 470), (1350, 905), (250, 905)], "#35241e")
    for x in range(250, 1351, 31):
        top = 470 - (200 * (1 - abs(x - 800) / 550))
        b += line(x, top + 6, x, 902, "#241813", 3.4)
        if r.random() < .5: b += line(x + 11, r.uniform(top + 30, 780), x + 11, r.uniform(800, 890), "#4a342a", 2)
    # telhado de zinco
    b += poly([(205, 480), (800, 250), (1395, 480), (1388, 506), (800, 283), (212, 506)], "#59616a")
    for i in range(0, 25):
        t = i / 24
        for sx in (1, -1):
            x = 800 + sx * 595 * t; y = 252 + 228 * t
            b += line(x, y, x - sx * 7, y + 27, "#2c333a", 3)
    b += path("M630 316 l70 -27 l14 22 l-72 28 Z", FERR, 'opacity=".75"')
    # chaminé e fumaça
    b += f'<rect x="1075" y="285" width="40" height="95" fill="#171110"/>'
    for i in range(7):
        b += ellipse(1095 + i * 22 + r.uniform(-8, 8), 260 - i * 34, 22 + i * 9, 14 + i * 5, "#8a8d92", f'opacity="{.2 - i*.022:.3f}"')
    # janela alta redonda
    b += circle(800, 400, 36, "url(#lit)") + line(764, 400, 836, 400, "#241813", 7) + line(800, 364, 800, 436, "#241813", 7)
    # teto da varanda em haint blue
    b += poly([(170, 545), (1430, 545), (1365, 505), (235, 505)], "#4f6872")
    b += poly([(205, 545), (1395, 545), (1352, 592), (248, 592)], "#86b2bd")
    for x in range(285, 1340, 54):
        b += line(x, 548, 800 + (x - 800) * .955, 590, "#5f8995", 2.4)
    b += f'<rect x="170" y="540" width="1260" height="13" fill="#221714"/>'
    # janelas
    def window(x, y, w, h):
        s = f'<rect x="{x-14}" y="{y-14}" width="{w+28}" height="{h+28}" fill="#1c1210"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#lit)"/>'
        return s
    def mullion(x, y, w, h):
        return line(x + w / 2, y, x + w / 2, y + h, "#1c1210", 6) + line(x, y + h * .24, x + w, y + h * .24, "#1c1210", 6) + f'<rect x="{x-26}" y="{y+h+8}" width="{w+52}" height="15" fill="#1c1210"/>'
    b += window(325, 640, 235, 180) + window(1040, 640, 235, 180)
    # dançarinos na janela esquerda
    b += f'<clipPath id="w1"><rect x="325" y="640" width="235" height="180"/></clipPath><g clip-path="url(#w1)">'
    b += head(402, 702, 17, "short") + torso([(385, 728), (424, 728), (430, 800), (418, 830), (386, 830)])
    b += head(481, 712, 16, "bun") + torso([(466, 736), (496, 736), (492, 778), (522, 830), (448, 830), (472, 778)])
    b += limb([(420, 734), (440, 708), (456, 684)], 11, INK) + limb([(468, 740), (462, 715), (456, 684)], 9, INK)
    b += limb([(424, 745), (452, 770), (474, 766)], 11, INK) + limb([(386, 735), (362, 758), (366, 790)], 11, INK) + limb([(494, 742), (517, 762), (535, 741)], 9, INK)
    b += "</g>" + mullion(325, 640, 235, 180)
    # janela direita: ouvinte
    b += f'<clipPath id="w2"><rect x="1040" y="640" width="235" height="180"/></clipPath><g clip-path="url(#w2)">'
    b += head(1238, 705, 17, "cloche") + torso([(1219, 733), (1256, 733), (1262, 830), (1216, 830)])
    b += limb([(1222, 740), (1212, 775), (1238, 786)], 10, INK)
    b += "</g>" + mullion(1040, 640, 235, 180)
    # porta aberta com a cantora
    b += f'<rect x="690" y="620" width="220" height="285" fill="#1c1210"/><rect x="706" y="634" width="188" height="271" fill="url(#lit)"/>'
    b += poly([(894, 634), (954, 618), (954, 925), (894, 905)], "#4a2d22") + circle(905, 778, 5, OURO)
    b += head(792, 690, 18, "bun")
    b += limb([(795, 704), (794, 717)], 13, INK)
    b += torso([(772, 722), (815, 722), (806, 776), (812, 800), (836, 897), (800, 890), (764, 899), (776, 800), (781, 776)])
    b += limb([(813, 727), (842, 744), (860, 708)], 10, INK) + circle(861, 704, 7, INK)
    b += limb([(774, 729), (758, 768), (785, 765)], 10, INK)
    b += limb([(788, 892), (788, 905)], 9, INK) + limb([(812, 890), (815, 905)], 9, INK)
    # assoalho e degraus
    b += poly([(205, 905), (1395, 905), (1420, 933), (180, 933)], "#5a3c2c")
    b += f'<rect x="180" y="933" width="1240" height="24" fill="#241713"/>'
    for x in (215, 430, 1170, 1385):
        b += f'<rect x="{x-6}" y="955" width="22" height="42" fill="#17100e"/>'
    b += poly([(668, 933), (932, 933), (945, 961), (655, 961)], "#6a4833") + f'<rect x="655" y="961" width="290" height="25" fill="#2a1b15"/>'
    b += poly([(640, 986), (960, 986), (978, 1014), (622, 1014)], "#533828") + f'<rect x="622" y="1014" width="356" height="24" fill="#22160f"/>'
    b += poly([(660, 1038), (945, 1038), (1130, 1200), (440, 1200)], "url(#spill)")
    # colunas
    for x in (255, 615, 975, 1332):
        b += f'<rect x="{x}" y="590" width="20" height="318" fill="#20140f"/><rect x="{x+16}" y="590" width="4" height="318" fill="{OURO}" opacity=".35"/>'
    # violonista sentado
    gx = 1068
    b += line(gx - 6, 828, gx - 14, 917, INK, 8) + line(gx + 2, 874, gx + 55, 874, INK, 9) + line(gx + 52, 874, gx + 60, 919, INK, 8)
    b += head(gx + 26, 744, 19, "fedora") + torso([(gx + 4, 772), (gx + 41, 774), (gx + 43, 862), (gx + 3, 866)])
    b += limb([(gx + 20, 862), (gx + 72, 858), (gx + 78, 918)], 21, INK) + limb([(gx + 14, 866), (gx + 54, 868), (gx + 46, 920)], 19, INK)
    b += limb([(gx + 76, 920), (gx + 96, 921)], 12, INK) + limb([(gx + 46, 922), (gx + 64, 923)], 12, INK)
    g = f'<g transform="rotate(-16 {gx+45} 835)">'
    g += ellipse(gx + 30, 835, 35, 31, "#8d4a30") + ellipse(gx + 66, 835, 25, 23, "#8d4a30")
    g += circle(gx + 36, 835, 18, "#c9c2b2") + circle(gx + 36, 835, 7, "#6e6a62")
    g += f'<rect x="{gx+84}" y="830" width="82" height="10" fill="#24150f"/><rect x="{gx+163}" y="826" width="25" height="18" rx="3" fill="#24150f"/>' + "</g>"
    b += g
    b += limb([(gx + 12, 782), (gx - 6, 818), (gx + 28, 835)], 12, INK) + limb([(gx + 38, 782), (gx + 72, 826), (gx + 118, 812)], 12, INK)
    # senhora sentada no degrau, ouvindo
    b += head(566, 884, 18, "cloche") + torso([(548, 912), (583, 912), (590, 958), (545, 962)])
    b += path("M546 955 Q590 940 628 958 L640 1030 L604 1034 L596 985 L545 982 Z", INK)
    b += limb([(581, 918), (606, 944), (622, 955)], 11, INK) + limb([(622, 1033), (642, 1037)], 10, INK)
    # adulto e criança chegando pelo caminho
    b += ellipse(375, 1130, 135, 16, "#0b0a09", 'opacity=".6"')
    b += head(344, 890, 21, "fedora") + torso([(318, 922), (371, 922), (368, 1000), (374, 1040), (316, 1040), (322, 1000)])
    b += limb([(330, 1035), (322, 1085), (312, 1128)], 19, INK) + limb([(360, 1035), (368, 1082), (386, 1126)], 19, INK)
    b += limb([(320, 929), (300, 975), (302, 1020)], 13, INK) + limb([(369, 929), (392, 975), (414, 1012)], 13, INK)
    b += head(437, 987, 16, "short") + torso([(424, 1010), (452, 1010), (458, 1068), (418, 1068)])
    b += limb([(429, 1068), (426, 1100), (424, 1126)], 11, INK) + limb([(448, 1068), (454, 1098), (460, 1124)], 11, INK)
    b += limb([(426, 1016), (414, 1012)], 8, INK) + limb([(450, 1016), (466, 1043), (466, 1060)], 8, INK)
    b += line(369, 928, 374, 1034, OURO, 3, 'opacity=".55"') + line(453, 1012, 458, 1065, OURO, 2.5, 'opacity=".55"')
    # lampião e varal de luzes
    b += path("M265 596 Q450 645 625 596 M985 596 Q1160 645 1335 596", "none", 'stroke="#17100e" stroke-width="2.5"')
    for x0 in (265, 985):
        for i in range(1, 8):
            t = i / 8; x = x0 + 360 * t; y = 596 + 49 * 4 * t * (1 - t) * .55
            b += circle(x, y + 6, 15, "url(#glow)") + circle(x, y + 6, 4.4, "#ffe2a0")
    for _ in range(720):
        x = r.random() * W; y = r.uniform(1030, 1215)
        if 540 + (1040 - y) * 1.1 < x < 1040 - (1040 - y) * 1.1: continue
        b += path(f"M{x:.0f} {y:.0f} q{r.uniform(-7,7):.0f} -14 {r.uniform(-14,14):.0f} {-r.uniform(10,38):.0f}", "none", 'stroke="#0e0c0b" stroke-width="2.4"')
    m = svg(W, H, b, defs); (SRC / "juke.svg").write_text(m)
    return grade(raster(m), 8)

# ---------------------------------------------------------------- ressonadora à porta
def resonator(W, H, gx, name):
    r = random.Random(21)
    defs = (lg("lit", [(0, "#f7dc9d", 1), (.55, "#dda150", 1), (1, "#8e432f", 1)])
            + lg("wood", [(0, "#5b3426", 1), (.5, "#8a5232", 1), (1, "#3d221a", 1)], 0, 0, 1, 1)
            + lg("metal", [(0, "#efe8da", 1), (.42, "#8f918c", 1), (.62, "#d8d2c2", 1), (1, "#55575a", 1)], 0, 0, 1, 1)
            + rg("glow", [(0, "#e8ae5c", .6), (1, "#a54b37", 0)])
            + lg("spill", [(0, "#dc9f55", .66), (1, "#a54b37", 0)]))
    fl = H * .83
    b = f'<rect width="{W}" height="{H}" fill="#151b20"/>'
    x = 0
    while x < W:
        w = r.uniform(62, 88)
        b += f'<rect x="{x:.0f}" y="0" width="{w-4:.0f}" height="{fl}" fill="{r.choice(["#1d2a33","#1a252d","#202e38","#172128"])}"/>'
        for _ in range(5):
            xx = x + r.uniform(8, w - 14); y = r.uniform(0, fl)
            b += path(f"M{xx:.0f} {y:.0f} q{r.uniform(-6,6):.0f} 60 {r.uniform(-3,3):.0f} {r.uniform(70,220):.0f}", "none", 'stroke="#10171c" stroke-width="2"')
        b += circle(x + w / 2, r.uniform(40, 90), 3.2, "#0d1114") + circle(x + w / 2, fl - r.uniform(30, 70), 3.2, "#0d1114")
        x += w
    dx = gx + 110
    b += ellipse(dx + 130, H * .45, 640, 700, "url(#glow)")
    b += f'<rect x="{dx-34}" y="{H*.07}" width="360" height="{fl-H*.07}" fill="#2b1a14"/>'
    b += f'<rect x="{dx}" y="{H*.07+34}" width="292" height="{fl-H*.07-34}" fill="url(#lit)"/>'
    b += poly([(dx + 190, H * .07 + 34), (dx + 292, H * .07 + 34), (dx + 292, fl), (dx + 190, fl - 46)], "#6b3b28")
    for k in (215, 243, 270):
        b += line(dx + k, H * .07 + 38, dx + k, fl - 30, "#4a281c", 3)
    b += circle(dx + 206, H * .5, 8, OURO)
    b += f'<rect y="{fl}" width="{W}" height="{H-fl}" fill="#2a1c17"/>'
    for i in range(1, 6):
        y = fl + (H - fl) * (i / 6) ** 1.25
        b += line(0, y, W, y, "#150e0c", 2 + i)
    for _ in range(60):
        xx = r.random() * W; i = r.randint(0, 5)
        b += line(xx, fl + (H - fl) * (i / 6) ** 1.25, xx - r.uniform(-8, 8), fl + (H - fl) * ((i + 1) / 6) ** 1.25, "#150e0c", 2.5)
    b += poly([(dx, fl), (dx + 190, fl), (dx + 130, H), (dx - 430, H)], "url(#spill)")
    # violão ressonador
    by = fl - 178
    b += ellipse(gx - 95, fl + 12, 250, 24, "#0a0807", 'opacity=".7"')
    g = f'<g transform="translate({gx} {fl}) rotate(7) scale(.82) translate({-gx} {-fl})">'
    body = (f"M{gx} {by-330} C{gx+98} {by-332} {gx+142} {by-282} {gx+134} {by-215} C{gx+128} {by-168} {gx+98} {by-148} {gx+104} {by-112} "
            f"C{gx+112} {by-72} {gx+192} {by-52} {gx+190} {by+42} C{gx+188} {by+138} {gx+104} {by+184} {gx} {by+184} "
            f"C{gx-104} {by+184} {gx-188} {by+138} {gx-190} {by+42} C{gx-192} {by-52} {gx-112} {by-72} {gx-104} {by-112} "
            f"C{gx-98} {by-148} {gx-128} {by-168} {gx-134} {by-215} C{gx-142} {by-282} {gx-98} {by-332} {gx} {by-330} Z")
    g += f'<g transform="translate(-17 6)">' + path(body, "#241410") + "</g>"
    g += path(body, "url(#wood)", f'stroke="{PERG}" stroke-width="5" stroke-opacity=".78"')
    for i in range(24):
        xx = gx - 170 + i * 15 + r.uniform(-4, 4)
        g += path(f"M{xx:.0f} {by-295 if abs(xx-gx)<95 else by-30:.0f} q{r.uniform(-12,12):.0f} 190 {r.uniform(-5,5):.0f} {r.uniform(150,430) if abs(xx-gx)<95 else r.uniform(60,150):.0f}", "none", 'stroke="#2c170f" stroke-width="1.6" opacity=".38"')
    # telas superiores
    for sx in (-1, 1):
        cx = gx + sx * 78; cy = by - 232
        g += circle(cx, cy, 29, "url(#metal)") + circle(cx, cy, 22, "#241713")
        for k in range(-2, 3):
            g += line(cx - 18, cy + k * 8, cx + 18, cy + k * 8, "#8d8b84", 1.6) + line(cx + k * 8, cy - 18, cx + k * 8, cy + 18, "#8d8b84", 1.6)
    # prato do ressonador
    py = by + 12
    g += circle(gx, py, 141, "#2a1a13") + circle(gx, py, 134, "url(#metal)")
    g += circle(gx, py, 122, "none", 'stroke="#5e605f" stroke-width="3"')
    for i in range(30):
        a = i / 30 * 2 * math.pi
        g += circle(gx + math.cos(a) * 104, py + math.sin(a) * 104, 7.4, "#30251f")
    g += circle(gx, py, 83, "none", 'stroke="#6a6c6a" stroke-width="4"') + circle(gx, py, 74, "none", 'stroke="#f3ecdd" stroke-width="2"')
    for i in range(8):
        a = i / 8 * 2 * math.pi + .39
        g += line(gx + math.cos(a) * 17, py + math.sin(a) * 17, gx + math.cos(a) * 70, py + math.sin(a) * 70, "#55575a", 12)
    g += circle(gx, py, 20, "url(#metal)", 'stroke="#4a4c4e" stroke-width="3"')
    g += f'<rect x="{gx-42}" y="{py-8}" width="84" height="15" rx="3" fill="#3a241a"/>'
    # braço
    nt = by - 690
    g += poly([(gx - 30, by - 118), (gx - 23, nt), (gx + 23, nt), (gx + 30, by - 118)], "#2a170f", f'stroke="{PERG}" stroke-width="2.5" stroke-opacity=".7"')
    y = nt + 24; step = 37
    while y < by - 125:
        g += line(gx - 26, y, gx + 26, y, "#c9c3b4", 2.8); y += step; step *= .945
    for yy in (nt + 80, nt + 190, nt + 285):
        g += circle(gx, yy, 5.5, PERG)
    # cabeça vazada
    g += path(f"M{gx-24} {nt} L{gx-37} {nt-152} Q{gx} {nt-176} {gx+37} {nt-152} L{gx+24} {nt} Z", "#4a2a1b", f'stroke="{PERG}" stroke-width="2.5" stroke-opacity=".7"')
    for sx in (-1, 1):
        g += f'<rect x="{gx+sx*14-5}" y="{nt-132}" width="10" height="105" rx="5" fill="#150d0a"/>'
        for k in range(3):
            yy = nt - 116 + k * 40
            g += line(gx + sx * 35, yy, gx + sx * 50, yy, "#bdb8aa", 6) + ellipse(gx + sx * 58, yy, 9, 13, "#d8d2c2")
    # estandarte e cordas
    g += path(f"M{gx-34} {py+66} L{gx+34} {py+66} L{gx+15} {py+164} L{gx-15} {py+164} Z", "url(#metal)")
    for i in range(6):
        o = (i - 2.5)
        g += line(gx + o * 6.6, nt, gx + o * 11, py + 70, "#f4efe4", 1.15 + (5 - i) * .22, 'opacity=".9"')
        g += line(gx + o * 6.6, nt, gx + (-14 if i < 3 else 14), nt - 116 + (i % 3) * 40, "#d9d4c8", 1)
    g += path(f"M{gx+134} {by-215} C{gx+128} {by-168} {gx+98} {by-148} {gx+104} {by-112} C{gx+112} {by-72} {gx+192} {by-52} {gx+190} {by+42} C{gx+188} {by+138} {gx+104} {by+184} {gx} {by+184}", "none", 'stroke="#ffdc96" stroke-width="7" stroke-linecap="round"')
    g += "</g>"
    b += g
    m = svg(W, H, b, defs); (SRC / f"{name}.svg").write_text(m)
    return grade(raster(m), 8, 5)

if __name__ == "__main__":
    wide = crossroads(2400, 1350, 1690, 790, (1900, 560, 150), 215, "encruzilhada")
    save(wide, "encruzilhada", [1280, 1920, 2400], 72)
    tall = crossroads(1080, 1180, 540, 640, (760, 420, 130), 215, "encruzilhada-mobile", 5)
    save(tall, "encruzilhada-mobile", [540, 780, 1080], 72)
    save(juke(), "juke-joint", [640, 960, 1600])
    save(resonator(2000, 1200, 1390, "ressonadora"), "ressonadora", [1280, 2000])
    save(resonator(1000, 1200, 520, "ressonadora-mobile"), "ressonadora-mobile", [640, 1000])
    prev = ROOT / "art" / "prova"; prev.mkdir(exist_ok=True)
    wide.resize((1500, 844)).save(prev / "hero.png")
    wide.save(prev / "hero-full.png")
