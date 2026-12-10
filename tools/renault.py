"""Contenu de la page projet Renault (changeur d'outil), FR + EN."""
import math as _m

# ---- graphiques du projet Renault (SVG inline, couleurs via classes CSS c1..c4/axis/grid/lbl)

def _atc_fmt(v, lang, d=0):
    s = f'{v:,.{d}f}'.replace(',', ' ')
    return s.replace('.', ',') if lang == 'fr' else s.replace(' ', ',')

def _atc_svg(w, h, label, inner):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" '
            f'xmlns="http://www.w3.org/2000/svg" font-size="13">{inner}</svg>')

def _atc_fig(svg, cap, wide=False):
    return f'<figure class="chart{" wide" if wide else ""}">{svg}<figcaption>{cap}</figcaption></figure>'

def _atc_wrap(t, n=20):
    out, cur = [], ''
    for w in t.split():
        if cur and len(cur) + len(w) + 1 > n: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    return out + [cur]

def _atc_legend(items, x, y):
    out = ''
    for i, (cls, txt, kind) in enumerate(items):
        yy = y + i * 20
        if kind == 'line':
            out += f'<line class="{cls}" x1="{x}" y1="{yy}" x2="{x+22}" y2="{yy}" stroke-width="3"/>'
        else:
            out += f'<rect class="{cls}" x="{x+4}" y="{yy-6}" width="12" height="12" rx="2"/>'
        out += f'<text class="lbl" x="{x+30}" y="{yy+4}">{txt}</text>'
    return out

# ---- Renault : architecture R / L / O
def chart_atc_stack(lang):
    L = dict(fr=dict(rob="Bras UR5e", R="R · côté robot", Rs="électroaimant + bouton de détection",
                     Lp="L · pièce femelle commune", Ls="identique pour tous les objets",
                     O="O · adaptateur", Os="intégré à l'objet dès la CAO", obj="Objet réel ou imprimé",
                     lib="Bibliothèque", libs="tient L quand l'objet est rangé",
                     lab="Chaîne de fixation entre le robot et un objet",
                     cap="La fixation est découpée en trois pièces. Seule R est spécifique au robot ; L est la même partout, ce qui permet de changer d'objet sans changer d'outil ; O fait partie de l'objet lui-même."),
             en=dict(rob="UR5e arm", R="R · robot side", Rs="electromagnet + detection button",
                     Lp="L · shared female part", Ls="identical for every object",
                     O="O · adapter", Os="built into the object in CAD", obj="Real or printed object",
                     lib="Library", libs="holds L while the object is stored",
                     lab="Fastening chain between the robot and an object",
                     cap="The fastening is split into three parts. Only R is specific to the robot; L is the same everywhere, so objects can be swapped without changing tools; O is part of the object itself."))[lang]
    W, H = 640, 330
    def box(x, y, w, h, t, s=None, cls=None):
        r = (f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill-opacity=".18"/>' if cls else '')
        r += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="none" stroke="currentColor" stroke-opacity=".55" stroke-width="1.5"/>'
        r += f'<text class="lbl" x="{x+w/2}" y="{y+(h/2 if not s else h/2-4)+4}" text-anchor="middle" font-weight="600">{t}</text>'
        if s: r += f'<text class="lbl" x="{x+w/2}" y="{y+h/2+16}" text-anchor="middle" font-size="11.5" opacity=".75">{s}</text>'
        return r
    g = box(170, 12, 300, 44, L['rob'])
    g += box(170, 76, 300, 56, L['R'], L['Rs'], 'c2')
    g += box(170, 152, 300, 56, L['Lp'], L['Ls'], 'c1')
    g += box(170, 228, 300, 56, L['O'], L['Os'], 'c3')
    g += box(170, 296, 300, 30, L['obj'])
    for y in (56, 132, 208, 284):
        g += f'<line x1="320" x2="320" y1="{y}" y2="{y+20 if y!=284 else y+12}" stroke="currentColor" stroke-opacity=".55" stroke-width="2"/>'
    g += box(500, 152, 128, 56, L['lib'], None)
    for k, w in enumerate(_atc_wrap(L['libs'])):
        g += f'<text class="lbl" x="564" y="{226 + k*15}" text-anchor="middle" font-size="11.5" opacity=".75">{w}</text>'
    g += f'<line x1="470" x2="500" y1="180" y2="180" stroke="currentColor" stroke-opacity=".55" stroke-width="2" stroke-dasharray="4 3"/>'
    return _atc_fig(_atc_svg(W, H, L['lab'], g), L['cap'])

# ---- Renault : budget d'erreur et chanfrein
def chart_atc_tol(lang):
    L = dict(fr=dict(a="Erreur de position de la bibliothèque", b="Erreur de position du robot", c="Capture du chanfrein",
                     e="Erreur possible", m="Marge", lab="Erreur de positionnement comparée à la capture du chanfrein",
                     cap="Les deux erreurs de position s'additionnent dans le pire cas (6 mm). Le chanfrein de 12 mm recentre la pièce tant que l'écart reste dans sa zone de capture : la marge est donc d'un facteur 2, sans aucun capteur ni correction."),
             en=dict(a="Library position error", b="Robot position error", c="Chamfer capture range",
                     e="Possible error", m="Margin", lab="Positioning error compared with the chamfer capture range",
                     cap="Both position errors add up in the worst case (6 mm). The 12 mm chamfer re-centres the part as long as the offset stays within its capture range: a margin of 2, with no sensor and no correction."))[lang]
    W, H, x0, x1 = 640, 170, 160, 610
    X = lambda v: x0 + v / 13 * (x1 - x0)
    g = ''
    for v in range(0, 13, 2):
        g += f'<line class="grid" x1="{X(v):.1f}" x2="{X(v):.1f}" y1="20" y2="130"/><text class="lbl" x="{X(v):.1f}" y="148" text-anchor="middle">{v} mm</text>'
    g += f'<text class="lbl" x="{x0-10}" y="52" text-anchor="end">{L["e"]}</text>'
    g += f'<rect class="c2" x="{X(0)}" y="34" width="{X(3)-X(0):.1f}" height="30" rx="3"/><rect class="c4" x="{X(3):.1f}" y="34" width="{X(6)-X(3):.1f}" height="30" rx="3"/>'
    g += f'<text class="lbl" x="{X(0):.1f}" y="26" font-size="12">{"Bibliothèque 3 mm + robot 3 mm = 6 mm" if lang=="fr" else "Library 3 mm + robot 3 mm = 6 mm"}</text>'
    g += f'<text class="lbl" x="{x0-10}" y="102" text-anchor="end">{L["c"]}</text>'
    g += f'<rect class="c1" x="{X(0)}" y="84" width="{X(12)-X(0):.1f}" height="30" rx="3"/>'
    g += f'<text class="lbl" x="{X(12)+6:.1f}" y="104">12</text>'
    return _atc_fig(_atc_svg(W, H, L['lab'], g), L['cap'])

# ---- Renault : distance robot / bibliothèque
def chart_atc_reach(lang):
    L = dict(fr=dict(col="Risque de collision", ok="Zone retenue", sing="Proche de la singularité",
                     x="Entraxe entre la base du robot et la pince de la bibliothèque (cm)",
                     lab="Choix de la distance entre le robot et la bibliothèque",
                     cap="Trop près (40 cm), le bras se replie et risque de heurter la bibliothèque. Trop loin (96 cm), il est presque tendu : proche d'une singularité, où certaines directions de mouvement deviennent impossibles. La bibliothèque est placée entre les deux."),
             en=dict(col="Collision risk", ok="Chosen range", sing="Close to singularity",
                     x="Distance between the robot base and the library clamp (cm)",
                     lab="Choosing the distance between robot and library",
                     cap="Too close (40 cm), the arm folds up and may hit the library. Too far (96 cm), it is almost fully stretched: close to a singularity, where some directions of motion become impossible. The library sits in between."))[lang]
    W, H, x0, x1 = 640, 150, 30, 610
    X = lambda v: x0 + (v - 30) / 76 * (x1 - x0)
    g = f'<rect class="c4" x="{X(30):.1f}" y="40" width="{X(48)-X(30):.1f}" height="40" rx="4" fill-opacity=".85"/>'
    g += f'<rect class="c1" x="{X(48):.1f}" y="40" width="{X(86)-X(48):.1f}" height="40" rx="4"/>'
    g += f'<rect class="c3" x="{X(86):.1f}" y="40" width="{X(106)-X(86):.1f}" height="40" rx="4" fill-opacity=".85"/>'
    g += f'<text class="lbl" x="{X(39):.1f}" y="30" text-anchor="middle">{L["col"]}</text>'
    g += f'<text class="lbl" x="{X(67):.1f}" y="30" text-anchor="middle" font-weight="600">{L["ok"]}</text>'
    g += f'<text class="lbl" x="{X(96):.1f}" y="30" text-anchor="middle">{L["sing"]}</text>'
    for v in (40, 96):
        g += f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="36" y2="88" stroke="currentColor" stroke-width="2"/><text class="lbl" x="{X(v):.1f}" y="104" text-anchor="middle" font-weight="600">{v}</text>'
    for v in range(30, 107, 10):
        if v not in (40,): g += f'<text class="lbl" x="{X(v):.1f}" y="104" text-anchor="middle" opacity=".6">{v if v not in (90,100) else ""}</text>'
    g += f'<text class="lbl" x="{(x0+x1)/2}" y="134" text-anchor="middle">{L["x"]}</text>'
    return _atc_fig(_atc_svg(W, H, L['lab'], g), L['cap'])

# ---- Renault : planning prévu / réel
def chart_atc_gantt(lang):
    from datetime import date
    if lang == 'fr':
        ph = ["Benchmark des solutions", "Choix de la solution", "Schémas et plans", "Dossier de conception", "Finalisation de la CAO", "Prototypes", "Rapport technique"]
        lab, plan, real, months = "Planning prévu et réel du projet Renault", "Échéance prévue", "Glissement", ['oct.', 'nov.', 'déc.', 'janv.', 'févr.', 'mars', 'avr.']
        cap = "Chaque losange marque l'échéance prévue, la barre le glissement réel. Le benchmark, le choix de la solution et le dossier de conception sont livrés à l'heure ; les plans et la CAO glissent d'environ deux mois et les prototypes s'étirent jusqu'à la soutenance, parce que la solution a été améliorée après la date prévue et que l'imprimante 3D de l'école imposait d'imprimer en plusieurs morceaux."
    else:
        ph = ["Solution benchmark", "Solution choice", "Diagrams and drawings", "Design file", "CAD finalisation", "Prototypes", "Technical report"]
        lab, plan, real, months = "Planned versus actual schedule of the Renault project", "Planned deadline", "Slip", ['Oct', 'Nov', 'Dec', 'Jan', 'Feb', 'Mar', 'Apr']
        cap = "Each diamond marks the planned deadline, the bar the actual slip. The benchmark, solution choice and design file were on time; drawings and CAD slipped by about two months and prototypes stretched until the final review, because the design was improved after the planned date and the school's 3D printer meant printing parts in several pieces."
    D = [(date(2025,10,17), None), (date(2025,10,30), None), (date(2025,11,21), date(2026,2,20)), (date(2025,11,30), None),
         (date(2025,12,19), date(2026,2,27)), (date(2026,1,7), date(2026,4,11)), (date(2026,4,11), None)]
    t0, t1 = date(2025,10,1), date(2026,4,30)
    W, x0, x1, top, rh = 640, 180, 620, 34, 30
    H = top + len(ph) * rh + 30
    X = lambda d: x0 + (d - t0).days / (t1 - t0).days * (x1 - x0)
    g = ''
    for i, m in enumerate(months):
        d = date(2025 + (1 if i >= 3 else 0), (10 + i - 1) % 12 + 1, 1)
        g += f'<line class="grid" x1="{X(d):.1f}" x2="{X(d):.1f}" y1="{top-6}" y2="{H-24}"/><text class="lbl" x="{X(d)+4:.1f}" y="{top-12}" font-size="11.5">{m}</text>'
    for i, (n, (p, r)) in enumerate(zip(ph, D)):
        y = top + i * rh + rh / 2
        g += f'<text class="lbl" x="{x0-10}" y="{y+4:.1f}" text-anchor="end">{n}</text>'
        if r:
            g += f'<rect class="c4" x="{X(p):.1f}" y="{y-6:.1f}" width="{X(r)-X(p):.1f}" height="12" rx="6"/>'
        xp = X(p)
        g += f'<path class="c1" d="M{xp:.1f} {y-8:.1f} L{xp+8:.1f} {y:.1f} L{xp:.1f} {y+8:.1f} L{xp-8:.1f} {y:.1f} Z"/>'
    g += f'<path class="c1" d="M{x0+8} {H-12} l7 7 l-7 7 l-7 -7 Z" transform="translate(0 -7)"/><text class="lbl" x="{x0+22}" y="{H-8}">{plan}</text>'
    g += f'<rect class="c4" x="{x0+170}" y="{H-14}" width="30" height="10" rx="5"/><text class="lbl" x="{x0+208}" y="{H-5}">{real}</text>'
    return _atc_fig(_atc_svg(W, H, lab, g), cap)


RENAULT = dict(slug='changeur-outil', img='atc-cellule-ur5e.jpg', fit='contain',
 fr=dict(tag='Projet industriel · Renault', title="Changeur d'outil automatique pour UR5e",
   card="Un bras collaboratif qui saisit et échange seul ses objets : changeur d'outil, bibliothèque et porte-échantillons.",
   carto=[('Échantillons','12'),('Tolérance','6 mm · 12°'),('Équipe','4')],
   eyebrow="Projet d'école à 4 étudiants · client Renault",
   lead="Permettre à un bras collaboratif UR5e de saisir et d'échanger seul des objets et des échantillons de matière, de façon sûre et rapide.",
   facts=[('Période','Oct. 2025 – avr. 2026'),('Équipe','4 élèves ingénieurs'),('Robot','Universal Robots UR5e'),('Outils','SolidWorks · impression 3D')],
   body=[('En bref', """<div class="tldr"><p>Renault voulait qu'un bras collaboratif UR5e puisse prendre, utiliser puis reposer seul différents objets et échantillons de matière. Avec trois camarades, nous avons conçu les trois briques de ce système : un <strong>changeur d'outil automatique</strong> qui s'accroche aux objets, une <strong>bibliothèque</strong> où ils attendent, et un nouveau <strong>porte-échantillons</strong>.</p><p>Le fil rouge : faire simple et passif. Pas de moteur ni d'électronique hors du robot, des chanfreins qui rattrapent les erreurs de position, et une fixation unique pour tous les objets. J'ai participé à toutes les étapes, de l'état de l'art aux prototypes.</p></div>
<div class="kpis"><div><b>12</b><span>échantillons par porte-échantillons, contre 4 avant</span></div><div><b>6 mm · 12°</b><span>d'erreur de position rattrapée sans capteur</span></div><div><b>×124</b><span>marge sous la limite élastique de la pince de bibliothèque</span></div><div><b>0</b><span>composant électronique dans la bibliothèque</span></div></div>"""),
         ("Comprendre le besoin", """<p class="kicker">Étape 1</p><p>Le client nous a fixé deux objectifs :</p>
<ol><li><strong>Un changeur d'outil automatique</strong> (ATC, <em>automatic tool changer</em>) : le robot doit pouvoir lâcher un objet et en prendre un autre sans intervention humaine. Il doit être sûr, rapide, léger et peu encombrant.</li><li><strong>Un meilleur porte-échantillons</strong> : l'existant ne portait que 4 échantillons, tenus par des aimants. Il en fallait davantage, et plus faciles à changer.</li></ol>
<p>Nous avons commencé par un état de l'art : les changeurs d'outil du commerce pour cobots (cônes à billes, fixations magnétiques, attaches à verrou) et les cônes porte-outils des machines-outils. Ces produits sont précis, mais lourds, chers et pleins de capteurs. Notre besoin était différent : des objets légers, une précision de quelques millimètres, et surtout un système que l'on peut fabriquer à l'école puis industrialiser.</p>"""),
         ("Découper le problème en trois pièces", """<p class="kicker">Étape 2</p><p>Plutôt que de concevoir une fixation par objet, nous avons séparé la liaison en trois pièces aux rôles bien distincts :</p>""" + chart_atc_stack('fr') + """<div class="note"><p><strong>Pour comprendre.</strong> C'est le principe d'une prise électrique : le mur (R) ne change jamais, la fiche (L) est normalisée, et chaque appareil (O + objet) a sa propre forme derrière la fiche. Ajouter un nouvel objet revient à intégrer la pièce O dans sa CAO : il est immédiatement compatible avec le robot et la bibliothèque. Un objet imprimé en 3D et un objet réel se fixent exactement de la même façon.</p></div>"""),
         ("Concevoir le changeur d'outil", """<p class="kicker">Étape 3</p><p>Côté robot, la pièce R contient deux éléments :</p>
<ul><li><strong>Un électroaimant « aimanté hors tension »</strong> (120 N de force de maintien). Il tient la plaque en fer de la pièce L <em>sans</em> courant, et ne la lâche que lorsqu'on l'alimente. En cas de coupure électrique, l'objet reste donc accroché au lieu de tomber : c'est une sécurité positive.</li><li><strong>Un bouton de détection</strong>, enfoncé seulement quand L est bien plaquée contre R. Le programme du robot vérifie ce signal avant de bouger.</li></ul>
<p><strong>Le vrai problème : l'imprécision.</strong> La position de la bibliothèque sur la table est connue à environ 3 mm près, et celle du robot s'y ajoute : dans le pire cas, R arrive jusqu'à 6 mm à côté de L, et avec 12° d'erreur en rotation. Ajouter des capteurs pour corriger cet écart aurait rendu le système lourd et fragile.</p>
<p>Nous avons préféré une solution géométrique : <strong>des chanfreins de 12 mm</strong> en entrée de L. Quand R descend, les pentes glissent l'une sur l'autre et recentrent la pièce d'elles-mêmes, comme un entonnoir. Un second jeu de chanfreins corrige la rotation.</p>""" + chart_atc_tol('fr')),
         ('FIGS', [('atc-coupe-changeur.jpg',"Coupe du changeur d'outil : électroaimant (haut), plaque en fer (bas) et bouton de détection.")]),
         ("Concevoir la bibliothèque", """<p class="kicker">Étape 4</p><p>La bibliothèque range les objets qui ne sont pas dans la main du robot. Le cahier des charges était strict :</p>
<ul><li>aucune électronique ;</li><li>la pièce L reste tenue même si l'on déplace la table ;</li><li>une seule position possible pour L, pour que l'opérateur ne puisse pas se tromper ;</li><li>une tolérance de 6 mm en position et en orientation ;</li><li>une base facile à transporter et à reconfigurer, qui laisse la place aux objets suspendus en dessous.</li></ul>
<p><strong>Trois concepts comparés.</strong> Une pince enveloppante, une fourche qui traverse la pièce, et un verrou à lame (<em>liner lock</em>). La fourche retient mieux en cas de choc, mais ne tolère pas un robot mal positionné. Le verrou demande de la force pour libérer L. La <strong>pince</strong> était la plus simple et la plus tolérante ; il lui manquait seulement de bloquer la rotation de L. Nous l'avons donc complétée par deux butées, une en rotation et une en translation.</p>
<p><strong>La base porteuse</strong> est faite de profilés aluminium : solide, démontable et configurable. Nous avons défini des volumes réservés, un cylindre de 25 cm de rayon et 28 cm de haut par objet, dans une bibliothèque de 50 × 41 × 113 cm.</p>
<p><strong>Où placer la bibliothèque ?</strong> Nous avons simulé les trajectoires du bras pour plusieurs distances :</p>""" + chart_atc_reach('fr') + """<p><strong>La pince tient-elle ?</strong> Sous une charge de 5 kg, l'étude statique montre une contrainte 124 fois inférieure à la limite élastique. Nous avons aussi vérifié un cas plus sévère, un objet de 5 kg qui retombe de 1 cm dans la pince :</p>
<div class="note"><p><strong>Le calcul du choc, pas à pas.</strong> L'énergie à absorber vaut m·g·h = 5 × 9,81 × 0,01 ≈ 0,49 J. Le plastique se comporte comme un ressort très raide, de raideur k = E·A/L. L'énergie se convertit en écrasement : ½·k·x² = 0,49 J, d'où une force de pointe F = √(2·E<sub>c</sub>·k) ≈ 9,7 kN. Répartie sur 16 cm², elle donne une contrainte d'environ 6 MPa, très en dessous des 45 MPa du PA12 fritté. La bibliothèque encaisse le choc.</p></div>"""),
         ('FIGS', [('atc-bibliotheque.jpg','Bibliothèque en profilés avec deux objets en attente.'),('atc-etude-statique.jpg','Étude statique de la pince de bibliothèque sous 5 kg (déformation amplifiée 190 fois).')]),
         ("Repenser le porte-échantillons", """<p class="kicker">Étape 5</p><p>Le porte-échantillons est un objet comme un autre pour le robot : il porte une pièce O et se range dans la bibliothèque. Les critères :</p>
<ul><li><strong>12 échantillons</strong> de 100 × 100 mm, au lieu de 4 ;</li><li>une <strong>délimitation nette au toucher</strong> entre deux matières voisines ;</li><li>un <strong>montage et démontage faciles</strong> des échantillons.</li></ul>
<p><strong>La forme.</strong> Nous avons comparé une disposition standard et une disposition hexagonale. L'hexagonale est plus compacte et oriente les échantillons à la fois vers l'extérieur et vers le robot. Elle a évolué vers une structure ajourée à douze faces, plus légère, imprimée en 3D.</p>
<p><strong>La fixation des échantillons.</strong> Objectif : retirer un échantillon simplement, rapidement et si possible d'une seule main, tout en le tenant fermement. Nous avons comparé cinq systèmes selon le nombre de mains nécessaires, l'accès (par le côté ou par le dessus), la durabilité, la stabilité, la complexité et le nombre de pièces. Le prototype retenu, un tiroir qui coulisse dans une glissière, tient 5 N verticalement. Ce test nous a surtout appris à régler les jeux d'impression, avant de généraliser la pièce aux douze faces.</p>"""),
         ('FIGS', [('atc-porte-echantillons.jpg','Structure du porte-échantillons à douze faces.'),('atc-prototype-fixation.jpg',"Prototype de la fixation d'un échantillon, extractible d'une seule main."),('atc-ur5e-reel.jpg','Le porte-échantillons tenu par le UR5e.')]),
         ("Fabriquer malgré les contraintes", """<p class="kicker">Étape 6</p><p>Le passage au réel a posé trois difficultés, chacune contournée :</p>
<ul><li><strong>Une imprimante 3D trop petite</strong> pour certaines pièces : nous les avons découpées et imprimées en plusieurs morceaux.</li><li><strong>Pas de bibliothèque industrielle disponible</strong> : nous avons construit le prototype avec les profilés de l'école.</li><li><strong>Pas de câble pour alimenter l'outil par le robot</strong> : une alimentation externe a pris le relais pendant les essais.</li></ul>
<p>Ces aléas se lisent dans le planning : les premiers jalons ont été tenus, puis la CAO et les prototypes ont glissé.</p>""" + chart_atc_gantt('fr')),
         ("Bilan et retour d'expérience", """<p class="kicker">Étape 7</p><p><strong>Objectifs validés :</strong> un changeur d'outil sécurisé, une bibliothèque prototypée, et un porte-échantillons fonctionnel de 12 échantillons, faciles à retirer.</p>
<p><strong>Livrables :</strong> schémas et plans techniques, modèles 3D SolidWorks, prototypes physiques, manuel d'utilisation et vidéo du projet. Chaque conception existe en deux versions : une version « école », fabricable avec nos moyens, et une version « industrielle » adaptée aux contraintes de Renault.</p>
<p><strong>Ce que nous ferions autrement :</strong> nous avons sous-estimé la durée de certaines tâches et laissé le travail s'étaler jusqu'à l'échéance finale. Des échéances intermédiaires et un outil de suivi mieux utilisé (Notion) auraient évité le glissement de la phase prototype.</p>"""),
         ('Conclusion', """<div class="conclusion"><p>Ce projet montre qu'une bonne conception mécanique peut remplacer des capteurs : des chanfreins bien dimensionnés rattrapent 6 mm d'erreur, un aimant qui tient sans courant sécurise la prise, et une fixation standard rend tous les objets interchangeables.</p><p>C'est aussi mon premier projet avec un vrai client industriel : il m'a appris à défendre des choix techniques, à livrer une version réaliste à côté de la version idéale, et à gérer un planning en équipe.</p></div>""")],
   skills=['Conception mécanique','Robotique collaborative','Impression 3D','Prototypage','Gestion de projet','Client industriel']),
 en=dict(tag='Industrial project · Renault', title='Automatic tool changer for a UR5e',
   card="A collaborative arm that picks up and swaps its own objects: tool changer, object library and sample holder.",
   carto=[('Samples','12'),('Tolerance','6 mm · 12°'),('Team','4')],
   eyebrow='School project, team of 4 · client: Renault',
   lead="Let a UR5e collaborative arm pick up and swap objects and material samples on its own, safely and quickly.",
   facts=[('Dates','Oct 2025 – Apr 2026'),('Team','4 engineering students'),('Robot','Universal Robots UR5e'),('Tools','SolidWorks · 3D printing')],
   body=[('In short', """<div class="tldr"><p>Renault wanted a UR5e collaborative arm to pick up, use and put back various objects and material samples on its own. With three classmates, we designed the three building blocks of that system: an <strong>automatic tool changer</strong> that latches onto objects, a <strong>library</strong> where they wait, and a new <strong>sample holder</strong>.</p><p>The common thread: keep it simple and passive. No motor or electronics outside the robot, chamfers that absorb position errors, and one fastener for every object. I took part in every stage, from the state of the art to the prototypes.</p></div>
<div class="kpis"><div><b>12</b><span>samples per holder, up from 4</span></div><div><b>6 mm · 12°</b><span>position error absorbed with no sensor</span></div><div><b>×124</b><span>margin below yield for the library clamp</span></div><div><b>0</b><span>electronic parts in the library</span></div></div>"""),
         ("Understanding the need", """<p class="kicker">Step 1</p><p>The client set us two goals:</p>
<ol><li><strong>An automatic tool changer</strong> (ATC): the robot must drop one object and pick up another with no human help. It must be safe, fast, light and compact.</li><li><strong>A better sample holder</strong>: the existing one carried only 4 samples, held by magnets. We needed more, and easier to swap.</li></ol>
<p>We started with a state of the art: commercial tool changers for cobots (ball-lock cones, magnetic couplings, latch systems) and machine-tool holder cones. These products are precise, but heavy, expensive and full of sensors. Our need was different: light objects, accuracy of a few millimetres, and above all a system we could build at school and then industrialise.</p>"""),
         ("Splitting the problem into three parts", """<p class="kicker">Step 2</p><p>Rather than design one fastener per object, we split the connection into three parts with clear roles:</p>""" + chart_atc_stack('en') + """<div class="note"><p><strong>Why it matters.</strong> It works like a power socket: the wall (R) never changes, the plug (L) is standard, and each appliance (O + object) has its own shape behind the plug. Adding a new object just means building part O into its CAD: it is instantly compatible with the robot and the library. A 3D-printed object and a real one attach in exactly the same way.</p></div>"""),
         ("Designing the tool changer", """<p class="kicker">Step 3</p><p>On the robot side, part R holds two elements:</p>
<ul><li><strong>A “power-off holding” electromagnet</strong> (120 N holding force). It holds the iron plate of part L <em>without</em> current, and only releases it when powered. In a power cut, the object stays attached instead of falling: a fail-safe design.</li><li><strong>A detection button</strong>, pressed only when L sits flat against R. The robot program checks this signal before moving.</li></ul>
<p><strong>The real problem: inaccuracy.</strong> The library's position on the table is known to about 3 mm, and the robot's error adds up: in the worst case, R arrives up to 6 mm off L, with 12° of rotation error. Adding sensors to correct this would have made the system heavy and fragile.</p>
<p>We chose a geometric solution instead: <strong>12 mm chamfers</strong> at the entrance of L. As R comes down, the slopes slide on each other and re-centre the part by themselves, like a funnel. A second set of chamfers corrects rotation.</p>""" + chart_atc_tol('en')),
         ('FIGS', [('atc-coupe-changeur.jpg','Cross-section of the tool changer: electromagnet (top), iron plate (bottom) and detection button.')]),
         ("Designing the library", """<p class="kicker">Step 4</p><p>The library stores the objects that are not in the robot's hand. The requirements were strict:</p>
<ul><li>no electronics;</li><li>part L stays held even if the table is moved;</li><li>only one possible position for L, so the operator can't get it wrong;</li><li>6 mm tolerance in position and orientation;</li><li>a base that is easy to carry and reconfigure, leaving room for objects hanging below.</li></ul>
<p><strong>Three concepts compared.</strong> A wrap-around clamp, a fork that passes through the part, and a liner lock. The fork holds better in a shock, but doesn't tolerate a badly positioned robot. The lock needs force to release L. The <strong>clamp</strong> was the simplest and most tolerant; it only lacked a way to stop L from rotating. So we added two stops, one for rotation and one for translation.</p>
<p><strong>The support frame</strong> is made of aluminium profiles: strong, demountable and configurable. We defined reserved volumes, a cylinder 25 cm in radius and 28 cm high per object, in a 50 × 41 × 113 cm library.</p>
<p><strong>Where should the library go?</strong> We simulated the arm's paths for several distances:</p>""" + chart_atc_reach('en') + """<p><strong>Does the clamp hold?</strong> Under a 5 kg load, the static study shows a stress 124 times below the yield strength. We also checked a harsher case, a 5 kg object dropping 1 cm into the clamp:</p>
<div class="note"><p><strong>The impact calculation, step by step.</strong> The energy to absorb is m·g·h = 5 × 9.81 × 0.01 ≈ 0.49 J. The plastic behaves like a very stiff spring, of stiffness k = E·A/L. The energy turns into compression: ½·k·x² = 0.49 J, giving a peak force F = √(2·E<sub>k</sub>·k) ≈ 9.7 kN. Spread over 16 cm², that is a stress of about 6 MPa, far below the 45 MPa of sintered PA12. The library survives the impact.</p></div>"""),
         ('FIGS', [('atc-bibliotheque.jpg','Profile-frame library holding two objects.'),('atc-etude-statique.jpg','Static study of the library clamp under 5 kg (deformation magnified 190 times).')]),
         ("Rethinking the sample holder", """<p class="kicker">Step 5</p><p>To the robot, the sample holder is just another object: it carries a part O and is stored in the library. The criteria:</p>
<ul><li><strong>12 samples</strong> of 100 × 100 mm, instead of 4;</li><li>a <strong>clear boundary you can feel</strong> between two neighbouring materials;</li><li><strong>easy mounting and removal</strong> of samples.</li></ul>
<p><strong>The shape.</strong> We compared a standard layout and a hexagonal one. The hexagonal layout is more compact and points the samples both outwards and towards the robot. It evolved into a lighter, open twelve-sided structure, 3D-printed.</p>
<p><strong>Holding the samples.</strong> Goal: remove a sample simply, quickly and ideally with one hand, while holding it firmly. We compared five systems on the number of hands needed, access (from the side or the top), durability, stability, complexity and part count. The chosen prototype, a drawer sliding in a rail, holds 5 N vertically. Above all, this test taught us how to tune printing clearances before rolling the part out to all twelve faces.</p>"""),
         ('FIGS', [('atc-porte-echantillons.jpg','Twelve-sided sample holder structure.'),('atc-prototype-fixation.jpg','Prototype of the sample fastener, removable with one hand.'),('atc-ur5e-reel.jpg','The sample holder carried by the UR5e.')]),
         ("Building despite the constraints", """<p class="kicker">Step 6</p><p>Moving to real hardware raised three problems, each worked around:</p>
<ul><li><strong>A 3D printer too small</strong> for some parts: we split them and printed them in several pieces.</li><li><strong>No industrial library available</strong>: we built the prototype from the school's aluminium profiles.</li><li><strong>No cable to power the tool through the robot</strong>: an external power supply took over during tests.</li></ul>
<p>These setbacks show in the schedule: the first milestones were met, then CAD and prototypes slipped.</p>""" + chart_atc_gantt('en')),
         ("Review and lessons learned", """<p class="kicker">Step 7</p><p><strong>Goals met:</strong> a safe tool changer, a prototyped library, and a working sample holder with 12 easy-to-remove samples.</p>
<p><strong>Deliverables:</strong> diagrams and technical drawings, SolidWorks 3D models, physical prototypes, user manual and project video. Each design exists in two versions: a “school” version, buildable with our means, and an “industrial” version adapted to Renault's constraints.</p>
<p><strong>What we would do differently:</strong> we underestimated how long some tasks would take and let work drift to the final deadline. Intermediate deadlines and better use of a tracking tool (Notion) would have avoided the prototype phase slipping.</p>"""),
         ('Conclusion', """<div class="conclusion"><p>This project shows that good mechanical design can replace sensors: well-sized chamfers absorb 6 mm of error, a magnet that holds without power secures the grip, and a standard fastener makes every object interchangeable.</p><p>It was also my first project with a real industrial client: it taught me to defend technical choices, to deliver a realistic version alongside the ideal one, and to manage a schedule as a team.</p></div>""")],
   skills=['Mechanical design','Collaborative robotics','3D printing','Prototyping','Project management','Industrial client']))
