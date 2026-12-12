"""Rare Intelligence illustration set, v1 draft.

One landscape, six views. Every scene uses the same horizon logic, the same
palette and one round point (the full stop from the icon) as its light source.
Run: python3 brand/illustration/build.py  -> writes SVGs next to this file.
"""
import math, os, random

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 800, 1000

# Brand palette, plus two mixed tints used only inside illustrations
BLUE, DEEP, SKY, PALE = "#2A4FD6", "#1E3BA8", "#9DB4FF", "#E6ECFF"
PAPER, STONE, WHITE = "#F6F4EF", "#ECE8DF", "#FFFFFF"
MID = "#6482EA"    # Blue + Sky
HAZE = "#C2D0FF"   # Sky + Pale
LIFT = "#3D60E0"   # Blue, one step lighter
NIGHT = "#19328F"  # Blue Deep, one step deeper; the darkest tone allowed
# Complementary colours, illustration only. Blue still leads every image.
AMBER, GLOW = "#F2B544", "#FBE3AE"   # the point, and anything it lights
SAGE, FERN = "#A6CBA8", "#5E9A78"    # land and trees
LILAC = "#B7A5EE"                    # roofs, distant hills, dusk


def smooth(pts):
    """Catmull-Rom spline through pts, as SVG cubic segments."""
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d


def hill(pts, fill, opacity=1):
    d = smooth(pts) + f" L{W},{H} L0,{H} Z"
    o = f' opacity="{opacity}"' if opacity != 1 else ""
    return f'<path d="{d}" fill="{fill}"{o}/>'


def hill_y(pts, x):
    """Approximate height of a hill line at x (linear between points)."""
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        if x1 <= x <= x2:
            t = (x - x1) / (x2 - x1)
            t = t * t * (3 - 2 * t)
            return y1 + (y2 - y1) * t
    return pts[-1][1]


def point(x, y, r, fill, halo=None):
    s = ""
    if halo:
        s += f'<circle cx="{x}" cy="{y}" r="{r*2.1:.0f}" fill="{halo}" opacity=".22"/>'
        s += f'<circle cx="{x}" cy="{y}" r="{r*1.5:.0f}" fill="{halo}" opacity=".28"/>'
    return s + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>'


def cloud(x, y, w, fill, opacity=1):
    h = w * .2
    return (f'<g fill="{fill}" opacity="{opacity}">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h:.1f}" rx="{h/2:.1f}"/>'
            f'<rect x="{x+w*.22:.1f}" y="{y-h*.75:.1f}" width="{w*.5:.1f}" height="{h:.1f}" rx="{h/2:.1f}"/>'
            f'<rect x="{x-w*.18:.1f}" y="{y+h*.75:.1f}" width="{w*.62:.1f}" height="{h:.1f}" rx="{h/2:.1f}"/></g>')


def bird(x, y, s, stroke):
    return (f'<path d="M{x-s},{y} q{s/2},{-s*.7} {s},0 q{s/2},{-s*.7} {s},0" fill="none" '
            f'stroke="{stroke}" stroke-width="{max(2, s*.22):.1f}" stroke-linecap="round"/>')


def pine(x, y, h, fill, trunk=None):
    w = h * .46
    t = f'<rect x="{x-h*.035:.1f}" y="{y-h*.2:.1f}" width="{h*.07:.1f}" height="{h*.2:.1f}" fill="{trunk or fill}"/>'
    tiers = ""
    for i, (yy, ww) in enumerate([(0.15, 1), (0.42, .78), (0.66, .54)]):
        base = y - h * yy
        tiers += f'<path d="M{x-w*ww/2:.1f},{base:.1f} L{x:.1f},{base-h*.4:.1f} L{x+w*ww/2:.1f},{base:.1f} Z" fill="{fill}"/>'
    return t + tiers


def round_tree(x, y, h, fill, trunk):
    r = h * .34
    return (f'<rect x="{x-h*.04:.1f}" y="{y-h*.5:.1f}" width="{h*.08:.1f}" height="{h*.5:.1f}" fill="{trunk}"/>'
            f'<circle cx="{x}" cy="{y-h*.66:.1f}" r="{r:.1f}" fill="{fill}"/>')


def zebra(x, y, s=1.0, flip=False, body=WHITE, line=DEEP):
    """The rare disease zebra: one in every scene. (x, y) is the ground under its feet."""
    uid = f"z{int(x)}{int(y)}"
    f = -1 if flip else 1
    g = f'<g transform="translate({x},{y}) scale({f*s},{s}) translate(-50,-90)">'
    shape = ('<rect x="16" y="30" width="64" height="30" rx="14"/>'
             '<path d="M60,40 L74,6 L88,10 L82,46 Z"/>'
             '<ellipse cx="88" cy="14" rx="13" ry="8" transform="rotate(24 88 14)"/>')
    g += f'<clipPath id="{uid}">{shape}</clipPath>'
    g += f'<path d="M18,38 C8,40 8,54 9,62" fill="none" stroke="{body}" stroke-width="4" stroke-linecap="round"/><circle cx="9" cy="65" r="4.5" fill="{line}"/>'
    for lx in (23, 33, 61, 70):
        g += f'<rect x="{lx}" y="52" width="7" height="38" rx="2" fill="{body}"/><rect x="{lx}" y="84" width="7" height="6" rx="1.5" fill="{line}"/>'
        g += f'<rect x="{lx}" y="66" width="7" height="3.6" fill="{line}"/><rect x="{lx}" y="75" width="7" height="3.6" fill="{line}"/>'
    g += f'<path d="M71,9 L77,-5 L84,10 Z" fill="{body}"/>'
    g += f'<g fill="{body}">{shape}</g>'
    g += f'<g clip-path="url(#{uid})" fill="none" stroke="{line}" stroke-width="4.6" stroke-linecap="round">'
    for i, bx in enumerate((24, 34, 44, 54)):
        g += f'<path d="M{bx+4},26 Q{bx-3},44 {bx+2},64"/>'
    g += '<path d="M62,30 L76,38"/><path d="M66,20 L80,27"/><path d="M70,10 L83,17"/></g>'
    g += f'<path d="M62,34 L75,4" fill="none" stroke="{line}" stroke-width="5" stroke-linecap="round"/>'
    g += f'<ellipse cx="95.5" cy="17.5" rx="5.5" ry="5" fill="{line}"/><circle cx="85" cy="10.5" r="1.8" fill="{line}"/>'
    return g + '</g>'


def stars(n, seed, fill, ymax=520):
    rnd = random.Random(seed)
    s = ""
    for _ in range(n):
        x, y, r = rnd.uniform(30, W - 30), rnd.uniform(30, ymax), rnd.choice([2, 2, 2.6, 3.4])
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{fill}" opacity="{rnd.choice([.5,.7,.9])}"/>'
    return s


def svg(name, body, bg):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
           f'<rect width="{W}" height="{H}" fill="{bg}"/>{body}</svg>')
    open(os.path.join(OUT, f"ri-illustration-{name}.svg"), "w").write(doc)


# 1. Science: an observatory on the ridge, looking at the point ------------------
def science():
    far = [(0, 640), (140, 600), (300, 650), (470, 590), (640, 640), (800, 600)]
    mid = [(0, 760), (160, 700), (330, 640), (470, 610), (600, 660), (800, 740)]
    near = [(0, 880), (200, 840), (420, 880), (620, 830), (800, 870)]
    b = stars(46, 7, SKY)
    b += point(590, 270, 44, AMBER, halo=AMBER)
    b += hill([(0, 590), (200, 540), (380, 600), (600, 530), (800, 580)], LILAC, .55)
    b += hill(far, LIFT)
    for x, h in [(60, 44), (96, 58), (128, 40), (690, 50), (724, 64), (756, 42)]:
        b += pine(x, hill_y(far, x) + 6, h, DEEP)
    b += hill(mid, DEEP)
    # observatory at the crest
    cx, base = 450, 618
    b += f'<rect x="{cx-70}" y="{base-70}" width="140" height="80" rx="4" fill="{PALE}"/>'
    b += f'<path d="M{cx-78},{base-70} a78,78 0 0 1 156,0 Z" fill="{WHITE}"/>'
    b += f'<path d="M{cx+6},{base-146} L{cx+34},{base-139} L{cx+52},{base-72} L{cx+22},{base-72} Z" fill="{DEEP}"/>'
    b += f'<g transform="rotate(-62 {cx+34} {base-104})"><rect x="{cx+30}" y="{base-112}" width="74" height="16" rx="4" fill="{SKY}"/><rect x="{cx+96}" y="{base-115}" width="14" height="22" rx="3" fill="{WHITE}"/></g>'
    b += f'<rect x="{cx-86}" y="{base-76}" width="172" height="10" rx="5" fill="{SKY}"/>'
    b += f'<rect x="{cx-12}" y="{base-36}" width="24" height="46" rx="12" fill="{BLUE}"/>'
    for wx in (-46, 34):
        b += f'<rect x="{cx+wx}" y="{base-50}" width="14" height="18" rx="3" fill="{AMBER}"/>'
    # path down from the door
    b += f'<path d="M{cx},{base+8} C{cx-30},{base+70} {cx+90},{base+110} {cx+40},{base+190} S{cx-140},{base+300} {cx-60},{base+390}" fill="none" stroke="{MID}" stroke-width="12" stroke-linecap="round" opacity=".55"/>'
    b += hill(near, NIGHT)
    for x, h in [(70, 120), (150, 86), (680, 104), (744, 136)]:
        b += pine(x, hill_y(near, x) + 10, h, FERN, trunk=FERN)
    svg("science", b, BLUE)


# 2. Policy: a signpost where the road divides -------------------------------------
def policy():
    far = [(0, 610), (180, 560), (360, 600), (560, 540), (800, 590)]
    mid = [(0, 700), (220, 660), (420, 700), (640, 640), (800, 680)]
    near = [(0, 800), (260, 770), (520, 800), (800, 760)]
    b = point(610, 300, 50, AMBER, halo=GLOW)
    b += cloud(110, 330, 180, WHITE) + cloud(330, 450, 120, WHITE, .9) + cloud(560, 470, 100, HAZE)
    b += bird(400, 300, 13, BLUE) + bird(442, 282, 9, BLUE) + bird(368, 270, 8, BLUE)
    b += hill(far, LILAC, .6)
    b += hill(mid, SAGE)
    for x, h in [(60, 60), (110, 84), (700, 70), (748, 52)]:
        b += round_tree(x, hill_y(mid, x) + 6, h, FERN, FERN)
    b += hill(near, BLUE)
    # the road: one path rising from the foreground, dividing at the post
    b += f'<path d="M330,1000 C350,930 420,900 400,830 C392,800 398,790 400,786" fill="none" stroke="{PALE}" stroke-width="54" stroke-linecap="round"/>'
    b += f'<path d="M400,800 C380,740 250,740 120,700 C60,682 20,690 -10,676" fill="none" stroke="{PALE}" stroke-width="26" stroke-linecap="round"/>'
    b += f'<path d="M400,800 C440,730 560,720 660,690 C720,672 770,676 810,660" fill="none" stroke="{PALE}" stroke-width="26" stroke-linecap="round"/>'
    for i in range(5):
        y = 968 - i * 34
        b += f'<circle cx="{352 + i*11}" cy="{y}" r="4" fill="{SKY}"/>'
    # signpost
    px, py = 400, 790
    b += f'<rect x="{px-7}" y="{py-250}" width="14" height="254" rx="5" fill="{DEEP}"/>'
    b += f'<circle cx="{px}" cy="{py-256}" r="12" fill="{DEEP}"/>'
    b += f'<path d="M{px-8},{py-226} h-128 l-26,24 l26,24 h128 Z" fill="{WHITE}"/>'
    b += f'<path d="M{px+8},{py-160} h112 l26,24 l-26,24 h-112 Z" fill="{WHITE}"/>'
    b += f'<rect x="{px-112}" y="{py-208}" width="76" height="10" rx="5" fill="{SKY}"/>'
    b += f'<rect x="{px+30}" y="{py-142}" width="62" height="10" rx="5" fill="{SKY}"/>'
    b += f'<ellipse cx="{px}" cy="{py+4}" rx="36" ry="8" fill="{DEEP}" opacity=".35"/>'
    for x, h in [(90, 150), (700, 170), (640, 110)]:
        b += round_tree(x, 900 + (x % 7) * 6, h, DEEP, DEEP)
    svg("policy", b, PALE)


# 3. Access: a bridge that carries the road across ---------------------------------
def access():
    far = [(0, 560), (200, 520), (400, 570), (600, 510), (800, 550)]
    left = [(0, 600), (120, 596), (230, 640), (300, 760), (340, 1000)]
    b = point(600, 290, 54, AMBER, halo=GLOW)
    b += cloud(110, 330, 170, WHITE, .9) + cloud(330, 460, 120, PALE, .9)
    b += bird(380, 300, 12, WHITE) + bird(422, 282, 8, WHITE)
    b += hill(far, LILAC, .7)
    b += f'<path d="{smooth([(0,640),(200,600),(400,650),(600,600),(800,640)])} L800,1000 L0,1000 Z" fill="{SAGE}"/>'
    # river through the valley
    b += f'<path d="M430,660 C380,740 520,800 440,880 C400,930 470,970 450,1000 L250,1000 C330,950 260,900 320,850 C390,790 300,730 380,660 Z" fill="{PALE}"/>'
    b += f'<path d="M416,700 q-14,26 10,52 M390,880 q-20,28 0,60" fill="none" stroke="{WHITE}" stroke-width="6" stroke-linecap="round"/>'
    # bridge
    deck = 596
    b += f'<rect x="0" y="{deck}" width="{W}" height="26" fill="{WHITE}"/>'
    b += f'<rect x="0" y="{deck-12}" width="{W}" height="8" rx="4" fill="{DEEP}"/>'
    for x in range(20, W, 40):
        b += f'<rect x="{x}" y="{deck-12}" width="5" height="14" fill="{DEEP}"/>'
    piers = [70, 235, 400, 565, 730]
    for x in piers:
        b += f'<rect x="{x-17}" y="{deck+26}" width="34" height="420" fill="{DEEP}"/>'
    for x1, x2 in zip(piers, piers[1:]):
        r = (x2 - x1 - 34) / 2
        b += f'<path d="M{x1+17},{deck+26} h{2*r} v{r} a{r},{r} 0 0 0 {-2*r},0 Z" fill="{DEEP}"/>'
    b += f'<path d="M0,{deck+26} h53 v62 a53,62 0 0 0 -53,-62 Z" fill="{DEEP}"/><path d="M{W},{deck+26} h-53 v62 a53,62 0 0 1 53,-62 Z" fill="{DEEP}"/>'
    # a vehicle crossing
    b += f'<rect x="286" y="{deck-36}" width="62" height="24" rx="6" fill="{BLUE}"/>'
    b += f'<rect x="296" y="{deck-50}" width="34" height="18" rx="6" fill="{BLUE}"/><rect x="302" y="{deck-45}" width="22" height="9" rx="3" fill="{PALE}"/>'
    b += f'<circle cx="300" cy="{deck-12}" r="7" fill="{WHITE}"/><circle cx="334" cy="{deck-12}" r="7" fill="{WHITE}"/>'
    # banks in front of the piers
    b += f'<path d="{smooth([(0,790),(90,770),(180,800),(250,880),(270,1000)])} L0,1000 Z" fill="{FERN}"/>'
    b += f'<path d="{smooth([(800,760),(700,750),(610,800),(520,900),(500,1000)])} L800,1000 Z" fill="{FERN}"/>'
    for x, y, h in [(50, 800, 130), (730, 780, 150), (660, 800, 100)]:
        b += pine(x, y, h, DEEP)
    b += f'<path d="M560,900 l40,0 l-10,16 l-22,0 Z" fill="{WHITE}" transform="translate(-170,10)"/><path d="M408,905 v-40 l22,34 Z" fill="{WHITE}"/>'
    svg("access", b, SKY)


# 4. Community: a town gathered on the hill -----------------------------------------
def community():
    far = [(0, 600), (200, 560), (420, 600), (620, 550), (800, 590)]
    mid = [(0, 720), (180, 650), (400, 600), (620, 650), (800, 720)]
    near = [(0, 860), (250, 820), (520, 860), (800, 810)]
    b = point(620, 290, 50, AMBER, halo=GLOW)
    b += cloud(100, 320, 180, WHITE) + cloud(250, 420, 110, PALE)
    b += bird(440, 300, 12, BLUE) + bird(478, 282, 8, BLUE)
    b += hill(far, LILAC, .5)
    for x, h in [(50, 50), (90, 70), (730, 60), (770, 44)]:
        b += round_tree(x, hill_y(far, x) + 6, h, SAGE, SAGE)
    b += hill(mid, SAGE)

    def house(x, y, w, h, wall, roof, win, door=True, chimney=False):
        s = ""
        if chimney:
            s += f'<rect x="{x+w*.66:.0f}" y="{y-h-w*.42:.0f}" width="{w*.14:.0f}" height="{w*.3:.0f}" fill="{roof}"/>'
        s += f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{wall}"/>'
        s += f'<path d="M{x-w*.08:.0f},{y-h} L{x+w/2:.0f},{y-h-w*.46:.0f} L{x+w*1.08:.0f},{y-h} Z" fill="{roof}"/>'
        ww = w * .18
        cols = [0.2, 0.62] if w < 90 else [0.14, 0.41, 0.68]
        rows = max(1, int((h - 30) // 44))
        for r in range(rows):
            for c in cols:
                if door and r == rows - 1 and abs(c - cols[len(cols)//2]) < .01 and len(cols) == 3:
                    continue
                s += f'<rect x="{x+w*c:.0f}" y="{y-h+16+r*44}" width="{ww:.0f}" height="26" rx="3" fill="{win}"/>'
        if door:
            dx = x + w * (cols[len(cols)//2] if len(cols) == 3 else .4)
            s += f'<rect x="{dx:.0f}" y="{y-38}" width="{ww:.0f}" height="38" rx="{ww/2:.0f}" fill="{roof}"/>'
        return s

    # back row, then front row, sitting on the crest
    b += house(170, 668, 80, 96, WHITE, DEEP, SKY, chimney=True)
    b += house(268, 650, 110, 150, PALE, LILAC, MID)
    b += house(486, 640, 76, 80, WHITE, DEEP, SKY)
    b += house(574, 664, 96, 120, PALE, LILAC, MID, chimney=True)
    # hall with a tower in the middle
    b += f'<rect x="392" y="440" width="80" height="210" fill="{WHITE}"/><path d="M384,440 L432,372 L480,440 Z" fill="{DEEP}"/>'
    b += f'<circle cx="432" cy="486" r="18" fill="{AMBER}"/><rect x="418" y="590" width="28" height="60" rx="14" fill="{DEEP}"/>'
    b += f'<rect x="412" y="528" width="14" height="30" rx="3" fill="{SKY}"/><rect x="438" y="528" width="14" height="30" rx="3" fill="{SKY}"/>'
    b += f'<rect x="429" y="340" width="6" height="36" fill="{DEEP}"/><path d="M435,342 h30 l-9,10 l9,10 h-30 Z" fill="{BLUE}"/>'
    b += house(218, 716, 96, 84, WHITE, BLUE, AMBER, chimney=True)
    b += house(330, 706, 70, 66, PALE, DEEP, MID)
    b += house(500, 712, 104, 92, WHITE, DEEP, AMBER)
    for x, y, h in [(150, 700, 70), (650, 694, 84), (700, 712, 60), (112, 716, 54)]:
        b += round_tree(x, y, h, FERN, FERN)
    b += hill(near, BLUE)
    b += f'<path d="M432,650 C432,740 300,760 330,840 C352,900 470,900 440,1000" fill="none" stroke="{PALE}" stroke-width="22" stroke-linecap="round"/>'
    for x, h in [(70, 150), (150, 100), (690, 130), (756, 170)]:
        b += round_tree(x, hill_y(near, x) + 60, h, DEEP, DEEP)
    # people on the path
    for x, y, c in [(352, 842, WHITE), (378, 850, PALE), (300, 800, WHITE)]:
        b += f'<circle cx="{x}" cy="{y-30}" r="8" fill="{c}"/><rect x="{x-8}" y="{y-20}" width="16" height="30" rx="8" fill="{c}"/>'
    svg("community", b, PAPER)


# 5. Genomics: a tree, branch and root --------------------------------------------
def genomics():
    far = [(0, 640), (200, 600), (420, 640), (640, 590), (800, 630)]
    b = stars(30, 3, SKY, 420)
    b += point(650, 290, 46, AMBER, halo=AMBER)
    b += hill([(0, 600), (220, 550), (430, 610), (640, 540), (800, 590)], LILAC, .5)
    b += hill(far, LIFT)
    for x, h in [(60, 50), (100, 66), (690, 56), (740, 74)]:
        b += pine(x, hill_y(far, x) + 6, h, DEEP)
    ground = 700
    b += f'<path d="{smooth([(0,ground+10),(200,ground-12),(400,ground),(600,ground-14),(800,ground+6)])} L800,1000 L0,1000 Z" fill="{DEEP}"/>'
    tx = 400
    # canopy: overlapping rounds
    for cx, cy, r, c in [(tx-120, 400, 96, FERN), (tx+124, 410, 100, FERN), (tx, 330, 130, SAGE),
                         (tx-60, 440, 92, SAGE), (tx+70, 448, 88, SAGE), (tx-4, 262, 86, "#C4DDC4")]:
        b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"/>'
    # trunk and branches
    def limb(d, w, col=WHITE):
        return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    b += limb(f"M{tx},{ground} V470", 30)
    b += limb(f"M{tx},520 C{tx-20},440 {tx-90},440 {tx-120},380", 16)
    b += limb(f"M{tx},500 C{tx+30},430 {tx+100},440 {tx+130},380", 16)
    b += limb(f"M{tx},470 C{tx},400 {tx-10},340 {tx-6},270", 16)
    b += limb(f"M{tx-74},436 C{tx-110},440 {tx-150},430 {tx-176},440", 9)
    b += limb(f"M{tx-102},400 C{tx-100},360 {tx-80},340 {tx-84},310", 9)
    b += limb(f"M{tx+86},430 C{tx+120},440 {tx+160},430 {tx+186},446", 9)
    b += limb(f"M{tx+110},400 C{tx+104},360 {tx+84},350 {tx+80},318", 9)
    b += limb(f"M{tx-4},360 C{tx-40},330 {tx-60},300 {tx-66},268", 9)
    b += limb(f"M{tx-2},340 C{tx+30},310 {tx+50},290 {tx+54},250", 9)
    # fruit: many alike, one different
    fruit = [(tx-176, 440), (tx-84, 310), (tx+186, 446), (tx+80, 318), (tx-66, 268), (tx-120, 380), (tx+130, 380), (tx-6, 270)]
    for x, y in fruit:
        b += f'<circle cx="{x}" cy="{y}" r="13" fill="{WHITE}"/>'
    b += f'<circle cx="{tx+54}" cy="250" r="19" fill="{AMBER}"/>'
    # roots mirror the branches below ground
    b += limb(f"M{tx},{ground} V{ground+70}", 26, BLUE)
    b += limb(f"M{tx},{ground+50} C{tx-30},{ground+120} {tx-110},{ground+110} {tx-150},{ground+170}", 13, BLUE)
    b += limb(f"M{tx},{ground+50} C{tx+30},{ground+120} {tx+110},{ground+120} {tx+160},{ground+180}", 13, BLUE)
    b += limb(f"M{tx},{ground+70} C{tx},{ground+130} {tx-12},{ground+170} {tx-6},{ground+230}", 13, BLUE)
    b += limb(f"M{tx-90},{ground+118} C{tx-110},{ground+160} {tx-90},{ground+200} {tx-110},{ground+240}", 7, BLUE)
    b += limb(f"M{tx-128},{ground+146} C{tx-180},{ground+150} {tx-210},{ground+170} {tx-250},{ground+166}", 7, BLUE)
    b += limb(f"M{tx+100},{ground+124} C{tx+110},{ground+170} {tx+90},{ground+200} {tx+106},{ground+250}", 7, BLUE)
    b += limb(f"M{tx+140},{ground+160} C{tx+190},{ground+160} {tx+220},{ground+184} {tx+262},{ground+176}", 7, BLUE)
    b += limb(f"M{tx-8},{ground+170} C{tx-40},{ground+210} {tx-36},{ground+240} {tx-56},{ground+270}", 7, BLUE)
    for x, y in [(120, 800), (660, 860), (250, 930), (580, 780), (90, 920), (710, 950)]:
        b += f'<circle cx="{x}" cy="{y}" r="6" fill="{BLUE}" opacity=".7"/>'
    # grass and small plants on the surface
    for x in [60, 110, 250, 300, 520, 580, 700, 750]:
        y = ground - 6 + (x % 9)
        b += f'<path d="M{x},{y} q-6,-22 -14,-28 M{x},{y} q0,-26 2,-36 M{x},{y} q8,-20 16,-24" fill="none" stroke="{SKY}" stroke-width="5" stroke-linecap="round"/>'
    svg("genomics", b, BLUE)


# 6. Responsible AI: a lighthouse; the lamp is the point ---------------------------
def responsible_ai():
    lx, ly = 300, 330
    b = cloud(500, 250, 170, WHITE) + cloud(50, 360, 120, WHITE, .9)
    b += bird(600, 320, 12, BLUE) + bird(640, 300, 8, BLUE)
    # beam
    b += f'<path d="M{lx},{ly} L800,150 L800,520 Z" fill="{GLOW}" opacity=".6"/>'
    b += f'<path d="M{lx},{ly} L800,250 L800,420 Z" fill="{GLOW}"/>'
    # sea
    b += f'<rect x="0" y="640" width="{W}" height="360" fill="{SKY}"/>'
    b += f'<rect x="0" y="720" width="{W}" height="280" fill="{MID}"/>'
    b += f'<rect x="0" y="830" width="{W}" height="170" fill="{BLUE}"/>'
    for x, y, w, c in [(430, 676, 90, WHITE), (600, 700, 60, WHITE), (520, 770, 110, HAZE), (690, 800, 70, HAZE),
                       (460, 880, 120, SKY), (640, 930, 90, SKY), (360, 950, 70, SKY)]:
        b += f'<rect x="{x}" y="{y}" width="{w}" height="8" rx="4" fill="{c}"/>'
    # boat heading in
    b += f'<path d="M560,660 h110 l-18,30 h-74 Z" fill="{DEEP}"/><rect x="612" y="580" width="6" height="80" fill="{DEEP}"/>'
    b += f'<path d="M620,586 L668,650 L620,650 Z" fill="{WHITE}"/><path d="M610,600 L572,650 L610,650 Z" fill="{PALE}" stroke="{DEEP}" stroke-width="0"/>'
    # headland
    b += f'<path d="{smooth([(0,640),(120,610),(260,620),(380,650),(430,740),(470,860),(520,1000)])} L0,1000 Z" fill="{DEEP}"/>'
    b += f'<path d="{smooth([(0,760),(120,730),(240,760),(330,840),(380,1000)])} L0,1000 Z" fill="{NIGHT}"/>'
    # tower
    b += f'<path d="M{lx-34},{ly+52} L{lx+34},{ly+52} L{lx+56},622 L{lx-56},622 Z" fill="{WHITE}"/>'
    b += f'<path d="M{lx-39},{ly+118} L{lx+39},{ly+118} L{lx+45},{ly+176} L{lx-45},{ly+176} Z" fill="{BLUE}"/>'
    b += f'<rect x="{lx-9}" y="{ly+204}" width="18" height="28" rx="9" fill="{DEEP}"/><rect x="{lx-9}" y="{ly+78}" width="18" height="26" rx="9" fill="{DEEP}"/>'
    b += f'<rect x="{lx-13}" y="574" width="26" height="48" rx="13" fill="{DEEP}"/>'
    b += f'<rect x="{lx-50}" y="{ly+40}" width="100" height="14" rx="4" fill="{DEEP}"/>'
    b += f'<rect x="{lx-32}" y="{ly-34}" width="64" height="76" rx="4" fill="{PALE}" stroke="{DEEP}" stroke-width="8"/>'
    b += f'<path d="M{lx-44},{ly-34} L{lx},{ly-84} L{lx+44},{ly-34} Z" fill="{DEEP}"/><circle cx="{lx}" cy="{ly-90}" r="8" fill="{DEEP}"/>'
    b += point(lx, ly + 4, 24, AMBER)
    # keeper's cottage and trees
    b += f'<rect x="120" y="566" width="110" height="60" fill="{PALE}"/><path d="M110,566 L175,522 L240,566 Z" fill="{LILAC}"/>'
    b += f'<rect x="138" y="584" width="20" height="22" rx="3" fill="{AMBER}"/><rect x="192" y="584" width="20" height="42" rx="10" fill="{DEEP}"/>'
    for x, y, h in [(50, 640, 80), (86, 634, 56)]:
        b += pine(x, y, h, FERN)
    for x, y in [(90, 820), (200, 880), (60, 940), (260, 950)]:
        b += f'<circle cx="{x}" cy="{y}" r="7" fill="{BLUE}" opacity=".6"/>'
    svg("responsible-ai", b, PALE)


if __name__ == "__main__":
    for f in (science, policy, access, community, genomics, responsible_ai):
        f()
    print("built")
