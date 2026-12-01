# Builds the two simplified heart diagrams drawn for this site (original artwork, MIT like the rest).
#   assets/img/hearts/ebstein.svg  typical heart beside Ebstein anomaly (four-chamber view)
#   assets/img/hearts/bav.svg      typical aortic valve (3 flaps) beside a bicuspid valve (2 flaps)
# Usage: python tools/make_heart_diagrams.py assets/img/hearts
# These are schematics for patients, not anatomy references. NEEDS CLINICAL REVIEW.
import os, sys
OUT = sys.argv[1]

NAVY = '#0b2a4a'; MUTED = '#55636f'; WALL = '#efb1a8'; WALL_EDGE = '#c97a70'
BLUE = '#5b8ed6'; RED = '#d9605a'; VALVE = '#fff4d6'; VALVE_EDGE = '#8a6a1f'; RING = '#0a6f78'
FONT = 'font-family="Segoe UI, Arial, sans-serif"'


def text(x, y, s, size=15, weight=400, anchor='middle', fill=NAVY):
    return f'<text x="{x}" y="{y}" {FONT} font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'


def leader(x1, y1, x2, y2):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{NAVY}" stroke-width="1.4"/>'
            f'<circle cx="{x2}" cy="{y2}" r="3" fill="{NAVY}"/>')


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img">\n<title>{title}</title>\n'
            f'<rect width="{w}" height="{h}" fill="#ffffff"/>\n{body}\n</svg>\n')


def four_chamber(ox, tv_y):
    """Four-chamber heart. ox = left edge of the panel. tv_y = height of the tricuspid valve.
    The usual valve plane is y=200. In Ebstein anomaly the tricuspid valve sits lower (larger tv_y)."""
    g = []
    X = lambda v: ox + v
    # heart wall
    g.append(f'<path d="M{X(105)} 66 Q{X(200)} 34 {X(295)} 66 Q{X(352)} 110 {X(334)} 205 Q{X(306)} 300 {X(200)} 346 '
             f'Q{X(94)} 300 {X(66)} 205 Q{X(48)} 110 {X(105)} 66Z" fill="{WALL}" stroke="{WALL_EDGE}" stroke-width="2"/>')
    # right atrium (and, in Ebstein, the "atrialized" part of the right ventricle above the low valve): blue
    g.append(f'<path d="M{X(96)} 96 Q{X(140)} 74 {X(188)} 84 L{X(188)} {tv_y} L{X(102)} {tv_y} Q{X(84)} 150 {X(96)} 96Z" fill="{BLUE}"/>')
    # right ventricle below the tricuspid valve
    g.append(f'<path d="M{X(102)} {tv_y + 12} L{X(188)} {tv_y + 12} L{X(188)} 322 Q{X(130)} 300 {X(110)} 262 '
             f'Q{X(100)} 240 {X(102)} {tv_y + 12}Z" fill="{BLUE}" opacity="0.8"/>')
    # left atrium and left ventricle: red
    g.append(f'<path d="M{X(212)} 84 Q{X(262)} 74 {X(304)} 96 Q{X(316)} 150 {X(298)} 192 L{X(212)} 192Z" fill="{RED}"/>')
    g.append(f'<path d="M{X(212)} 208 L{X(298)} 208 Q{X(306)} 262 {X(268)} 300 Q{X(236)} 326 {X(212)} 330Z" fill="{RED}" opacity="0.85"/>')
    # tricuspid valve: two flaps across the right side at tv_y
    g.append(f'<path d="M{X(102)} {tv_y + 6} q22 14 40 6 M{X(188)} {tv_y + 6} q-22 14 -40 6" fill="none" stroke="{VALVE_EDGE}" stroke-width="5" stroke-linecap="round"/>')
    g.append(f'<path d="M{X(102)} {tv_y + 6} q22 14 40 6 M{X(188)} {tv_y + 6} q-22 14 -40 6" fill="none" stroke="{VALVE}" stroke-width="2.5" stroke-linecap="round"/>')
    # mitral valve: always at the usual height
    g.append(f'<path d="M{X(212)} 200 q22 14 40 6 M{X(298)} 200 q-22 14 -40 6" fill="none" stroke="{VALVE_EDGE}" stroke-width="5" stroke-linecap="round"/>')
    g.append(f'<path d="M{X(212)} 200 q22 14 40 6 M{X(298)} 200 q-22 14 -40 6" fill="none" stroke="{VALVE}" stroke-width="2.5" stroke-linecap="round"/>')
    # chamber labels
    g.append(text(X(142), 146, 'RA', 17, 700, fill='#ffffff'))
    g.append(text(X(150), (tv_y + 12 + 322) / 2 + 8, 'RV', 17, 700, fill='#ffffff'))
    g.append(text(X(258), 146, 'LA', 17, 700, fill='#ffffff'))
    g.append(text(X(254), 266, 'LV', 17, 700, fill='#ffffff'))
    return '\n'.join(g)


# ---------- Ebstein anomaly ----------
b = []
b.append(text(200, 26, 'Typical heart', 19, 700))
b.append(text(600, 26, 'Ebstein anomaly', 19, 700))
b.append(four_chamber(0, 200))
b.append(four_chamber(400, 262))
# leak arrow through the low valve, back up into the right atrium
b.append(f'<path d="M566 296 C 580 256, 578 214, 566 180" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round" stroke-dasharray="1 9"/>')
b.append(f'<path d="M558 190 l8 -14 l8 14" fill="none" stroke="#ffffff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
# labels
b.append(leader(18, 372, 122, 212) + text(18, 390, 'Tricuspid valve', 14, 600, 'start'))
b.append(leader(418, 372, 522, 274) + text(418, 390, 'Tricuspid valve sits lower and can leak', 14, 600, 'start'))
b.append(text(418, 410, 'The right top chamber (RA) is larger, and the right', 13, 400, 'start', MUTED))
b.append(text(418, 426, 'pumping chamber (RV) is smaller.', 13, 400, 'start', MUTED))
b.append(text(18, 410, 'RA, LA: top chambers.', 13, 400, 'start', MUTED))
b.append(text(18, 426, 'RV, LV: pumping chambers.', 13, 400, 'start', MUTED))
open(os.path.join(OUT, 'ebstein.svg'), 'w', encoding='utf8').write(svg(800, 440, '\n'.join(b),
     'Typical heart beside a heart with Ebstein anomaly'))


# ---------- Bicuspid aortic valve (seen from above) ----------
def valve(cx, cy, r, flaps):
    g = [f'<circle cx="{cx}" cy="{cy}" r="{r + 14}" fill="{WALL}" stroke="{WALL_EDGE}" stroke-width="2"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{VALVE}" stroke="{RING}" stroke-width="4"/>']
    if flaps == 3:  # three seams meeting in the middle, like a "Y"
        for ang in (90, 210, 330):
            import math
            a = math.radians(ang)
            g.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + r * math.cos(a):.1f}" y2="{cy - r * math.sin(a):.1f}" stroke="{VALVE_EDGE}" stroke-width="4" stroke-linecap="round"/>')
    else:  # one seam straight across
        g.append(f'<line x1="{cx - r}" y1="{cy}" x2="{cx + r}" y2="{cy}" stroke="{VALVE_EDGE}" stroke-width="4" stroke-linecap="round"/>')
    return '\n'.join(g)


b = []
b.append(text(200, 30, 'Typical aortic valve', 19, 700))
b.append(text(600, 30, 'Bicuspid aortic valve', 19, 700))
b.append(valve(200, 160, 84, 3))
b.append(valve(600, 160, 84, 2))
b.append(text(200, 290, '3 flaps', 17, 600))
b.append(text(600, 290, '2 flaps', 17, 600))
b.append(text(400, 326, 'Both valves are shown closed, as if looking down on them from above.', 13, 400, fill=MUTED))
open(os.path.join(OUT, 'bav.svg'), 'w', encoding='utf8').write(svg(800, 340, '\n'.join(b),
     'A typical aortic valve with three flaps beside a bicuspid aortic valve with two flaps'))
print('done')
