# Builds the two flat illustrations for Heart Transition Hub (original artwork drawn for this site).
# Usage: python tools/make_illustrations.py assets/img/illustrations
import sys, os
OUT = sys.argv[1]
NAVY='#0b2a4a'; NAVY2='#123a63'; TEAL='#0a6f78'; TEAL2='#2a9aa3'; SOFT='#e3f2f3'; SOFT2='#cfe7e9'
CORAL='#e0685a'; WHITE='#ffffff'; LINE='#d9e1e8'

def person(x, fy, s=1.0, skin='#c98e6b', hair='#2b1d16', top=TEAL, bottom=NAVY2, style='short',
           coat=False, arm='down', face_dir=0, item=None):
    """Simple flat figure. x = center, fy = feet y."""
    def S(v): return v*s
    g=[]
    hip=fy-S(62); sh=fy-S(128); hy=fy-S(150); r=S(18)
    # long hair behind head
    if style=='long':
        g.append(f'<path d="M{x-S(20)} {hy} q0 {S(-24)} {S(20)} {S(-24)} q{S(20)} 0 {S(20)} {S(24)} v{S(34)} h{S(-40)}z" fill="{hair}"/>')
    # legs
    for dx in (-S(13), S(3)):
        g.append(f'<rect x="{x+dx}" y="{hip-S(4)}" width="{S(11)}" height="{S(64)}" rx="{S(5)}" fill="{bottom}"/>')
        g.append(f'<rect x="{x+dx-S(2)}" y="{fy-S(7)}" width="{S(17)}" height="{S(8)}" rx="{S(4)}" fill="{NAVY}"/>')
    # torso
    body = WHITE if coat else top
    g.append(f'<path d="M{x-S(24)} {sh+S(12)} q0 {S(-12)} {S(12)} {S(-12)} h{S(24)} q{S(12)} 0 {S(12)} {S(12)} v{S(62)} h{S(-48)}z" fill="{body}"/>')
    if coat:
        g.append(f'<path d="M{x-S(7)} {sh} l{S(7)} {S(16)} l{S(7)} {S(-16)}z" fill="{top}"/>')
        g.append(f'<line x1="{x}" y1="{sh+S(16)}" x2="{x}" y2="{hip+S(8)}" stroke="{LINE}" stroke-width="{S(1.5)}"/>')
        # stethoscope
        g.append(f'<path d="M{x-S(9)} {sh+S(2)} q{S(-4)} {S(26)} {S(8)} {S(30)}" fill="none" stroke="{NAVY2}" stroke-width="{S(2.2)}" stroke-linecap="round"/>')
        g.append(f'<circle cx="{x+S(0)}" cy="{sh+S(33)}" r="{S(3.5)}" fill="{NAVY2}"/>')
    # arms
    armc = WHITE if coat else top
    if arm=='down':
        for ax in (x-S(32), x+S(22)):
            g.append(f'<rect x="{ax}" y="{sh+S(2)}" width="{S(10)}" height="{S(56)}" rx="{S(5)}" fill="{armc}"/>')
            g.append(f'<circle cx="{ax+S(5)}" cy="{sh+S(60)}" r="{S(5.5)}" fill="{skin}"/>')
    elif arm=='hold':  # forearms forward holding an item at chest
        for side in (-1,1):
            ax = x + side*S(27)
            g.append(f'<path d="M{ax} {sh+S(6)} v{S(30)} q0 {S(8)} {S(-side*10)} {S(8)}" fill="none" stroke="{armc}" stroke-width="{S(10)}" stroke-linecap="round"/>')
    elif arm=='point':  # right arm raised pointing right
        g.append(f'<rect x="{x-S(32)}" y="{sh+S(2)}" width="{S(10)}" height="{S(56)}" rx="{S(5)}" fill="{armc}"/>')
        g.append(f'<circle cx="{x-S(27)}" cy="{sh+S(60)}" r="{S(5.5)}" fill="{skin}"/>')
        g.append(f'<path d="M{x+S(26)} {sh+S(8)} l{S(30)} {S(-22)}" stroke="{armc}" stroke-width="{S(10)}" stroke-linecap="round"/>')
        g.append(f'<circle cx="{x+S(60)}" cy="{sh-S(17)}" r="{S(5.5)}" fill="{skin}"/>')
    # neck + head
    g.append(f'<rect x="{x-S(5)}" y="{hy+S(12)}" width="{S(10)}" height="{S(12)}" fill="{skin}"/>')
    g.append(f'<circle cx="{x}" cy="{hy}" r="{r}" fill="{skin}"/>')
    # hair on top
    if style in ('short','long'):
        g.append(f'<path d="M{x-r-S(1)} {hy+S(2)} a{r+S(1)} {r+S(1)} 0 0 1 {2*r+S(2)} 0 q{S(-8)} {S(-10)} {S(-22)} {S(-8)} q{S(-8)} {S(4)} {S(-16)} {S(8)}z" fill="{hair}"/>')
    elif style=='bun':
        g.append(f'<circle cx="{x+S(4)}" cy="{hy-S(20)}" r="{S(8)}" fill="{hair}"/>')
        g.append(f'<path d="M{x-r-S(1)} {hy+S(1)} a{r+S(1)} {r+S(1)} 0 0 1 {2*r+S(2)} 0 q{-r} {S(-12)} {-2*r-S(2)} 0z" fill="{hair}"/>')
    elif style=='curly':
        for cx,cy in ((-12,-10),(-4,-16),(6,-15),(13,-8),(-15,0),(15,1)):
            g.append(f'<circle cx="{x+S(cx)}" cy="{hy+S(cy)}" r="{S(8)}" fill="{hair}"/>')
    # face
    fd=S(face_dir*3)
    g.append(f'<circle cx="{x-S(6)+fd}" cy="{hy+S(1)}" r="{S(1.8)}" fill="{NAVY}"/><circle cx="{x+S(6)+fd}" cy="{hy+S(1)}" r="{S(1.8)}" fill="{NAVY}"/>')
    g.append(f'<path d="M{x-S(5)+fd} {hy+S(8)} q{S(5)} {S(5)} {S(10)} 0" fill="none" stroke="{NAVY}" stroke-width="{S(1.6)}" stroke-linecap="round"/>')
    if item=='folder':
        g.append(f'<rect x="{x-S(17)}" y="{sh+S(22)}" width="{S(34)}" height="{S(26)}" rx="{S(3)}" fill="{WHITE}" stroke="{TEAL}" stroke-width="{S(2)}"/>')
        g.append(heart(x, sh+S(35), S(7), CORAL))
    return '\n'.join(g)

def heart(cx, cy, r, fill):
    return (f'<path d="M{cx} {cy+r*1.1} C{cx-r*1.9} {cy-r*0.1} {cx-r*1.2} {cy-r*1.6} {cx} {cy-r*0.6} '
            f'C{cx+r*1.2} {cy-r*1.6} {cx+r*1.9} {cy-r*0.1} {cx} {cy+r*1.1}z" fill="{fill}"/>')

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img">\n'
            f'<title>{title}</title>\n<defs><clipPath id="frame"><rect width="{w}" height="{h}" rx="14"/></clipPath></defs>\n'
            f'<g clip-path="url(#frame)">\n{body}\n</g>\n</svg>\n')

# ---------- hero: the path from children's care to adult care ----------
b=[]
b.append(f'<rect width="600" height="300" rx="14" fill="{SOFT}"/>')
b.append(f'<circle cx="520" cy="60" r="70" fill="{SOFT2}"/><circle cx="70" cy="40" r="40" fill="{SOFT2}"/>')
b.append(f'<rect x="0" y="252" width="600" height="48" fill="{SOFT2}"/>')
b.append('<path d="M0 286 h600 v2 a14 14 0 0 1 -14 12 h-572 a14 14 0 0 1 -14 -12z" fill="#bcdfe2"/>')
# children's clinic (left, small, rounded, playful roof)
b.append(f'<rect x="36" y="150" width="130" height="104" rx="6" fill="{WHITE}"/>')
b.append(f'<path d="M28 156 L101 112 L174 156z" fill="{TEAL2}"/>')
b.append(f'<circle cx="101" cy="140" r="12" fill="{WHITE}"/>' + heart(101, 141, 6, CORAL))
for wx in (52, 120):
    b.append(f'<rect x="{wx}" y="172" width="30" height="26" rx="4" fill="{SOFT2}"/>')
b.append(f'<rect x="86" y="212" width="30" height="42" rx="4" fill="{TEAL}"/>')
# adult clinic (right, taller)
b.append(f'<rect x="428" y="84" width="140" height="170" rx="6" fill="{NAVY2}"/>')
b.append(f'<rect x="428" y="84" width="140" height="14" rx="6" fill="{NAVY}"/>')
for row in range(4):
    for col in range(3):
        b.append(f'<rect x="{444+col*42}" y="{110+row*30}" width="26" height="18" rx="3" fill="#2f5d87"/>')
b.append(f'<rect x="478" y="214" width="40" height="40" rx="4" fill="{SOFT2}"/>')
b.append(f'<circle cx="498" cy="64" r="16" fill="{WHITE}"/>' + heart(498, 65, 8, CORAL))
b.append(f'<rect x="496" y="76" width="4" height="8" fill="{WHITE}"/>')
# dashed path with steps
b.append(f'<path d="M168 262 C 250 240, 340 284, 426 258" fill="none" stroke="{TEAL}" stroke-width="4" stroke-dasharray="2 14" stroke-linecap="round"/>')
# heartbeat line in the sky
b.append(f'<path d="M210 92 h50 l10 -22 l14 44 l12 -32 l8 10 h56" fill="none" stroke="{TEAL}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" opacity=".55"/>')
b.append(heart(372, 92, 9, CORAL))
# young person walking with their folder
b.append(person(300, 266, s=1.0, skin='#b97a56', hair='#2b1d16', top=TEAL, bottom=NAVY2, style='curly', arm='hold', item='folder', face_dir=1))
open(os.path.join(OUT,'hero-path.svg'),'w',encoding='utf8').write(svg(600,300,'\n'.join(b),"A young person carrying their health folder along a path from a children's clinic to an adult clinic"))

# ---------- banner: a young person and parent talking with a clinician ----------
b=[]
b.append(f'<rect width="1100" height="300" rx="14" fill="{SOFT}"/>')
b.append(f'<circle cx="140" cy="40" r="90" fill="{SOFT2}"/><circle cx="980" cy="270" r="110" fill="{SOFT2}"/>')
b.append(f'<rect x="0" y="262" width="1100" height="38" fill="{SOFT2}"/>')
b.append('<path d="M0 290 h1100 a14 14 0 0 1 -14 10 h-1072 a14 14 0 0 1 -14 -10z" fill="#bcdfe2"/>')
# board with a heart and heartbeat
b.append(f'<rect x="560" y="56" width="250" height="160" rx="10" fill="{WHITE}" stroke="{LINE}" stroke-width="2"/>')
b.append(heart(640, 132, 26, CORAL))
b.append(f'<path d="M600 134 h22 l8 -16 l10 32 l8 -24 l6 8 h20" fill="none" stroke="{WHITE}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
for i,wid in enumerate((90,70,84,56)):
    b.append(f'<rect x="700" y="{92+i*24}" width="{wid}" height="9" rx="4.5" fill="{SOFT2 if i else TEAL2}"/>')
b.append(f'<rect x="682" y="216" width="6" height="46" fill="{LINE}"/>')
# people
b.append(person(330, 270, s=1.12, skin='#f1c6a6', hair='#6b3e26', top=NAVY2, bottom='#3d5a80', style='bun', face_dir=1))
b.append(person(440, 270, s=1.0, skin='#8d5a3b', hair='#1d1410', top=TEAL, bottom=NAVY2, style='short', arm='hold', item='folder', face_dir=1))
b.append(person(880, 270, s=1.12, skin='#d9a37f', hair='#3a2a20', top=TEAL2, bottom=NAVY2, style='long', coat=True, arm='point', face_dir=-1))
# speech bubble with a question mark
b.append(f'<rect x="384" y="40" width="110" height="46" rx="18" fill="{WHITE}"/><path d="M420 84 l-6 18 l20 -18z" fill="{WHITE}"/>')
b.append(f'<text x="439" y="74" font-family="Segoe UI, Arial, sans-serif" font-size="30" font-weight="700" fill="{TEAL}" text-anchor="middle">?</text>')
open(os.path.join(OUT,'banner-team.svg'),'w',encoding='utf8').write(svg(1100,300,'\n'.join(b),'A young person and a parent asking questions while a clinician explains a heart diagram'))
print('done')
