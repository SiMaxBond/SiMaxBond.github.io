# Page projet « Pince pour bras robotique spatial » (stage Fluid Wire Robotics).
# Contenu FR/EN + graphiques SVG propres à cette page. Importé par build.py :
#   from fwr import PINCE; P.append(PINCE)
# Source : rapport de stage de Maxime Bondil (FWR, avril-août 2026).
import math as _m

# ---------------------------------------------------------------- helpers
def _fmt(v, lang, d=0):
    s = f'{v:,.{d}f}'.replace(',', ' ')
    return s.replace('.', ',') if lang == 'fr' else s.replace(' ', ',')

def _svg(w, h, label, inner):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" '
            f'xmlns="http://www.w3.org/2000/svg" font-size="13">{inner}</svg>')

def _fig(svg, cap, wide=False):
    return f'<figure class="chart{" wide" if wide else ""}">{svg}<figcaption>{cap}</figcaption></figure>'

def _legend(items, x, y):
    out = ''
    for i, (cls, txt, kind) in enumerate(items):
        yy = y + i * 20
        if kind == 'line':
            out += f'<line class="{cls}" x1="{x}" y1="{yy}" x2="{x+22}" y2="{yy}" stroke-width="3"/>'
        else:
            out += f'<rect class="{cls}" x="{x+4}" y="{yy-6}" width="12" height="12" rx="2"/>'
        out += f'<text class="lbl" x="{x+30}" y="{yy+4}">{txt}</text>'
    return out

def _axes(x0, y0, x1, y1, W, H, xl, yl):
    g = f'<line class="axis" x1="{x0}" x2="{x1}" y1="{y0}" y2="{y0}"/><line class="axis" x1="{x0}" x2="{x0}" y1="{y0}" y2="{y1}"/>'
    g += f'<text class="lbl" x="{(x0+x1)/2}" y="{H-6}" text-anchor="middle">{xl}</text>'
    g += f'<text class="lbl" transform="translate(16 {(y0+y1)/2}) rotate(-90)" text-anchor="middle">{yl}</text>'
    return g

def _arrow(x1, y1, x2, y2, cls='ink', both=False):
    """Straight arrow with a drawn head (no <marker>, so no id clash between SVGs)."""
    a = _m.atan2(y2 - y1, x2 - x1); s = 8
    def head(x, y, a):
        p1 = (x - s * _m.cos(a - .45), y - s * _m.sin(a - .45))
        p2 = (x - s * _m.cos(a + .45), y - s * _m.sin(a + .45))
        return f'<path class="{cls}" stroke="none" d="M{x:.1f},{y:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f} Z"/>'
    out = f'<line class="{cls}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke-width="2"/>' + head(x2, y2, a)
    if both: out += head(x1, y1, a + _m.pi)
    return out

def EQ(s):
    return f'<p style="text-align:center;font-family:var(--mono);font-size:.95em;margin:20px 0 22px;color:var(--ink)">{s}</p>'

def DEEP(summary, inner):
    return (f'<details class="deep" style="border:1px solid var(--line);border-radius:var(--r-sm);background:var(--surface);'
            f'padding:14px 20px;margin:4px 0 26px;font-size:.94em"><summary style="cursor:pointer;font-weight:600;color:var(--ink)">'
            f'{summary}</summary><div style="margin-top:14px">{inner}</div></details>')

# ---------------------------------------------------------------- charts
# Crank7 geometry (rapport, §4.2.2) : bielle l1 = 74 mm, xB0 = 72 mm, yE0 = 70 mm, xED = 5,8 mm
L1, XB0, YE0, XED = 74, 72, 70, 5.8

def chart_principles(lang):
    L = dict(fr=dict(a='A · Plan incliné · Slider2', b='B · Bielle · Crank7', p='piston', j='mors', r='bielle', s1='pièce centrale', fr='bâti',
                     ra='Piston 55 mm → ouverture 44 mm', rb='Piston 37 mm → ouverture 84 mm',
                     rqa='rapport constant', rqb='rapport variable',
                     lab="Animation des deux principes de transmission",
                     cap="Le piston (en bleu) monte et descend, les mors (en orange) suivent. <b>A</b> : chaque mors glisse sur un flanc incliné de la pièce centrale ; il avance toujours à la même vitesse. <b>B</b> : chaque mors est tiré par une bielle (en vert) articulée sur roulements ; il file vite en début de course puis ralentit en fin de fermeture, là où la force est la plus grande."),
             en=dict(a='A · Inclined plane · Slider2', b='B · Connecting rod · Crank7', p='piston', j='jaw', r='rod', s1='central part', fr='frame',
                     ra='Piston 55 mm → 44 mm opening', rb='Piston 37 mm → 84 mm opening',
                     rqa='constant ratio', rqb='changing ratio',
                     lab="Animation of the two transmission principles",
                     cap="The piston (blue) moves up and down, the jaws (orange) follow. <b>A</b>: each jaw slides on an inclined side of the central part; it always moves at the same speed. <b>B</b>: each jaw is pulled by a rod (green) hinged on bearings; it moves fast at first, then slows down as it closes, where the force is highest."))[lang]
    T = 0.404026  # tan 22°
    N = 48
    ts = [i / N for i in range(N + 1)]
    S = [(1 - _m.cos(2 * _m.pi * t)) / 2 for t in ts]          # 0 open -> 1 closed -> 0 open
    kt = ';'.join(f'{t:.4f}' for t in ts)
    def anim_tr(vals):
        return (f'<animateTransform attributeName="transform" type="translate" dur="5s" repeatCount="indefinite" '
                f'keyTimes="{kt}" values="{";".join(vals)}"/>')
    def anim_at(attr, vals):
        return f'<animate attributeName="{attr}" dur="5s" repeatCount="indefinite" keyTimes="{kt}" values="{";".join(f"{v:.1f}" for v in vals)}"/>'
    GY = 340; BT = 280                                     # ground, top of the piston body
    def frame(cx, rail_y):
        g = f'<line class="axis" x1="{cx-140}" x2="{cx+140}" y1="{GY}" y2="{GY}" stroke-width="2"/>'
        for x in range(cx - 134, cx + 140, 14):
            g += f'<line class="axis" x1="{x}" y1="{GY}" x2="{x-8}" y2="{GY+9}"/>'
        g += f'<rect class="soft" x="{cx-140}" y="{rail_y-3}" width="280" height="6" rx="3"/>'
        return g
    def body(cx):
        return f'<rect class="soft" x="{cx-14}" y="{BT}" width="28" height="{GY-BT}" rx="3"/>'
    # ---------------- panel A : Slider2
    cx = 170; travel = 55; RAIL = 112
    apex_c = 212; Hv = 112; b0, b1 = 160, 196; bar = 48
    g = f'<text class="lbl" x="{cx}" y="20" text-anchor="middle" font-weight="600">{L["a"]}</text>'
    g += frame(cx, RAIL)
    xf = lambda y: (apex_c - y) * T                         # face position at height y, closed
    for sg in (1, -1):
        X = lambda x: cx + sg * x
        jaw = (f'<polygon class="c2" points="{X(xf(b0)):.1f},{b0} {X(bar)},{b0} {X(bar)},{b1} {X(xf(b1)):.1f},{b1}"/>'
               f'<rect class="c2" x="{min(X(bar), X(bar+12))}" y="52" width="12" height="{b1-52}" rx="2"/>'
               f'<rect class="c2" x="{min(X(4), X(bar+12))}" y="52" width="{bar+8}" height="12" rx="2"/>'
               f'<rect fill="var(--ink)" opacity=".55" x="{min(X(bar-4), X(bar+16))}" y="{RAIL-6}" width="20" height="12" rx="2"/>')
        for yy in range(b0 + 6, b1 - 2, 8):
            jaw += f'<circle cx="{X(xf(yy)+3):.1f}" cy="{yy}" r="2.2" fill="var(--surface)"/>'
        g += f'<g>{jaw}{anim_tr([f"{sg*(1-s)*travel*T:.1f} 0" for s in S])}</g>'
    s1 = (f'<polygon class="c1" points="{cx},{apex_c} {cx-Hv*T:.1f},{apex_c-Hv} {cx+Hv*T:.1f},{apex_c-Hv}"/>'
          f'<rect class="c1" x="{cx-5}" y="{apex_c-2}" width="10" height="{GY-4-travel-apex_c+2}" rx="2"/>'
          f'<line x1="{cx}" y1="{apex_c-4}" x2="{cx}" y2="{apex_c-50}" stroke="var(--surface)" stroke-width="1.5" stroke-dasharray="3 3"/>'
          f'<path d="M{cx},{apex_c-40} A40,40 0 0 1 {cx+40*_m.sin(_m.radians(22)):.1f},{apex_c-40*_m.cos(_m.radians(22)):.1f}" fill="none" stroke="var(--surface)" stroke-width="1.5"/>'
          f'<text x="{cx+4}" y="{apex_c-54}" fill="var(--surface)" font-size="12" font-style="italic">θ = 22°</text>')
    g += f'<g>{s1}{anim_tr([f"0 {(1-s)*travel:.1f}" for s in S])}</g>'
    g += body(cx)
    g += f'<text class="lbl" x="{cx+24}" y="{GY-16}">{L["p"]}</text>'
    g += f'<text class="lbl" x="{cx+bar+42}" y="84">{L["j"]}</text>'
    # ---------------- panel B : Crank7
    cx = 510; RAIL = 130; l = 74; bx = 72; yE = 130
    gap = lambda s: 70 - 37 * s                    # vertical distance S1 -> E (mm = px)
    Ex = lambda s: bx - _m.sqrt(l ** 2 - gap(s) ** 2)
    yS1c = yE + gap(1)
    h = f'<text class="lbl" x="{cx}" y="20" text-anchor="middle" font-weight="600">{L["b"]}</text>'
    h += frame(cx, RAIL)
    for sg in (1, -1):
        ys_b = [yE + gap(s) for s in S]; xs_e = [cx + sg * Ex(s) for s in S]
        h += (f'<line class="c3" x1="{cx+sg*bx}" y1="{ys_b[0]:.1f}" x2="{xs_e[0]:.1f}" y2="{yE}" stroke-width="8" stroke-linecap="round">'
              + anim_at('y1', ys_b) + anim_at('x2', xs_e) + '</line>')
    s1 = (f'<rect class="c1" x="{cx-bx-12}" y="{yS1c-10}" width="{2*bx+24}" height="20" rx="5"/>'
          f'<rect class="c1" x="{cx-5}" y="{yS1c}" width="10" height="{GY-4-37-yS1c}" rx="2"/>')
    for sg in (1, -1):
        s1 += f'<circle cx="{cx+sg*bx}" cy="{yS1c}" r="5" fill="var(--surface)" stroke="var(--ink)" stroke-width="2"/>'
    h += f'<g>{s1}{anim_tr([f"0 {gap(s)-gap(1):.1f}" for s in S])}</g>'
    e1 = Ex(1); dE = 5.8
    for sg in (1, -1):
        X = lambda x: cx + sg * x
        jaw = (f'<rect class="c2" x="{min(X(e1-dE), X(e1+30))}" y="{yE-11}" width="{30+dE:.1f}" height="22" rx="3"/>'
               f'<rect class="c2" x="{min(X(e1-dE), X(e1-dE+12))}" y="52" width="12" height="{yE-11-52}" rx="2"/>'
               f'<circle cx="{X(e1):.1f}" cy="{yE}" r="5" fill="var(--surface)" stroke="var(--ink)" stroke-width="2"/>')
        h += f'<g>{jaw}{anim_tr([f"{sg*(Ex(s)-e1):.1f} 0" for s in S])}</g>'
    h += body(cx)
    h += f'<text class="lbl" x="{cx+24}" y="{GY-16}">{L["p"]}</text>'
    h += f'<text class="lbl" x="{cx+92}" y="{yE+30}">{L["r"]}</text>'
    h += f'<text class="lbl" x="{cx+66}" y="84">{L["j"]}</text>'
    # ---------------- readouts + legend
    r = ''
    for x, a, b in ((170, L['ra'], L['rqa']), (510, L['rb'], L['rqb'])):
        r += f'<text class="lbl" x="{x}" y="{GY+32}" text-anchor="middle">{a}</text><text class="lbl muted" x="{x}" y="{GY+50}" text-anchor="middle">{b}</text>'
    leg = [('soft', L['fr']), ('c1', L['s1'] + ' + ' + L['p']), ('c2', L['j']), ('c3', L['r'])]
    x = 120
    for cls, txt in leg:
        r += f'<rect class="{cls}" x="{x}" y="{GY+66}" width="12" height="12" rx="3"/><text class="lbl" x="{x+18}" y="{GY+76}">{txt}</text>'
        x += 30 + len(txt) * 7.4
    return _fig(_svg(680, GY + 86, L['lab'], g + h + r), L['cap'], wide=True)

def chart_stroke(lang):
    L = dict(fr=dict(x="Déplacement du piston depuis la position fermée (mm)", y="Ouverture entre les mors (mm)",
                     s2="Slider2 : droite, pente constante", c7="Crank7 : courbe, la pente varie",
                     lab="Ouverture des mors selon le déplacement du piston",
                     cap="Voilà ce que veulent dire « linéaire » et « non linéaire ». Pour Slider2, chaque millimètre de piston ouvre toujours la pince de 0,81 mm. Pour Crank7, le rapport change en route : presque nul près de la fermeture (la bielle couchée multiplie la force mais bouge peu le mors), puis de plus en plus grand. Résultat : 84,4 mm d'ouverture pour seulement 37 mm de piston."),
             en=dict(x="Piston travel from the closed position (mm)", y="Opening between the jaws (mm)",
                     s2="Slider2: straight line, constant slope", c7="Crank7: curve, the slope changes",
                     lab="Jaw opening versus piston travel",
                     cap="This is what “linear” and “non-linear” mean. For Slider2, each millimetre of piston always opens the gripper by 0.81 mm. For Crank7, the ratio changes along the way: almost zero near closing (the flat rod multiplies force but barely moves the jaw), then larger and larger. Result: 84.4 mm of opening from only 37 mm of piston."))[lang]
    W, H, x0, y0, x1, y1 = 640, 360, 70, 310, 610, 24
    X = lambda v: x0 + v / 60 * (x1 - x0)
    Y = lambda v: y0 - v / 90 * (y0 - y1)
    g = ''
    for v in range(0, 91, 15):
        g += f'<line class="grid" x1="{x0}" x2="{x1}" y1="{Y(v):.1f}" y2="{Y(v):.1f}"/><text class="lbl" x="{x0-8}" y="{Y(v)+4:.1f}" text-anchor="end">{v}</text>'
    for v in range(0, 61, 10):
        g += f'<text class="lbl" x="{X(v):.1f}" y="{y0+20}" text-anchor="middle">{v}</text>'
    g += _axes(x0, y0, x1, y1, W, H, L['x'], L['y'])
    g += f'<polyline class="c2" fill="none" stroke-width="3" points="{X(0):.1f},{Y(0):.1f} {X(55):.1f},{Y(2*55*_m.tan(_m.radians(22))):.1f}"/>'
    g += f'<circle class="c2" cx="{X(55):.1f}" cy="{Y(44.4):.1f}" r="4"/><text class="lbl" x="{X(55):.1f}" y="{Y(44.4)+22:.1f}" text-anchor="middle">44,4</text>'.replace('44,4', _fmt(44.4, lang, 1))
    pts = []
    for i in range(0, 371):
        d = i / 10
        o = 2 * (XB0 - _m.sqrt(L1 ** 2 - (YE0 - 37 + d) ** 2) - XED)
        pts.append(f'{X(d):.1f},{Y(max(o, 0)):.1f}')
    g += f'<polyline class="c1" fill="none" stroke-width="3" points="{" ".join(pts)}"/>'
    g += f'<circle class="c1" cx="{X(37):.1f}" cy="{Y(84.4):.1f}" r="4"/><text class="lbl" x="{X(37)+10:.1f}" y="{Y(84.4)+4:.1f}">{_fmt(84.4, lang, 1)}</text>'
    g += _legend([('c1', L['c7'], 'line'), ('c2', L['s2'], 'line')], x0 + 20, 40)
    return _fig(_svg(W, H, L['lab'], g), L['cap'])

def chart_force(lang):
    L = dict(fr=dict(x="Ouverture entre les mors (mm)", y="Force de serrage (N)",
                     c7="Crank7 (bielles)", s2="Slider2 (plafonnée par ses guides)",
                     pt="0,7 kN encore disponibles à 47 mm", lab="Force de serrage des deux pinces selon l'ouverture",
                     cap="Force de serrage calculée pour un piston de 2000 N. Plus Crank7 est fermée, plus la bielle se couche et plus elle multiplie l'effort : environ 2 kN sur un petit objet, encore 0,7 kN à 47 mm. Slider2 reste plafonnée à 491 N par la résistance de ses guides LMUF6, sur une course deux fois plus courte."),
             en=dict(x="Opening between the jaws (mm)", y="Clamping force (N)",
                     c7="Crank7 (connecting rods)", s2="Slider2 (capped by its guides)",
                     pt="0.7 kN still available at 47 mm", lab="Clamping force of both grippers versus opening",
                     cap="Computed clamping force for a 2000 N piston. The more Crank7 closes, the flatter the rod lies and the more it multiplies the force: about 2 kN on a small object, still 0.7 kN at 47 mm. Slider2 is capped at 491 N by the strength of its LMUF6 guides, over a stroke half as long."))[lang]
    W, H, x0, y0, x1, y1 = 640, 380, 70, 330, 610, 30
    X = lambda v: x0 + v / 90 * (x1 - x0)
    Y = lambda v: y0 - v / 2200 * (y0 - y1)
    g = ''
    for v in range(0, 2201, 500):
        g += f'<line class="grid" x1="{x0}" x2="{x1}" y1="{Y(v):.1f}" y2="{Y(v):.1f}"/><text class="lbl" x="{x0-8}" y="{Y(v)+4:.1f}" text-anchor="end">{_fmt(v, lang)}</text>'
    for v in range(0, 91, 10):
        g += f'<text class="lbl" x="{X(v):.1f}" y="{y0+20}" text-anchor="middle">{v}</text>'
    g += _axes(x0, y0, x1, y1, W, H, L['x'], L['y'])
    pts = []
    for i in range(0, 845):
        s = i / 10; u = XB0 - XED - s / 2
        pts.append(f'{X(s):.1f},{Y(1000 * u / _m.sqrt(L1 ** 2 - u ** 2)):.1f}')
    g += f'<polyline class="c1" fill="none" stroke-width="3" points="{" ".join(pts)}"/>'
    g += f'<polyline class="c2" fill="none" stroke-width="3" points="{X(0):.1f},{Y(491):.1f} {X(44.4):.1f},{Y(491):.1f}"/>'
    g += f'<circle class="c2" cx="{X(44.4):.1f}" cy="{Y(491):.1f}" r="4"/>'
    g += f'<circle class="c1" cx="{X(47):.1f}" cy="{Y(707):.1f}" r="5"/><text class="lbl" x="{X(47)+10:.1f}" y="{Y(707)-10:.1f}">{L["pt"]}</text>'
    g += _legend([('c1', L['c7'], 'line'), ('c2', L['s2'], 'line')], x0 + 250, 50)
    return _fig(_svg(W, H, L['lab'], g), L['cap'], wide=True)

def chart_bearings(lang):
    rows = [('696zz', 0.52), ('HK0509', 2.08), ('HK0609', 2.70), ('HK0810', 4.05)]
    L = dict(fr=dict(need="Besoin : 3,17 kN", lab="Capacité des roulements disponibles face à l'effort dans les bielles",
                     cap="Charge statique de base de chaque roulement en stock, comparée à l'effort dans les articulations des bielles (2644 N × 1,2 de sécurité = 3,17 kN). Seule la douille à aiguilles HK0810 passe la barre."),
             en=dict(need="Required: 3.17 kN", lab="Capacity of available bearings versus the load in the rods",
                     cap="Basic static load rating of each bearing in stock, compared with the load in the rod joints (2644 N × 1.2 safety factor = 3.17 kN). Only the HK0810 needle bearing clears the bar."))[lang]
    W, x0, x1, top, bh, gap = 640, 100, 560, 40, 26, 14
    H = top + len(rows) * (bh + gap) + 36
    X = lambda v: x0 + v / 4.5 * (x1 - x0)
    g = ''
    for v in range(0, 5):
        g += f'<line class="grid" x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{top-6}" y2="{H-32}"/><text class="lbl" x="{X(v):.1f}" y="{H-14}" text-anchor="middle">{v} kN</text>'
    for i, (n, v) in enumerate(rows):
        y = top + i * (bh + gap); c = 'c3' if v >= 3.17 else 'c2'
        g += f'<text class="lbl" x="{x0-10}" y="{y+17}" text-anchor="end">{n}</text>'
        g += f'<rect class="{c}" x="{x0}" y="{y}" width="{X(v)-x0:.1f}" height="{bh}" rx="3"/>'
        g += f'<text class="lbl" x="{X(v)+8:.1f}" y="{y+17}">{_fmt(v, lang, 2)} kN</text>'
    g += f'<line class="ink" x1="{X(3.17):.1f}" x2="{X(3.17):.1f}" y1="{top-14}" y2="{H-32}" stroke-width="2" stroke-dasharray="5 4"/>'
    g += f'<text class="lbl" x="{X(3.17)-6:.1f}" y="{top-18}" text-anchor="end">{L["need"]}</text>'
    return _fig(_svg(W, H, L['lab'], g), L['cap'])

def chart_lmax(lang):
    L = dict(fr=dict(x="Force de serrage visée (kN)", y="Hauteur max. du point d'appui (mm)",
                     goal="Mors souhaités : 80 mm", pt="72 mm à 0,7 kN", lab="Hauteur de mors admissible en fonction de la force",
                     cap="Avec le guide LH10AN (61 N·m), on peut choisir son compromis : hauteur du point d'appui = moment admissible ÷ force − 15 mm. Des mors de 72 mm restent possibles à 0,7 kN, mais à pleine force le contact doit rester à moins de 19 mm du guide."),
             en=dict(x="Target clamping force (kN)", y="Max. height of the contact point (mm)",
                     goal="Desired jaws: 80 mm", pt="72 mm at 0.7 kN", lab="Allowable jaw height versus force",
                     cap="With the LH10AN guide (61 N·m), you pick your trade-off: contact height = allowable moment ÷ force − 15 mm. 72 mm jaws are still possible at 0.7 kN, but at full force the contact must stay within 19 mm of the guide."))[lang]
    W, H, x0, y0, x1, y1 = 640, 340, 70, 290, 610, 24
    X = lambda v: x0 + (v - 0.3) / 1.7 * (x1 - x0)
    Y = lambda v: y0 - v / 200 * (y0 - y1)
    g = ''
    for v in range(0, 201, 50):
        g += f'<line class="grid" x1="{x0}" x2="{x1}" y1="{Y(v):.1f}" y2="{Y(v):.1f}"/><text class="lbl" x="{x0-8}" y="{Y(v)+4:.1f}" text-anchor="end">{v}</text>'
    for v in [0.3, 0.6, 0.9, 1.2, 1.5, 1.8, 2.0]:
        g += f'<text class="lbl" x="{X(v):.1f}" y="{y0+20}" text-anchor="middle">{_fmt(v, lang, 1)}</text>'
    g += _axes(x0, y0, x1, y1, W, H, L['x'], L['y'])
    g += f'<path class="area c1" d="M{X(0.36):.1f},{Y(0):.1f} ' + ' '.join(f'L{X(f/100):.1f},{Y(min(200, 61/(f/100) - 15)):.1f}' for f in range(36, 201, 2)) + f' L{X(2):.1f},{Y(0):.1f} Z"/>'
    pts = [f'{X(f/100):.1f},{Y(min(200, 61/(f/100) - 15)):.1f}' for f in range(36, 201, 2)]
    g += f'<polyline class="c1" fill="none" stroke-width="3" points="{" ".join(pts)}"/>'
    g += f'<line class="c4" x1="{x0}" x2="{x1}" y1="{Y(80):.1f}" y2="{Y(80):.1f}" stroke-width="2" stroke-dasharray="6 5"/><text class="lbl" x="{x1}" y="{Y(80)-8:.1f}" text-anchor="end">{L["goal"]}</text>'
    g += f'<circle class="c1" cx="{X(0.7):.1f}" cy="{Y(72):.1f}" r="5"/><text class="lbl" x="{X(0.7)+10:.1f}" y="{Y(72)+18:.1f}">{L["pt"]}</text>'
    return _fig(_svg(W, H, L['lab'], g), L['cap'])

def chart_beam(lang):
    L = dict(fr=dict(lab="Modèle de poutre utilisé pour vérifier le bridge",
                     cap="Le « bridge » ramené à son modèle le plus simple : une poutre de 144 mm posée sur deux appuis, poussée en son milieu par 2400 N (2000 N × 1,2). La déformée en pointillés est très exagérée : en réalité, le centre descend de moins d'un demi-millimètre.",
                     sec="section 6 × 15 mm", m="M max au centre"),
             en=dict(lab="Beam model used to check the bridge",
                     cap="The “bridge” reduced to its simplest model: a 144 mm beam on two supports, pushed at its centre by 2400 N (2000 N × 1.2). The dashed deflected shape is greatly exaggerated: in reality the centre moves down by less than half a millimetre.",
                     sec="6 × 15 mm section", m="max M at centre"))[lang]
    x0, x1, yb = 90, 550, 110
    g = f'<rect class="soft" x="{x0}" y="{yb-12}" width="{x1-x0}" height="24" rx="3"/>'
    for x in (x0 + 10, x1 - 10):
        g += f'<polygon class="ink" fill-opacity=".85" points="{x},{yb+12} {x-14},{yb+36} {x+14},{yb+36}"/>'
        g += f'<line class="axis" x1="{x-22}" x2="{x+22}" y1="{yb+40}" y2="{yb+40}" stroke-width="2"/>'
    g += _arrow((x0 + x1) / 2, 30, (x0 + x1) / 2, yb - 14, 'c2')
    g += f'<text class="lbl" x="{(x0+x1)/2 + 12}" y="44">F = 2400 N</text>'
    pts = ' '.join(f'{x0+10 + t*(x1-x0-20):.1f},{yb + 34 * (3*t - 4*t**3 if t <= .5 else 3*(1-t) - 4*(1-t)**3):.1f}' for t in [i / 40 for i in range(41)])
    g += f'<polyline class="c1" fill="none" stroke-width="2" stroke-dasharray="6 4" points="{pts}"/>'
    g += f'<text class="lbl" x="{(x0+x1)/2 + 10}" y="{yb+56}">δ</text>'
    g += _arrow(x0 + 10, yb + 72, x1 - 10, yb + 72, 'ink', both=True)
    g += f'<text class="lbl" x="{(x0+x1)/2}" y="{yb+92}" text-anchor="middle">L = 144 mm</text>'
    g += f'<text class="lbl muted" x="{x1+12}" y="{yb+4}">{L["sec"]}</text>'
    return _fig(_svg(680, 220, L['lab'], g), L['cap'])

def chart_fea(lang):
    rows = [('c7_bridge', 'AISI 630', 651, 1170, 'c1'), ('c7_stop_up', 'AISI 630', 553.4, 1170, 'c1'),
            ('s2_gripper', '7075-T6', 228.3, 503, 'c2'), ('c7_arm', '7075-T6', 156.3, 503, 'c1'),
            ('c7_gripper', '7075-T6', 112.3, 503, 'c1')]
    L = dict(fr=dict(lab="Contrainte maximale de chaque pièce rapportée à sa limite élastique",
                     lim="Limite élastique (100 %)", c7="Pièces de Crank7", s2="Pièce de Slider2",
                     cap="Contrainte maximale de Von Mises relevée par éléments finis, divisée par la limite élastique du matériau (503 MPa pour l'aluminium 7075-T6, 1170 MPa pour l'acier AISI 630 trempé). Aucune pièce ne dépasse 56 % : tout reste dans le domaine élastique, sans déformation permanente."),
             en=dict(lab="Maximum stress of each part relative to its yield strength",
                     lim="Yield strength (100%)", c7="Crank7 parts", s2="Slider2 part",
                     cap="Maximum Von Mises stress from the finite element analysis, divided by the material's yield strength (503 MPa for 7075-T6 aluminium, 1170 MPa for hardened AISI 630 steel). No part goes above 56%: everything stays elastic, with no permanent deformation."))[lang]
    W, x0, x1, top, bh, gap = 640, 150, 600, 64, 26, 16
    H = top + len(rows) * (bh + gap) + 40
    X = lambda p: x0 + p / 100 * (x1 - x0)
    g = ''
    for p in range(0, 101, 25):
        g += f'<line class="grid" x1="{X(p):.1f}" x2="{X(p):.1f}" y1="{top-8}" y2="{H-34}"/><text class="lbl" x="{X(p):.1f}" y="{H-16}" text-anchor="middle">{p} %</text>'
    for i, (n, mat, s, lim, c) in enumerate(rows):
        y = top + i * (bh + gap); p = s / lim * 100
        g += f'<text class="lbl" x="{x0-10}" y="{y+12}" text-anchor="end">{n}</text>'
        g += f'<text class="lbl muted" x="{x0-10}" y="{y+26}" text-anchor="end" font-size="11">{mat}</text>'
        g += f'<rect class="{c}" x="{x0}" y="{y}" width="{X(p)-x0:.1f}" height="{bh}" rx="3"/>'
        g += f'<text class="lbl" x="{X(p)+8:.1f}" y="{y+17}">{_fmt(s, lang)} / {lim} MPa · {_fmt(p, lang)} %</text>'
    g += f'<line class="axis" x1="{X(100):.1f}" x2="{X(100):.1f}" y1="{top-14}" y2="{H-34}" stroke-dasharray="4 4"/><text class="lbl" x="{X(100):.1f}" y="{top-20}" text-anchor="end">{L["lim"]}</text>'
    g += _legend([('c1', L['c7'], 'box'), ('c2', L['s2'], 'box')], x0 - 4, 14)
    return _fig(_svg(W, H, L['lab'], g), L['cap'])

# ---------------------------------------------------------------- contenu FR
FR = dict(tag='Stage · Fluid Wire Robotics, Pise', title='Pince pour bras robotique spatial',
   card="Deux architectures comparées pour une pince légère et sans frottement, du calcul statique aux éléments finis.",
   carto=[('Effort','2000 N'),('Masse','900 g'),('Durée','16 sem.')],
   eyebrow='Stage de 4e année · Fluid Wire Robotics, Pise',
   lead="Concevoir une pince légère, sans frottement et capable d'encaisser 2000 N, pour un bras robotique destiné à l'espace.",
   facts=[('Période','20 avr. – 7 août 2026'),('Rôle','Conception seul, supervisé'),('Outils','SolidWorks · FEA · statique'),('Matériaux','Al 7075-T6 · AISI 630')],
   body=[
('En bref', """<div class="tldr"><p>Pendant 16 semaines chez Fluid Wire Robotics, une start-up de Pise, j'ai conçu seul la pince d'un bras robotique destiné à l'espace. J'ai imaginé deux mécanismes, une pince à plans inclinés (<strong>Slider2</strong>) et une pince à bielles (<strong>Crank7</strong>), puis je les ai départagés étape par étape : calcul statique, choix des composants, modélisation 3D, puis simulation par éléments finis recoupée avec la théorie des poutres.</p><p>Crank7 pèse 150 g de plus, mais c'est la seule qui exploite toute la force du piston, avec deux fois plus de course. C'est elle qui est partie en fabrication.</p></div>
<div class="kpis"><div><b>2000 N</b><span>force du piston à transmettre</span></div><div><b>84,4 mm</b><span>course de Crank7, deux fois celle de Slider2</span></div><div><b>900 g</b><span>masse de la pince retenue</span></div><div><b>2,4 %</b><span>d'écart entre calcul à la main et simulation</span></div></div>
<p><strong>Le chemin suivi</strong>, en neuf étapes, du besoin à la pièce fabriquée :</p>
<ol class="steps"><li><h3>Comprendre le besoin</h3><p>Un bras sans moteur, pour l'espace.</p></li><li><h3>Écrire le cahier des charges</h3><p>Masse, frottement, encombrement, effort.</p></li><li><h3>Choisir un principe</h3><p>Plan incliné ou bielle.</p></li><li><h3>Calculer Slider2</h3><p>Plans inclinés : simple, mais bridée.</p></li><li><h3>Calculer Crank7</h3><p>Bielles : effet genouillère.</p></li><li><h3>Choisir les composants</h3><p>Roulements et guides.</p></li><li><h3>Passer en 3D</h3><p>Pièces, matériaux, assemblages.</p></li><li><h3>Simuler et vérifier</h3><p>Éléments finis contre calcul à la main.</p></li><li><h3>Décider</h3><p>Crank7 part en fabrication.</p></li></ol>"""),

("Comprendre le besoin", """<p class="kicker">Étape 1</p><p>Un robot industriel classique porte un moteur et son électronique dans chaque articulation. Fluid Wire Robotics, fondée en 2024, fait l'inverse : tous les moteurs sont regroupés dans un boîtier déporté, placé à l'abri, et le mouvement est transmis au bras par un réseau de câbles. Le bras lui-même ne contient ni moteur ni circuit électronique.</p>
<div class="note"><p><strong>Pour comprendre.</strong> Sans électronique, le bras ne craint pas les radiations, qui détruisent vite les circuits. Sans moteur, il chauffe à peine et ne fait pas d'étincelle. Il est aussi beaucoup plus fin et léger. Il peut donc travailler dans le vide spatial, en zone nucléaire ou en atmosphère explosive (ATEX), là où un robot classique tombe en panne.</p></div>
<p>L'entreprise, soutenue par des fonds européens et un partenariat avec NAAREA, est en pleine phase de recherche et développement. <strong>Ma mission</strong> : rechercher, concevoir et préparer le prototype de la pince à placer au bout de ce bras. Elle est actionnée par un piston central fourni par l'entreprise, qui pousse avec <strong>2000 N</strong> au maximum, soit à peu près le poids d'une masse de 200 kg.</p>"""),

("Traduire les contraintes en cahier des charges", """<p class="kicker">Étape 2</p><p>Le bras est prévu pour aller dans l'espace. Chaque particularité de cet environnement devient une règle de conception :</p>
<ul><li><strong>Masse minimale.</strong> Chaque gramme envoyé en orbite coûte cher. Il faut donc peu de pièces, quitte à leur donner des formes plus complexes : ce qui était hors de prix à usiner il y a quelques années ne l'est plus.</li><li><strong>Frottements minimaux.</strong> En orbite, une poussière arrachée par frottement devient un projectile pour les satellites voisins. On limite le nombre de liaisons et on préfère des roulements, qui roulent, à des surfaces qui glissent.</li><li><strong>Encombrement.</strong> Tout doit tenir dans un cylindre de 160 mm de diamètre, le moins haut possible, autour d'un piston de 140 mm de haut.</li><li><strong>Effort.</strong> Encaisser les 2000 N du piston.</li><li><strong>Mors parallèles.</strong> Les mors doivent avancer en ligne droite, pas en arc de cercle, pour ne pas chasser l'objet vers l'extérieur en se fermant. La course doit être la plus grande possible pour saisir des objets variés.</li><li><strong>Symétrie.</strong> Le mécanisme est symétrique autour du piston, lui-même aligné avec l'interface du bras (6 vis M3). Le centre de gravité reste ainsi dans l'axe, ce qui simplifie les calculs de mouvement du robot.</li></ul>
<p>Pour avancer vite, je devais aussi réutiliser les composants que l'entreprise connaît et a en stock (roulements 696zz, douilles à aiguilles HK, douilles à billes LMUF), et deux matériaux : l'aluminium 7075-T6 et l'acier inoxydable AISI 630 trempé.</p>"""),

("Choisir un principe de transmission", """<p class="kicker">Étape 3</p><p>Le problème mécanique se résume à une phrase : transformer <strong>un</strong> mouvement vertical, celui du piston, en <strong>deux</strong> mouvements horizontaux opposés, ceux des mors. Pour renvoyer un mouvement à 90°, on a classiquement trois familles de solutions :</p>
<ul><li>un <strong>plan incliné</strong> : une rampe pousse le mors sur le côté, comme une cale ;</li><li>une <strong>bielle</strong> : une tige articulée à ses deux bouts relie le piston au mors ;</li><li>un <strong>engrenage</strong> avec deux crémaillères.</li></ul>
<p>Des dents d'engrenage frottent les unes sur les autres à chaque mouvement : je les ai écartées. Il restait deux candidats, une solution « linéaire » (plan incliné) et une solution « non linéaire » (bielle).</p>""" + chart_principles('fr') + """<p>Pour les comparer équitablement, j'ai ramené chaque mécanisme à un schéma plan, en négligeant le poids des pièces (minuscule devant 2000 N) et en supposant les liaisons parfaites. Puis j'ai appliqué la même méthode aux deux : <strong>isoler</strong> chaque pièce, faire l'inventaire des forces qu'elle reçoit, et écrire qu'à l'équilibre leur somme est nulle (principe fondamental de la statique).</p>"""),

("Premier candidat : Slider2, la pince à plans inclinés", """<p class="kicker">Étape 4</p><p>Le piston pousse une pièce centrale dont les flancs sont inclinés de θ = 22° par rapport à la verticale. Chaque mors repose sur un de ces flancs par une glissière et ne peut se déplacer qu'à l'horizontale. Quand la pièce centrale monte, elle écarte les mors ; quand elle descend, des ressorts les ramènent.</p>
<p><strong>La force.</strong> Une glissière ne peut transmettre qu'un effort perpendiculaire à sa direction de glissement. En isolant la pièce centrale, puis un mors, on obtient :</p>""" + EQ('F<sub>serrage</sub> = F<sub>piston</sub> / (2 · tan θ) ≈ 1,24 × F<sub>piston</sub>') + DEEP("Le calcul détaillé", """<p><strong>Isolement de la pièce centrale S1.</strong> Elle reçoit la poussée du piston −F<sub>piston</sub>·y, la réaction de son guidage N<sub>A</sub>·x, et les deux efforts des mors, perpendiculaires aux flancs : −N<sub>B</sub>·(cos θ·x + sin θ·y) et +N<sub>B</sub>·cos θ·x − N<sub>B</sub>·sin θ·y (même intensité par symétrie).</p><p>Somme selon x : N<sub>A</sub> = 0. Somme selon y : F<sub>piston</sub> = −2·N<sub>B</sub>·sin θ, donc <strong>N<sub>B</sub> = −F<sub>piston</sub> / (2 sin θ)</strong>.</p><p><strong>Isolement d'un mors S2.</strong> Il reçoit l'effort de S1 (N<sub>B</sub>·cos θ, N<sub>B</sub>·sin θ), la réaction de sa glissière horizontale N<sub>C</sub>·y et l'effort de l'objet F<sub>serrage</sub>·x.</p><p>Somme selon x : F<sub>serrage</sub> = −N<sub>B</sub>·cos θ = F<sub>piston</sub> / (2 tan θ). Somme selon y : N<sub>C</sub> = F<sub>piston</sub> / 2.</p><p>Avec θ = 22° : 1 / (2 × tan 22°) = 1 / (2 × 0,404) ≈ <strong>1,24</strong>.</p>""") + """<p><strong>La course.</strong> Quand le piston monte de y, chaque mors s'écarte de y·tan θ. Avec 55 mm de course de piston, l'ouverture totale vaut 2 × 55 × tan 22° = <strong>44,4 mm</strong>.</p>
<div class="note"><p><strong>Pour comprendre.</strong> Un plan incliné échange de la course contre de la force, comme une cale qu'on enfonce sous une porte. Plus la pente est douce, plus la force est grande, mais moins les mors bougent. Le choix de θ est toujours un compromis entre force et ouverture, et ce compromis est le même sur toute la course.</p></div>
<p><strong>Là où ça coince.</strong> Les efforts calculés, il faut les faire passer par de vrais composants. Avec un coefficient de sécurité de 1,2, chaque flanc doit encaisser 1,6 kN et chaque glissière de mors 1,2 kN. Or les douilles à billes LMUF6 qui guident les flancs ne supportent que <strong>265 N</strong> chacune. La version longue (LMUWF6, 529 N) ne rentre pas à cet endroit. J'ai donc dû faire un compromis : garder la course, et réduire la force. Avec les LMUF6, le piston ne peut pousser qu'à 397 N, et la pince ne serre qu'à <strong>491 N</strong>, un cinquième de ce qui était disponible.</p>"""),
('FIGS', [('pince-schema-slider2.jpg','Slider2 et son schéma cinématique superposé : la pièce centrale (S1, en bleu) écarte les deux mors (S2, S3) par des glissières inclinées.'),('pince-slider2-3d.jpg','Slider2 modélisée sous SolidWorks : environ 750 g, quatre sous-ensembles.')]),

("Second candidat : Crank7, la pince à bielles", """<p class="kicker">Étape 5</p><p>Ici, les rampes sont remplacées par deux bielles. Chaque bielle est articulée sur la pièce centrale d'un côté et sur un mors de l'autre, avec de simples roulements à aiguilles. Le grand « triangle » massif de Slider2 disparaît, et il n'y a plus aucune surface qui glisse dans la transmission.</p>
<p>La contrepartie : le mécanisme est non linéaire. Changer une seule cote, par exemple la longueur de la bielle, modifie la course, la force et l'encombrement en même temps. Chaque ajustement demandait donc de tout recalculer, ce qui n'arrivait pas avec Slider2.</p>
<p><strong>La force.</strong> Une bielle articulée à ses deux extrémités, sans charge entre les deux, ne peut transmettre un effort que dans son propre axe. En projetant cet effort sur le mors, on trouve :</p>""" + EQ('F<sub>serrage</sub> = (F<sub>piston</sub> / 2) × tan θ') + """<p>Cette fois θ n'est plus fixe : c'est l'angle que fait la bielle avec la verticale. Il passe de 18,9° pince grande ouverte à 63,5° pince fermée. Comme tan θ varie de 0,34 à 2, la force de serrage varie elle aussi, de 340 N à 2000 N environ.</p>""" + DEEP("Le calcul détaillé", """<p><strong>Isolement de la pièce centrale S1.</strong> Elle reçoit la poussée du piston, le rappel des ressorts et l'effort des deux bielles, chacun d'intensité a et dirigé selon la bielle. Selon y : F<sub>piston</sub> − F<sub>ressort</sub> = −2·a·cos θ, d'où <strong>a = −(F<sub>piston</sub> − F<sub>ressort</sub>) / (2 cos θ)</strong>. Les moments s'annulent par symétrie.</p><p><strong>Isolement d'une bielle S2.</strong> Deux forces seulement, aux deux pivots : elles sont égales, opposées et alignées avec la bielle.</p><p><strong>Isolement d'un mors S3.</strong> Selon x : F<sub>serrage</sub> = a·sin θ = (F<sub>piston</sub> − F<sub>ressort</sub>)/2 × tan θ. Selon y : N<sub>C</sub> = (F<sub>piston</sub> − F<sub>ressort</sub>)/2.</p><p><strong>Géométrie.</strong> Avec une bielle de l<sub>1</sub> = 74 mm, et les cotes x<sub>B0</sub> = 72 mm et y<sub>E0</sub> = 70 mm, Pythagore donne la position du mors : x<sub>D</sub> = 72 − √(74² − (70 − y<sub>piston</sub>)²) − 5,8. Fermée (y<sub>piston</sub> = 37 mm) : x<sub>D</sub> = 0. Ouverte (y<sub>piston</sub> = 0) : x<sub>D</sub> = 42,2 mm, soit <strong>84,4 mm</strong> d'ouverture totale.</p><p><strong>Les ressorts.</strong> Quatre ressorts de traction (raideur 0,283 N/mm, longueur libre 65 mm) ramènent la pince ouverte. Leur effort vertical ne dépasse pas 52 N : dès que le piston pousse à plus de 250 N, on peut les négliger avec moins de 20 % d'erreur.</p>""") + """<div class="note"><p><strong>Pour comprendre.</strong> C'est l'effet genouillère, celui d'une pince-étau ou d'un casse-noix : plus la bielle se couche à l'horizontale, plus tan θ grandit et plus la force est démultipliée. En échange, le mors avance de moins en moins vite. La pince serre donc très fort quand elle est presque fermée, sur un petit objet, et plus doucement grande ouverte.</p></div>
<p>Les deux graphiques ci-dessous comparent les deux pinces. Le premier montre ce que veut dire « non linéaire » ; le second, ce que cela change pour la force.</p>""" + chart_stroke('fr') + chart_force('fr')),
('FIGS', [('pince-schema.jpg','Crank7 avec son schéma cinématique superposé : pièce centrale (S1), bielles (S2, S4) et mors (S3, S5).'),('pince-vue-3d.jpg','Crank7 modélisée sous SolidWorks : environ 900 g, six sous-ensembles.')]),

("Choisir les composants", """<p class="kicker">Étape 6</p><p>Un mécanisme n'est jamais plus solide que son composant le plus faible. J'ai donc calculé l'effort dans chaque liaison de Crank7 dans le pire cas : pince fermée, objet touché en un seul point au bout du mors, coefficient de sécurité de 1,2.</p>
<p><strong>Les articulations des bielles</strong> doivent encaisser 3,17 kN. Parmi les roulements disponibles, un seul suffit :</p>""" + chart_bearings('fr') + """<p><strong>Le guidage des mors</strong> est plus délicat. Il subit une force de 1,2 kN, mais surtout un <strong>moment</strong> : le mors agit comme un levier, et plus l'objet est saisi haut, plus il tord le guide. Le moment vaut la force de serrage multipliée par la hauteur du point d'appui. Pour des mors de 80 mm, il faudrait tenir 197 N·m.</p>
<div class="cmp"><table><thead><tr><th>Guide</th><th>Charge statique</th><th>Moment admissible</th><th>Hauteur de mors à pleine force</th></tr></thead><tbody><tr><th>LMUWF6</th><td>529 N</td><td>2,2 N·m</td><td>aucune</td></tr><tr><th>MXD10 C1 SL</th><td>5880 N</td><td>20,9 N·m</td><td>aucune</td></tr><tr><th>MXD10 C2 SL</th><td>5880 N</td><td>147 N·m</td><td>56 mm</td></tr><tr><th>LH10AN (retenu)</th><td>4500 N</td><td>16 à 73 N·m selon l'axe</td><td>≈ 19 mm</td></tr></tbody></table></div>
<p>Le MXD10 C2 SL était le meilleur choix : décalé de 16 mm du plan de symétrie, il crée des couples parasites (4 et 28 N·m) mais reste très en dessous de ses limites. Sauf que <strong>sa production venait de s'arrêter</strong>. Je l'ai remplacé par le LH10AN, de dimensions presque identiques mais deux fois moins résistant en moment.</p>
<p>Plutôt que de grossir toute la pince, j'ai transformé cette limite en <strong>règle d'utilisation</strong> : on choisit la force de serrage en fonction de la hauteur des mors. En limitant la force à 0,7 kN, à peu près la moitié du maximum, on peut monter des mors de 72 mm et garder cette force jusqu'à 47 mm d'ouverture. Cela laisse une vraie liberté pour dessiner des mors adaptés à chaque objet.</p>""" + chart_lmax('fr')),
('FIGS', [('pince-crank7-bielle.jpg','Une bielle de Crank7 (c7_arm) et ses deux douilles à aiguilles HK0810.'),('pince-crank7-mors.jpg',"Un mors de Crank7 : interface de mors interchangeable, butée en acier et chariot de guidage.")]),

("Passer du schéma aux pièces", """<p class="kicker">Étape 7</p><p>Un schéma cinématique dit comment les pièces bougent, pas à quoi elles ressemblent. L'étape suivante consistait à dessiner chaque pièce sous SolidWorks pour qu'elle tienne dans le cylindre de 160 mm, laisse passer le piston et accueille les composants choisis.</p>
<ul><li><strong>Slider2</strong> compte quatre sous-ensembles : la base fixée au bras (S0, avec l'interface et le corps du piston), la pièce centrale (S1) et deux mors identiques (S2, S3).</li><li><strong>Crank7</strong> en compte six : les mêmes, plus les deux bielles identiques. Les deux pinces partagent la même interface de mors, pour pouvoir échanger les doigts selon l'objet à saisir.</li></ul>
<p><strong>Le choix du matériau</strong> suit les efforts. Par défaut, les pièces sont en <strong>aluminium 7075-T6</strong> : léger, facile à usiner, et assez résistant (limite élastique 503 MPa). Les deux pièces qui concentrent le plus d'effort, le « bridge » qui porte les bielles et la butée des mors, passent en <strong>acier AISI 630 trempé</strong> (1170 MPa). On ne paye le poids de l'acier que là où il sert vraiment.</p>
<p>Tous les éléments de visserie sont standard (vis M3, circlips, joncs), toujours pour limiter le nombre de références et faciliter l'assemblage.</p>"""),
('FIGS', [('pince-crank7-base.jpg','Base de Crank7 (S0) : interface avec le bras, corps du piston et rails de guidage des mors.')]),

("Vérifier par la simulation, et vérifier la simulation", """<p class="kicker">Étape 8</p><p>Les calculs à la main reposent sur des schémas plans et des pièces infiniment rigides. Pour voir comment se comportent les vraies formes, j'ai lancé une analyse par éléments finis sur les deux pinces, sous la force maximale du piston multipliée par le coefficient de sécurité. Le logiciel découpe chaque pièce en milliers de petits éléments et calcule l'équilibre de chacun. Il produit deux cartes :</p>
<ul><li>la <strong>carte des contraintes de Von Mises</strong>, une sorte de radiographie des efforts internes : en bleu la matière travaille peu (on pourrait l'alléger), en rouge elle approche de sa limite ;</li><li>la <strong>carte des déplacements</strong>, qui montre où la pièce bouge le plus et si cela peut gêner le mouvement ou la précision.</li></ul>
<p>La simulation a fait ressortir une pièce critique sur Slider2 (<code>s2_gripper</code>) et quatre sur Crank7, dont une à surveiller de près : le <code>c7_bridge</code>.</p>
<p><strong>Ne pas croire la simulation sur parole.</strong> Une simulation mal paramétrée donne de jolies couleurs et de faux résultats. J'ai donc recalculé à la main le bridge, en le modélisant comme une poutre posée sur deux appuis et chargée en son centre (théorie d'Euler-Bernoulli) :</p>""" + chart_beam('fr') + """<ul><li>moment quadratique de la section : I = b·h³ / 12 = 0,006 × 0,015³ / 12 = 1,69 × 10⁻⁹ m⁴</li><li>moment fléchissant maximal, au centre : M = F·L / 4 = 2400 × 0,144 / 4 = 86,4 N·m</li><li>contrainte maximale, sur les fibres extérieures : σ = M·(h/2) / I = <strong>384 MPa</strong></li><li>flèche au centre : δ = F·L³ / (48·E·I) = <strong>0,449 mm</strong></li></ul>
<div class="kpis"><div><b>0,449 mm</b><span>flèche calculée à la main</span></div><div><b>0,4385 mm</b><span>flèche donnée par la simulation</span></div><div><b>2,4 %</b><span>d'écart : le modèle est fiable</span></div></div>
<p>Les deux méthodes concordent. La contrainte moyenne autour des guides correspond aussi aux 384 MPa calculés. La simulation montre en plus ce que le calcul à la main ne voit pas : un pic local de 651 MPa près d'un chanfrein. Il reste loin des 1170 MPa de l'acier : le bridge travaille à un peu plus de la moitié de sa capacité.</p>"""),
('FIGS', [('pince-fea-bridge-contraintes.jpg','Bridge de Crank7 : contraintes de Von Mises sous 2400 N.'),('pince-fea-bridge-deplacement.jpg','Bridge de Crank7 : déplacements, 0,44 mm au centre, comme prévu par le calcul de poutre.')]),
('', """<p><strong>Toutes les pièces passées au crible.</strong> Pour chaque pièce critique, j'ai comparé la contrainte maximale à la limite élastique de son matériau :</p>""" + chart_fea('fr') + """<ul><li><code>c7_arm</code>, la bielle : 156 MPa et 0,36 mm de déplacement. Elle travaille au tiers de sa capacité et transmet l'effort sans perte.</li><li><code>c7_stop_up</code>, la butée : 553 MPa, mais en acier trempé, avec un coefficient de sécurité supérieur à 2 et une déformation quasi nulle (0,035 mm). Le choix de l'acier est justifié ici.</li><li><code>c7_gripper</code>, en bout de chaîne : 112 MPa et 0,012 mm. Les efforts y sont déjà largement dissipés.</li></ul>
<p><strong>Le vrai point faible est ailleurs.</strong> La pièce <code>s2_gripper</code> de Slider2 n'est chargée qu'à 45 % de sa limite, mais elle se déforme de <strong>2,59 mm</strong>. C'est une déformation élastique, qui disparaît quand on relâche, mais sur une pince c'est assez pour fausser la prise, accentuer l'arc-boutement dans les glissières et coincer le mécanisme. Les pièces de Crank7, elles, se déforment toutes de moins d'un demi-millimètre.</p>
<div class="note"><p><strong>Pour comprendre.</strong> Une pièce peut être assez <em>résistante</em> (elle ne casse pas et ne se déforme pas définitivement) sans être assez <em>rigide</em> (elle plie trop pendant l'effort). Pour un mécanisme de précision, la rigidité compte autant que la résistance.</p></div>"""),
('FIGS', [('pince-fea-s2-deplacement.jpg','Pièce s2_gripper de Slider2 : déplacement maximal de 2,59 mm en bout de mors.'),('pince-elements-finis.jpg','Coupe de Crank7 sous la charge maximale : contrainte de Von Mises, maximum 458 MPa sur cette vue.')]),

('Comparer et décider', 'CMP'),

('Conclusion', """<p class="kicker">Étape 9</p><div class="conclusion"><p>Les deux pinces respectent l'encombrement. Mais Slider2 est bridée par ses guides, qui ne laissent passer qu'un cinquième de la force du piston, et sa pièce de mors est trop souple. <strong>Crank7</strong>, plus lourde de 150 g et plus délicate à dimensionner, exploite toute la force du piston, offre deux fois plus de course et reste rigide. C'est la solution retenue.</p><p>Les plans PDF, les fichiers STEP et les mises en plan SolidWorks ont été envoyés à l'usine, et tous les composants commandés. Les essais du prototype, après mon départ, ne qualifieront pas encore la pince pour le vol spatial : ils doivent confirmer que cette architecture est la bonne direction.</p><p><strong>Ce que j'en retiens :</strong></p><ul><li>toujours recouper une simulation par un calcul simple, qui dit l'ordre de grandeur à attendre ;</li><li>regarder la rigidité autant que la résistance ;</li><li>vérifier tôt la disponibilité des composants, car une rupture de stock peut remettre en cause tout un dimensionnement ;</li><li>quand une limite est imposée, la transformer en règle d'utilisation claire plutôt que de surdimensionner tout le système.</li></ul></div>"""),
('FIGS', [('pince-pieces-usinees.jpg','Les pièces de la pince, usinées et livrées par l\'usine.')])],
   cmp=(['', 'Pince linéaire · Slider2', 'Pince non linéaire · Crank7'],
        [('Principe','Glissières et plans inclinés','Deux pivots reliés par une bielle'),('Masse','750 g','900 g'),('Sous-ensembles','4','6'),('Course des mors','44,4 mm','84,4 mm'),('Force de serrage','491 N max., bridée par les LMUF6','De 340 N (ouverte) à ≈ 2 kN (fermée)'),('Composant limitant','Douilles LMUF6 (265 N)','Moment du guide LH10AN'),('Déformation max. (FEA)','2,59 mm, risque de blocage','0,44 mm sur le bridge'),('Conception','Simple, réglages indépendants','Tout est couplé : une cote change les autres')]),
   skills=['Conception mécanique','Statique','Cinématique','Dimensionnement','Éléments finis','Théorie des poutres','Choix de composants','SolidWorks','Spatial'])

# ---------------------------------------------------------------- content EN
EN = dict(tag='Internship · Fluid Wire Robotics, Pisa', title='Gripper for a space robotic arm',
   card="Two architectures compared for a light, low-friction gripper, from static analysis to finite elements.",
   carto=[('Force','2000 N'),('Mass','900 g'),('Length','16 wks')],
   eyebrow='4th-year internship · Fluid Wire Robotics, Pisa',
   lead="Design a light, low-friction gripper able to withstand 2000 N, for a robotic arm meant for space.",
   facts=[('Dates','Apr 20 – Aug 7, 2026'),('Role','Sole designer, supervised'),('Tools','SolidWorks · FEA · statics'),('Materials','Al 7075-T6 · AISI 630')],
   body=[
('In short', """<div class="tldr"><p>During 16 weeks at Fluid Wire Robotics, a start-up in Pisa, I designed on my own the gripper of a robotic arm meant for space. I came up with two mechanisms, an inclined-plane gripper (<strong>Slider2</strong>) and a connecting-rod gripper (<strong>Crank7</strong>), then compared them step by step: static analysis, component selection, 3D modelling, then finite element simulation cross-checked with beam theory.</p><p>Crank7 weighs 150 g more, but it is the only one that uses the full force of the piston, with twice the stroke. It is the one that went to manufacturing.</p></div>
<div class="kpis"><div><b>2000 N</b><span>piston force to transmit</span></div><div><b>84.4 mm</b><span>Crank7 stroke, twice Slider2's</span></div><div><b>900 g</b><span>mass of the chosen gripper</span></div><div><b>2.4%</b><span>gap between hand calculation and simulation</span></div></div>
<p><strong>The path</strong>, in nine steps, from the need to the manufactured part:</p>
<ol class="steps"><li><h3>Understand the need</h3><p>A motorless arm, for space.</p></li><li><h3>Write the requirements</h3><p>Mass, friction, envelope, force.</p></li><li><h3>Pick a principle</h3><p>Inclined plane or connecting rod.</p></li><li><h3>Compute Slider2</h3><p>Inclined planes: simple, but capped.</p></li><li><h3>Compute Crank7</h3><p>Connecting rods: toggle effect.</p></li><li><h3>Select the components</h3><p>Bearings and guides.</p></li><li><h3>Move to 3D</h3><p>Parts, materials, assemblies.</p></li><li><h3>Simulate and check</h3><p>Finite elements against hand calculation.</p></li><li><h3>Decide</h3><p>Crank7 goes to manufacturing.</p></li></ol>"""),

("Understanding the need", """<p class="kicker">Step 1</p><p>A conventional industrial robot carries a motor and its electronics in every joint. Fluid Wire Robotics, founded in 2024, does the opposite: all motors sit in a remote box kept somewhere safe, and motion reaches the arm through a network of cables. The arm itself has no motor and no electronics.</p>
<div class="note"><p><strong>Why it matters.</strong> With no electronics, the arm doesn't fear radiation, which quickly destroys circuits. With no motors, it barely heats up and makes no sparks. It is also much slimmer and lighter. It can work in the vacuum of space, in nuclear areas or explosive atmospheres (ATEX), where a conventional robot fails.</p></div>
<p>The company, backed by European funding and a partnership with NAAREA, is in its research and development phase. <strong>My task</strong>: research, design and prepare the prototype of the gripper for the end of this arm. It is driven by a central piston supplied by the company, pushing with up to <strong>2000 N</strong>, roughly the weight of a 200 kg mass.</p>"""),

("Turning constraints into requirements", """<p class="kicker">Step 2</p><p>The arm is meant for space. Each feature of that environment becomes a design rule:</p>
<ul><li><strong>Minimum mass.</strong> Every gram sent to orbit is expensive. So: few parts, even if their shapes get more complex. What was too costly to machine a few years ago no longer is.</li><li><strong>Minimum friction.</strong> In orbit, a speck of dust torn off by friction becomes a projectile for nearby satellites. Keep joints few, and prefer bearings, which roll, over surfaces that slide.</li><li><strong>Envelope.</strong> Everything must fit in a 160 mm diameter cylinder, as short as possible, around a 140 mm tall piston.</li><li><strong>Force.</strong> Withstand the piston's 2000 N.</li><li><strong>Parallel jaws.</strong> The jaws must move in a straight line, not an arc, so they don't push the object outwards as they close. The stroke must be as large as possible to grasp varied objects.</li><li><strong>Symmetry.</strong> The mechanism is symmetric around the piston, itself aligned with the arm interface (6 M3 screws). The centre of mass stays on the axis, which simplifies the robot's motion calculations.</li></ul>
<p>To move fast, I also had to reuse parts the company knows and keeps in stock (696zz bearings, HK needle bearings, LMUF linear bushings) and two materials: 7075-T6 aluminium and hardened AISI 630 stainless steel.</p>"""),

("Choosing a transmission principle", """<p class="kicker">Step 3</p><p>The mechanical problem fits in one sentence: turn <strong>one</strong> vertical motion, the piston's, into <strong>two</strong> opposite horizontal motions, the jaws'. To turn motion through 90°, there are three classic families of solutions:</p>
<ul><li>an <strong>inclined plane</strong>: a ramp pushes the jaw sideways, like a wedge;</li><li>a <strong>connecting rod</strong>: a rod hinged at both ends links the piston to the jaw;</li><li>a <strong>gear</strong> with two racks.</li></ul>
<p>Gear teeth rub against each other on every move, so I ruled them out. That left two candidates, a “linear” solution (inclined plane) and a “non-linear” one (connecting rod).</p>""" + chart_principles('en') + """<p>To compare them fairly, I reduced each mechanism to a planar diagram, neglecting part weight (tiny next to 2000 N) and assuming perfect joints. Then I applied the same method to both: <strong>isolate</strong> each part, list the forces acting on it, and write that at equilibrium they sum to zero (the fundamental principle of statics).</p>"""),

("First candidate: Slider2, the inclined-plane gripper", """<p class="kicker">Step 4</p><p>The piston pushes a central part whose sides are inclined at θ = 22° from vertical. Each jaw rests on one of these sides through a slide and can only move horizontally. When the central part rises, it spreads the jaws; when it goes down, springs bring them back.</p>
<p><strong>The force.</strong> A slide can only carry a force perpendicular to its sliding direction. Isolating the central part, then one jaw, gives:</p>""" + EQ('F<sub>clamp</sub> = F<sub>piston</sub> / (2 · tan θ) ≈ 1.24 × F<sub>piston</sub>') + DEEP("The detailed calculation", """<p><strong>Isolating the central part S1.</strong> It receives the piston thrust −F<sub>piston</sub>·y, the reaction of its guide N<sub>A</sub>·x, and the two forces from the jaws, perpendicular to the sides: −N<sub>B</sub>·(cos θ·x + sin θ·y) and +N<sub>B</sub>·cos θ·x − N<sub>B</sub>·sin θ·y (same magnitude by symmetry).</p><p>Sum along x: N<sub>A</sub> = 0. Sum along y: F<sub>piston</sub> = −2·N<sub>B</sub>·sin θ, so <strong>N<sub>B</sub> = −F<sub>piston</sub> / (2 sin θ)</strong>.</p><p><strong>Isolating a jaw S2.</strong> It receives the force from S1 (N<sub>B</sub>·cos θ, N<sub>B</sub>·sin θ), the reaction of its horizontal slide N<sub>C</sub>·y and the force from the object F<sub>clamp</sub>·x.</p><p>Sum along x: F<sub>clamp</sub> = −N<sub>B</sub>·cos θ = F<sub>piston</sub> / (2 tan θ). Sum along y: N<sub>C</sub> = F<sub>piston</sub> / 2.</p><p>With θ = 22°: 1 / (2 × tan 22°) = 1 / (2 × 0.404) ≈ <strong>1.24</strong>.</p>""") + """<p><strong>The stroke.</strong> When the piston rises by y, each jaw moves out by y·tan θ. With 55 mm of piston travel, the total opening is 2 × 55 × tan 22° = <strong>44.4 mm</strong>.</p>
<div class="note"><p><strong>Why it matters.</strong> An inclined plane trades stroke for force, like a wedge pushed under a door. The gentler the slope, the higher the force, but the less the jaws move. Choosing θ is always a compromise between force and opening, and that compromise is the same over the whole stroke.</p></div>
<p><strong>Where it breaks down.</strong> Once the forces are known, they must go through real components. With a 1.2 safety factor, each side must carry 1.6 kN and each jaw slide 1.2 kN. But the LMUF6 linear bushings guiding the sides are rated at only <strong>265 N</strong> each. The long version (LMUWF6, 529 N) doesn't fit at that spot. So I had to compromise: keep the stroke, reduce the force. With LMUF6, the piston can only push 397 N, and the gripper only clamps at <strong>491 N</strong>, a fifth of what was available.</p>"""),
('FIGS', [('pince-schema-slider2.jpg','Slider2 with its kinematic diagram overlaid: the central part (S1, blue) spreads both jaws (S2, S3) through inclined slides.'),('pince-slider2-3d.jpg','Slider2 modelled in SolidWorks: about 750 g, four sub-assemblies.')]),

("Second candidate: Crank7, the connecting-rod gripper", """<p class="kicker">Step 5</p><p>Here the ramps are replaced by two connecting rods. Each rod is hinged to the central part at one end and to a jaw at the other, with simple needle bearings. Slider2's large, heavy “triangle” is gone, and nothing slides anywhere in the transmission.</p>
<p>The catch: the mechanism is non-linear. Changing a single dimension, say the rod length, changes the stroke, the force and the envelope all at once. Every adjustment meant recomputing everything, which never happened with Slider2.</p>
<p><strong>The force.</strong> A rod hinged at both ends, with no load in between, can only carry a force along its own axis. Projecting that force onto the jaw gives:</p>""" + EQ('F<sub>clamp</sub> = (F<sub>piston</sub> / 2) × tan θ') + """<p>This time θ is not fixed: it is the angle between the rod and the vertical. It goes from 18.9° fully open to 63.5° closed. As tan θ ranges from 0.34 to 2, the clamping force ranges too, from about 340 N to 2000 N.</p>""" + DEEP("The detailed calculation", """<p><strong>Isolating the central part S1.</strong> It receives the piston thrust, the spring return force and the force of both rods, each of magnitude a and directed along the rod. Along y: F<sub>piston</sub> − F<sub>spring</sub> = −2·a·cos θ, hence <strong>a = −(F<sub>piston</sub> − F<sub>spring</sub>) / (2 cos θ)</strong>. Moments cancel by symmetry.</p><p><strong>Isolating a rod S2.</strong> Only two forces, at the two pivots: they are equal, opposite and aligned with the rod.</p><p><strong>Isolating a jaw S3.</strong> Along x: F<sub>clamp</sub> = a·sin θ = (F<sub>piston</sub> − F<sub>spring</sub>)/2 × tan θ. Along y: N<sub>C</sub> = (F<sub>piston</sub> − F<sub>spring</sub>)/2.</p><p><strong>Geometry.</strong> With a rod of l<sub>1</sub> = 74 mm and the dimensions x<sub>B0</sub> = 72 mm and y<sub>E0</sub> = 70 mm, Pythagoras gives the jaw position: x<sub>D</sub> = 72 − √(74² − (70 − y<sub>piston</sub>)²) − 5.8. Closed (y<sub>piston</sub> = 37 mm): x<sub>D</sub> = 0. Open (y<sub>piston</sub> = 0): x<sub>D</sub> = 42.2 mm, so <strong>84.4 mm</strong> of total opening.</p><p><strong>The springs.</strong> Four tension springs (stiffness 0.283 N/mm, free length 65 mm) pull the gripper back open. Their vertical force never exceeds 52 N: once the piston pushes more than 250 N, they can be neglected with less than 20% error.</p>""") + """<div class="note"><p><strong>Why it matters.</strong> This is the toggle effect, as in locking pliers or a nutcracker: the flatter the rod lies, the larger tan θ and the more the force is multiplied. In exchange, the jaw moves forward more and more slowly. The gripper clamps very hard when almost closed on a small object, and more gently when wide open.</p></div>
<p>The two charts below compare both grippers. The first shows what “non-linear” means; the second, what it changes for the force.</p>""" + chart_stroke('en') + chart_force('en')),
('FIGS', [('pince-schema.jpg','Crank7 with its kinematic diagram overlaid: central part (S1), rods (S2, S4) and jaws (S3, S5).'),('pince-vue-3d.jpg','Crank7 modelled in SolidWorks: about 900 g, six sub-assemblies.')]),

("Selecting the components", """<p class="kicker">Step 6</p><p>A mechanism is only as strong as its weakest component. So I computed the load in every joint of Crank7 in the worst case: gripper closed, object touched at a single point at the tip of the jaw, safety factor of 1.2.</p>
<p><strong>The rod joints</strong> must carry 3.17 kN. Of the bearings available, only one is enough:</p>""" + chart_bearings('en') + """<p><strong>The jaw guides</strong> are trickier. They take a 1.2 kN force, but above all a <strong>moment</strong>: the jaw acts as a lever, and the higher the object is gripped, the more it twists the guide. The moment equals the clamping force times the height of the contact point. For 80 mm jaws, the guide would need to hold 197 N·m.</p>
<div class="cmp"><table><thead><tr><th>Guide</th><th>Static load</th><th>Allowable moment</th><th>Jaw height at full force</th></tr></thead><tbody><tr><th>LMUWF6</th><td>529 N</td><td>2.2 N·m</td><td>none</td></tr><tr><th>MXD10 C1 SL</th><td>5880 N</td><td>20.9 N·m</td><td>none</td></tr><tr><th>MXD10 C2 SL</th><td>5880 N</td><td>147 N·m</td><td>56 mm</td></tr><tr><th>LH10AN (chosen)</th><td>4500 N</td><td>16 to 73 N·m by axis</td><td>≈ 19 mm</td></tr></tbody></table></div>
<p>The MXD10 C2 SL was the best choice: offset 16 mm from the symmetry plane, it creates parasitic torques (4 and 28 N·m) but stays well within its limits. Except that <strong>it had just gone out of production</strong>. I replaced it with the LH10AN, almost the same size but half as strong in moment.</p>
<p>Rather than enlarging the whole gripper, I turned that limit into a <strong>usage rule</strong>: the clamping force is chosen according to the jaw height. Capping the force at 0.7 kN, about half the maximum, allows 72 mm jaws and keeps that force up to a 47 mm opening. That leaves real freedom to design jaws suited to each object.</p>""" + chart_lmax('en')),
('FIGS', [('pince-crank7-bielle.jpg','A Crank7 rod (c7_arm) with its two HK0810 needle bearings.'),('pince-crank7-mors.jpg','A Crank7 jaw: interchangeable jaw interface, steel stop and guide carriage.')]),

("From diagram to parts", """<p class="kicker">Step 7</p><p>A kinematic diagram says how parts move, not what they look like. The next step was to draw each part in SolidWorks so that it fits in the 160 mm cylinder, clears the piston and holds the chosen components.</p>
<ul><li><strong>Slider2</strong> has four sub-assemblies: the base fixed to the arm (S0, with the interface and the piston body), the central part (S1) and two identical jaws (S2, S3).</li><li><strong>Crank7</strong> has six: the same ones, plus the two identical rods. Both grippers share the same jaw interface, so fingers can be swapped for each object.</li></ul>
<p><strong>Material choice</strong> follows the loads. By default, parts are made of <strong>7075-T6 aluminium</strong>: light, easy to machine and strong enough (503 MPa yield strength). The two parts that concentrate the most load, the “bridge” carrying the rods and the jaw stop, are made of <strong>hardened AISI 630 steel</strong> (1170 MPa). You only pay for the weight of steel where it really helps.</p>
<p>All fasteners are standard (M3 screws, circlips, retaining rings), again to keep part references few and assembly easy.</p>"""),
('FIGS', [('pince-crank7-base.jpg','Crank7 base (S0): arm interface, piston body and jaw guide rails.')]),

("Checking with simulation, and checking the simulation", """<p class="kicker">Step 8</p><p>Hand calculations rely on planar diagrams and infinitely rigid parts. To see how the real shapes behave, I ran a finite element analysis on both grippers, under the maximum piston force times the safety factor. The software splits each part into thousands of small elements and solves the equilibrium of each one. It produces two maps:</p>
<ul><li>the <strong>Von Mises stress map</strong>, a kind of X-ray of internal forces: in blue the material barely works (it could be lightened), in red it nears its limit;</li><li>the <strong>displacement map</strong>, which shows where the part moves most and whether that could hinder motion or precision.</li></ul>
<p>The simulation flagged one critical part on Slider2 (<code>s2_gripper</code>) and four on Crank7, one of which needed a close look: the <code>c7_bridge</code>.</p>
<p><strong>Don't take the simulation at its word.</strong> A badly set-up simulation gives pretty colours and wrong results. So I recomputed the bridge by hand, modelled as a beam on two supports loaded at its centre (Euler-Bernoulli theory):</p>""" + chart_beam('en') + """<ul><li>second moment of area of the section: I = b·h³ / 12 = 0.006 × 0.015³ / 12 = 1.69 × 10⁻⁹ m⁴</li><li>maximum bending moment, at the centre: M = F·L / 4 = 2400 × 0.144 / 4 = 86.4 N·m</li><li>maximum stress, on the outer fibres: σ = M·(h/2) / I = <strong>384 MPa</strong></li><li>deflection at the centre: δ = F·L³ / (48·E·I) = <strong>0.449 mm</strong></li></ul>
<div class="kpis"><div><b>0.449 mm</b><span>deflection by hand</span></div><div><b>0.4385 mm</b><span>deflection from simulation</span></div><div><b>2.4%</b><span>gap: the model can be trusted</span></div></div>
<p>Both methods agree. The average stress around the guides also matches the computed 384 MPa. The simulation also shows what the hand calculation can't: a local peak of 651 MPa near a chamfer. It is still far below the steel's 1170 MPa: the bridge works at just over half its capacity.</p>"""),
('FIGS', [('pince-fea-bridge-contraintes.jpg','Crank7 bridge: Von Mises stress under 2400 N.'),('pince-fea-bridge-deplacement.jpg','Crank7 bridge: displacement, 0.44 mm at the centre, as predicted by the beam calculation.')]),
('', """<p><strong>Every part under scrutiny.</strong> For each critical part, I compared the maximum stress with the yield strength of its material:</p>""" + chart_fea('en') + """<ul><li><code>c7_arm</code>, the rod: 156 MPa and 0.36 mm of displacement. It works at a third of its capacity and transmits the load without loss.</li><li><code>c7_stop_up</code>, the stop: 553 MPa, but in hardened steel, with a safety factor above 2 and near-zero deformation (0.035 mm). Steel is justified here.</li><li><code>c7_gripper</code>, at the end of the chain: 112 MPa and 0.012 mm. Loads are already largely dissipated.</li></ul>
<p><strong>The real weak point lies elsewhere.</strong> Slider2's <code>s2_gripper</code> part is loaded at only 45% of its limit, but it deflects by <strong>2.59 mm</strong>. That deformation is elastic, it disappears when released, but on a gripper it is enough to spoil the grip, worsen binding in the slides and jam the mechanism. Crank7's parts all deflect by less than half a millimetre.</p>
<div class="note"><p><strong>Why it matters.</strong> A part can be <em>strong</em> enough (it doesn't break or deform permanently) without being <em>stiff</em> enough (it bends too much under load). For a precision mechanism, stiffness matters as much as strength.</p></div>"""),
('FIGS', [('pince-fea-s2-deplacement.jpg','Slider2 s2_gripper part: maximum displacement of 2.59 mm at the jaw tip.'),('pince-elements-finis.jpg','Section of Crank7 under maximum load: Von Mises stress, 458 MPa maximum in this view.')]),

('Compare and decide', 'CMP'),

('Conclusion', """<p class="kicker">Step 9</p><div class="conclusion"><p>Both grippers fit the envelope. But Slider2 is held back by its guides, which let through only a fifth of the piston force, and its jaw part is too flexible. <strong>Crank7</strong>, 150 g heavier and trickier to size, uses the full piston force, offers twice the stroke and stays stiff. It is the chosen design.</p><p>PDF drawings, STEP files and SolidWorks drawings were sent to the factory, and every component ordered. The prototype tests, after I left, won't qualify the gripper for spaceflight yet: they are meant to confirm that this architecture is the right direction.</p><p><strong>What I take away:</strong></p><ul><li>always cross-check a simulation with a simple calculation that tells you the order of magnitude to expect;</li><li>look at stiffness as much as strength;</li><li>check component availability early, because a discontinued part can undo a whole sizing;</li><li>when a limit is imposed, turn it into a clear usage rule rather than oversizing the whole system.</li></ul></div>"""),
('FIGS', [('pince-pieces-usinees.jpg','The gripper parts, machined and delivered by the factory.')])],
   cmp=(['', 'Linear gripper · Slider2', 'Non-linear gripper · Crank7'],
        [('Principle','Slides and inclined planes','Two pivots linked by a rod'),('Mass','750 g','900 g'),('Sub-assemblies','4','6'),('Jaw stroke','44.4 mm','84.4 mm'),('Clamping force','491 N max., capped by LMUF6','From 340 N (open) to ≈ 2 kN (closed)'),('Limiting component','LMUF6 bushings (265 N)','LH10AN guide moment'),('Max. deformation (FEA)','2.59 mm, risk of jamming','0.44 mm on the bridge'),('Design','Simple, independent settings','Everything is coupled: one dimension moves the others')]),
   skills=['Mechanical design','Statics','Kinematics','Sizing','Finite elements','Beam theory','Component selection','SolidWorks','Space'])

PINCE = dict(slug='pince', img='pince-vue-3d.jpg', fit='contain', fr=FR, en=EN)
