"""The sunken ship's pictures, drawn from code so they stay alike.

    python tools/draw.py            writes pictures/<name>.svg

Rooms are 800 x 500, things 100 x 100 (the engine places them, see
adventure.json "at"). Plain SVG: shapes and gradients, no scripts, no
animation, no images inside - so they show on every screen.
"""
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "pictures"
random.seed(7)                      # the same pictures every time


def svg(w, h, *parts):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            + "".join(parts) + "</svg>\n")


def room(*parts, top="#123b52", bottom="#061a26"):
    sky = (f'<defs><linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
           f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs>'
           '<rect width="800" height="500" fill="url(#water)"/>')
    return svg(800, 500, sky, *parts, bubbles(8), particles())


def bubbles(n, x0=0, x1=800):
    out = []
    for _ in range(n):
        x, y, r = random.uniform(x0, x1), random.uniform(20, 460), random.uniform(2, 6)
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="none" stroke="#bfe6ff" '
                   f'stroke-opacity="0.55" stroke-width="1.5"/>')
    return "".join(out)


def particles():
    return "".join(f'<circle cx="{random.uniform(0, 800):.0f}" cy="{random.uniform(0, 500):.0f}" r="1.2" '
                   f'fill="#d8f0ff" fill-opacity="0.25"/>' for _ in range(40))


def floor(y=420, colour="#2a3b40"):
    return (f'<rect y="{y}" width="800" height="{500 - y}" fill="{colour}"/>'
            f'<rect y="{y}" width="800" height="6" fill="#000" fill-opacity="0.25"/>')


def rivets(x0, x1, y, step=40):
    return "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#7f9399"/>' for x in range(x0, x1, step))


def bulkhead(x, y, w=120, h=190, open_=True):
    """A ship's door: a rounded frame, open (dark) or shut."""
    inside = "#020a10" if open_ else "#4d5f63"
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="#5f7377"/>'
            f'<rect x="{x + 12}" y="{y + 12}" width="{w - 24}" height="{h - 24}" rx="26" fill="{inside}"/>'
            + rivets(x + 24, x + w - 20, y + 6, 24))


# ---- rooms ------------------------------------------------------------------

def cabin():
    window = ('<defs><radialGradient id="glow"><stop offset="0" stop-color="#e6fbff" stop-opacity="0.9"/>'
              '<stop offset="1" stop-color="#8fd3f0" stop-opacity="0"/></radialGradient></defs>'
              '<circle cx="400" cy="150" r="70" fill="#4a7f99"/><circle cx="400" cy="150" r="58" fill="#8fd3f0"/>'
              '<circle cx="400" cy="150" r="58" fill="url(#glow)"/>')
    beam = '<path d="M350 190 L450 190 L620 500 L180 500 Z" fill="#9fdcff" fill-opacity="0.10"/>'
    hatch = ('<rect x="300" y="0" width="200" height="34" fill="#4d5f63"/>'
             '<rect x="330" y="8" width="140" height="22" rx="6" fill="#6f8387"/>'
             '<rect x="388" y="0" width="24" height="40" fill="#8a6a2c"/>')
    walls = ''.join(f'<rect x="{x}" y="0" width="4" height="420" fill="#0b2a3a"/>' for x in (120, 680))
    return room(walls, window, beam, hatch, bulkhead(20, 220, 110, 200), floor(), top="#1a5470", bottom="#082231")


def corridor():
    perspective = ('<path d="M0 0 L300 160 L300 340 L0 500 Z" fill="#0f2f40"/>'
                   '<path d="M800 0 L500 160 L500 340 L800 500 Z" fill="#0f2f40"/>'
                   '<rect x="300" y="160" width="200" height="180" fill="#04131c"/>'
                   '<path d="M0 500 L300 340 L500 340 L800 500 Z" fill="#203236"/>')
    doors = (bulkhead(60, 150, 90, 230) + bulkhead(650, 150, 90, 230, open_=False)
             + '<path d="M360 340 L380 230 L420 230 L440 340" fill="none" stroke="#5f7377" stroke-width="6"/>'
             + ''.join(f'<line x1="{366 + k * 3}" y1="{330 - k * 22}" x2="{434 - k * 3}" y2="{330 - k * 22}" '
                       f'stroke="#5f7377" stroke-width="4"/>' for k in range(5)))
    return room(perspective, doors)


def galley():
    stove = ('<rect x="560" y="250" width="180" height="170" fill="#5a4636"/>'
             '<rect x="575" y="265" width="150" height="70" fill="#3b2c22"/>'
             '<circle cx="610" cy="250" r="16" fill="#2b211a"/><circle cx="690" cy="250" r="16" fill="#2b211a"/>'
             '<path d="M600 250 Q610 180 640 120 L660 120" fill="none" stroke="#8c9a9e" stroke-width="7"/>')
    shelf = ('<rect x="40" y="120" width="300" height="10" fill="#5a4636"/>'
             '<ellipse cx="90" cy="110" rx="34" ry="14" fill="#6d7f84"/><rect x="60" y="80" width="60" height="30" fill="#6d7f84"/>'
             '<ellipse cx="200" cy="114" rx="24" ry="10" fill="#7f6a4e"/><rect x="180" y="90" width="40" height="24" fill="#7f6a4e"/>')
    table = ('<rect x="250" y="330" width="280" height="20" fill="#5a4636"/>'
             '<rect x="270" y="350" width="16" height="70" fill="#5a4636"/><rect x="494" y="350" width="16" height="70" fill="#5a4636"/>')
    debris = ''.join(f'<rect x="{random.uniform(20, 760):.0f}" y="{random.uniform(425, 480):.0f}" width="{random.uniform(8, 30):.0f}" '
                     f'height="{random.uniform(4, 10):.0f}" fill="#4a3d32"/>' for _ in range(14))
    return room(shelf, stove, table, floor(), debris, bulkhead(20, 230, 90, 190))


def bridge():
    crushed = '<path d="M0 0 L800 0 L800 90 L620 150 L480 80 L330 170 L160 60 L0 140 Z" fill="#26383c"/>'
    windows = ''.join(f'<path d="M{x} 170 L{x + 110} 150 L{x + 120} 230 L{x + 10} 240 Z" fill="#2d6f8f" fill-opacity="0.6"/>'
                      for x in (170, 330, 490))
    door = ('<rect x="650" y="200" width="120" height="220" rx="8" fill="#6b5640"/>'
            '<rect x="672" y="226" width="76" height="30" rx="4" fill="#d7c08a"/>'
            '<text x="710" y="248" font-family="serif" font-size="20" font-weight="bold" fill="#3b2c22" text-anchor="middle">C</text>'
            '<circle cx="752" cy="320" r="7" fill="#c9a04a"/>')
    return room(crushed, windows, floor(430), door, '<path d="M330 500 L330 440 L470 440 L470 500" fill="#0a1a22"/>')


def captain():
    books = ''.join(f'<ellipse cx="{random.uniform(40, 760):.0f}" cy="{random.uniform(440, 480):.0f}" rx="{random.uniform(20, 50):.0f}" '
                    f'ry="8" fill="#7a7f7f" fill-opacity="0.7"/>' for _ in range(9))
    air = ('<path d="M220 0 Q400 70 580 0 Z" fill="#cfefff" fill-opacity="0.35"/>'
           '<path d="M250 6 Q400 54 550 6" fill="none" stroke="#e8fbff" stroke-opacity="0.7" stroke-width="2"/>')
    porthole = '<circle cx="120" cy="170" r="44" fill="#4a7f99"/><circle cx="120" cy="170" r="34" fill="#6fb8d8"/>'
    return room(air, porthole, floor(430, "#3a3127"), books, bulkhead(680, 230, 100, 200))


def engine():
    machines = ('<rect x="60" y="210" width="260" height="210" rx="10" fill="#5b4a3c"/>'
                '<circle cx="150" cy="300" r="60" fill="#463a30"/><circle cx="150" cy="300" r="20" fill="#2e261f"/>'
                '<rect x="240" y="150" width="40" height="70" fill="#5b4a3c"/>'
                '<path d="M260 150 Q260 80 360 80 L520 80" fill="none" stroke="#6a5747" stroke-width="22"/>'
                '<rect x="430" y="230" width="200" height="190" fill="#3e3a33"/>'
                '<rect x="445" y="245" width="170" height="160" fill="#2a2722"/>')
    rust = ''.join(f'<circle cx="{random.uniform(60, 630):.0f}" cy="{random.uniform(160, 420):.0f}" r="{random.uniform(4, 14):.0f}" '
                   f'fill="#9a4f22" fill-opacity="0.45"/>' for _ in range(22))
    murk = '<rect width="800" height="500" fill="#3a3a10" fill-opacity="0.18"/>'
    stairs = ''.join(f'<rect x="{680 + k * 8}" y="{420 - k * 40}" width="{110 - k * 8}" height="8" fill="#5f7377"/>' for k in range(6))
    return room(machines, rust, stairs, floor(420, "#2c2a22"), murk, top="#1f3d2c", bottom="#0b1a12")


def outside():
    sun = ('<defs><radialGradient id="sun" cx="0.5" cy="0"><stop offset="0" stop-color="#fffbe0"/>'
           '<stop offset="0.25" stop-color="#bfeaff" stop-opacity="0.8"/><stop offset="1" stop-color="#2a86b8" stop-opacity="0"/>'
           '</radialGradient></defs><rect width="800" height="500" fill="url(#sun)"/>')
    rays = ''.join(f'<path d="M{400 + k * 40} 0 L{300 + k * 90} 500 L{340 + k * 90} 500 Z" fill="#fff" fill-opacity="0.06"/>'
                   for k in range(-4, 5))
    ship = ('<path d="M150 470 L250 420 L600 420 L680 470 Z" fill="#0b2a36"/>'
            '<rect x="320" y="380" width="120" height="40" fill="#0b2a36"/><rect x="370" y="350" width="10" height="30" fill="#0b2a36"/>')
    diver = ('<g transform="translate(400 200)"><ellipse cx="0" cy="0" rx="14" ry="38" fill="#1b1b1b"/>'
             '<circle cx="0" cy="-48" r="14" fill="#1b1b1b"/><rect x="-6" y="-58" width="20" height="10" rx="4" fill="#ffd54f"/>'
             '<path d="M-10 36 L-22 70 M10 36 L22 70" stroke="#1b1b1b" stroke-width="8"/>'
             '<path d="M-14 -10 L-34 -40 M14 -10 L34 -40" stroke="#1b1b1b" stroke-width="7"/></g>')
    return room(sun, rays, ship, diver, bubbles(14, 360, 440), top="#3aa0d0", bottom="#0d3a52")


# ---- things (100 x 100) ---------------------------------------------------------------

def thing_svg(*parts):
    return svg(100, 100, *parts)


THINGS = {
    "torch": thing_svg('<path d="M10 70 L60 40 L70 56 L20 86 Z" fill="#ffd54f"/>',
                       '<path d="M60 40 L82 26 L94 46 L70 56 Z" fill="#e0e0e0"/>',
                       '<path d="M88 30 L100 10 L100 70 L94 46 Z" fill="#fff59d" fill-opacity="0.8"/>'),
    "thing": thing_svg('<path d="M20 90 Q10 40 50 30 Q90 40 80 90 Z" fill="#4e5d3f"/>',
                       '<circle cx="38" cy="55" r="7" fill="#fff"/><circle cx="62" cy="55" r="7" fill="#fff"/>',
                       '<circle cx="40" cy="57" r="3" fill="#000"/><circle cx="60" cy="57" r="3" fill="#000"/>'),
    "plaque": thing_svg('<rect x="8" y="10" width="84" height="80" fill="#6b5640"/>',
                        '<rect x="16" y="18" width="68" height="64" fill="#c9b27c"/>',
                        '<path d="M30 70 L50 30 L70 70 Z" fill="#8a3324"/><rect x="26" y="74" width="48" height="4" fill="#3b2c22"/>',
                        '<circle cx="82" cy="82" r="5" fill="#fff8c4"/>'),
    "key": thing_svg('<circle cx="28" cy="50" r="18" fill="none" stroke="#d4a838" stroke-width="9"/>',
                     '<path d="M46 50 L92 50 M80 50 L80 66 M68 50 L68 62" stroke="#d4a838" stroke-width="8"/>'),
    "drawer": thing_svg('<rect x="6" y="30" width="88" height="50" fill="#5a4636"/>',
                        '<rect x="12" y="20" width="76" height="22" fill="#6d5643"/><rect x="40" y="27" width="20" height="6" fill="#c9a04a"/>'),
    "knife": thing_svg('<path d="M10 60 L62 46 L66 56 L14 66 Z" fill="#cfd8dc"/>',
                       '<rect x="64" y="40" width="30" height="12" rx="4" fill="#6d4c41"/>'),
    "controls": thing_svg('<rect x="6" y="40" width="88" height="56" fill="#3e4a4e"/>',
                          '<path d="M24 40 L18 10 M50 40 L50 6 M76 40 L84 12" stroke="#7f9399" stroke-width="6"/>',
                          '<circle cx="18" cy="10" r="6" fill="#b71c1c"/><circle cx="50" cy="6" r="6" fill="#1b5e20"/><circle cx="84" cy="12" r="6" fill="#b71c1c"/>'),
    "panels": thing_svg('<rect x="4" y="16" width="92" height="68" fill="#2f3b3f"/>',
                        '<circle cx="30" cy="50" r="18" fill="#e8e2c8"/><circle cx="70" cy="50" r="18" fill="#e8e2c8"/>',
                        '<path d="M30 50 L20 40 M70 50 L80 42" stroke="#222" stroke-width="3"/>'),
    "desk": thing_svg('<rect x="4" y="30" width="92" height="14" fill="#6b4a32"/>',
                      '<rect x="8" y="44" width="30" height="50" fill="#5a3d29"/><rect x="62" y="44" width="30" height="50" fill="#5a3d29"/>',
                      '<rect x="14" y="54" width="18" height="4" fill="#c9a04a"/><rect x="68" y="54" width="18" height="4" fill="#c9a04a"/>'),
    "oxygen": thing_svg('<rect x="34" y="20" width="32" height="74" rx="14" fill="#1e88e5"/>',
                        '<rect x="44" y="8" width="12" height="14" fill="#9e9e9e"/><rect x="38" y="4" width="24" height="6" fill="#616161"/>',
                        '<text x="50" y="66" font-family="sans-serif" font-size="16" font-weight="bold" fill="#fff" text-anchor="middle">O2</text>'),
    "bottle": thing_svg('<path d="M14 40 Q14 26 30 26 L74 26 Q90 26 90 40 L90 64 Q90 78 74 78 L30 78 Q14 78 14 64 Z" '
                        'fill="#a5d6a7" fill-opacity="0.5" stroke="#e8f5e9" stroke-width="2"/>',
                        '<rect x="4" y="44" width="12" height="16" fill="#8d6e63"/>',
                        '<path d="M30 64 L70 64 L64 72 L36 72 Z" fill="#5d4037"/>'
                        '<path d="M50 36 L50 64 M50 38 L64 58 L50 58" stroke="#fff" stroke-width="2" fill="#fff"/>'),
    "welder": thing_svg('<rect x="10" y="30" width="60" height="56" rx="6" fill="#c62828"/>',
                        '<circle cx="28" cy="50" r="7" fill="#212121"/><circle cx="52" cy="50" r="7" fill="#212121"/>',
                        '<path d="M70 60 Q90 60 90 40 L96 20" fill="none" stroke="#212121" stroke-width="5"/>',
                        '<rect x="20" y="70" width="40" height="8" fill="#8e1d1d"/>'),
}

ROOMS = {"cabin": cabin, "corridor": corridor, "galley": galley, "bridge": bridge,
         "captain": captain, "engine": engine, "outside": outside}


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, draw in ROOMS.items():
        (OUT / f"{name}.svg").write_text(draw())
    for name, text in THINGS.items():
        (OUT / f"{name}.svg").write_text(text)
    print(len(ROOMS), "rooms,", len(THINGS), "things")
