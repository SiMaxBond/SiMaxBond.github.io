#!/usr/bin/env python3
"""Build the static portfolio site (FR at root, EN under /en/)."""
import os, shutil, sys

OUT = sys.argv[1]
SRC = os.path.dirname(os.path.abspath(__file__))
IMG = '/mnt/project-files/portfolio/images'
CV = sys.argv[2]

EMAIL = 'maxime.bondil@etu.sorbonne-universite.fr'
GITHUB = 'https://github.com/SiMaxBond'

T = {
 'fr': dict(projects='Projets', about='À propos', contact='Contact', cv='Télécharger le CV',
   eyebrow='Élève ingénieur en robotique · Polytech Sorbonne',
   lead='Je recherche un <strong>stage de 6 mois</strong> à partir de <strong>mi-février 2027</strong>.',
   main_count='4 projets principaux · 2025 à 2027', now='En cours',
   now_items=["Je travaille sur un TurtleBot 4 sous ROS 2, pour faire de la cartographie et de l'exploration.",
              "Le robot bipède est en attente du financement de l'université pour être construit."],
   course='Projets de cours', course_sub='Polytech Sorbonne',
   courses=[("Analyse de trafic routier par vision : détection de voies, suivi et comptage de véhicules", 'C++ · OpenCV'),
            ("Voiture télécommandée : modélisation et programmation", 'C++ · Arduino'),
            ("Jeu d'échecs et mini-shell", 'C++')],
   about_text="Élève ingénieur en robotique à Polytech Sorbonne depuis 2025. Je suis logisticien de Robotech, l'association de robotique de Sorbonne Université. En dehors de la robotique, je pratique la menuiserie, le judo, l'escalade et le vélo.",
   contact_text='Pour un stage ou une question sur un projet :',
   back='← Tous les projets', all='Tous les projets', title='Maxime Bondil · Ingénieur robotique',
   desc="Portfolio de Maxime Bondil, élève ingénieur en robotique à Polytech Sorbonne : conception mécanique, apprentissage par renforcement, vision et automatisation.",
   photo_alt='Portrait de Maxime Bondil', video_note='Vidéo : progression de la marche en simulation'),
 'en': dict(projects='Projects', about='About', contact='Contact', cv='Download my CV',
   eyebrow='Robotics engineering student · Polytech Sorbonne',
   lead="I'm looking for a <strong>6-month internship</strong> starting <strong>mid-February 2027</strong>.",
   main_count='4 main projects · 2025 to 2027', now='In progress',
   now_items=["I'm working on a TurtleBot 4 with ROS 2, for mapping and exploration.",
              "The biped robot is waiting for university funding to be built."],
   course='Coursework', course_sub='Polytech Sorbonne',
   courses=[("Traffic analysis with computer vision: lane detection, vehicle tracking and counting", 'C++ · OpenCV'),
            ("Remote-controlled car: modelling and programming", 'C++ · Arduino'),
            ("Chess game and mini-shell", 'C++')],
   about_text="Robotics engineering student at Polytech Sorbonne since 2025. I'm the logistics manager of Robotech, Sorbonne University's robotics club. Outside robotics, I enjoy carpentry, judo, climbing and cycling.",
   contact_text='For an internship or a question about a project:',
   back='← All projects', all='All projects', title='Maxime Bondil · Robotics engineering',
   desc="Portfolio of Maxime Bondil, robotics engineering student at Polytech Sorbonne: mechanical design, reinforcement learning, computer vision and automation.",
   photo_alt='Portrait of Maxime Bondil', video_note='Video: walking progress in simulation'),
}

SKILLS = {'fr': ['SolidWorks','Onshape','Éléments finis','MuJoCo','Isaac Sim','ROS 2','Python','C++','C','OpenCV','Matlab / Simulink','Arduino · ESP32'],
          'en': ['SolidWorks','Onshape','Finite elements','MuJoCo','Isaac Sim','ROS 2','Python','C++','C','OpenCV','Matlab / Simulink','Arduino · ESP32']}

# ---------------------------------------------------------------- projects
P = []

from fwr import PINCE  # page pince : contenu et graphiques dans site-src/fwr.py
P.append(PINCE)

from renault import RENAULT
P.append(RENAULT)

P.append(dict(slug='bipede', img='bipede-mujoco.jpg', fit='cover', dark=True,
 fr=dict(tag='Projet étudiant · Robotech, FabLab Sorbonne', title='Jambes de robot bipède apprenant à marcher',
   card="Apprentissage par renforcement sous MuJoCo et ajout d'un roulis de cheville au K-Bot.",
   carto=[('Hauteur','80 cm'),('Moteurs','12'),('Poussée','60 N')],
   eyebrow='Projet étudiant · Robotech, FabLab Sorbonne',
   lead="Des jambes d'humanoïde de 80 cm qui apprennent à marcher par apprentissage par renforcement, avec un degré de liberté de cheville que j'ai ajouté.",
   facts=[('Période','Sept. 2026 – janv. 2027'),('Équipe','M. Vinet, M. Bondil, N. Durand'),('Robot','80 cm · 17 kg · 12 moteurs'),('Outils','MuJoCo · PPO · CAO')],
   body=[('Contexte', "<p>Le robot s'appuie sur le K-Bot, un humanoïde open source. L'équipe (<a href=\"https://matthieu-vinet.fr/\">Matthieu Vinet</a>, <a href=\"https://nicolas-durand.netlify.app/\">Nicolas Durand</a> et moi) l'a modifié et entraîne sa marche en simulation avant la construction physique, qui attend le financement de l'université. Plus de détails sur le <a href=\"https://bipede.matthieu-vinet.fr/\">site du projet</a>.</p>"),
         ('Mon rôle', "<ul><li><strong>Ajout d'un degré de liberté au pied :</strong> conception du roulis de cheville, absent du K-Bot d'origine, pour tester si la démarche devient plus « humaine ».</li><li><strong>Expérimentation sous MuJoCo :</strong> entraînement et test des politiques de marche, sur 4096 environnements simulés en parallèle.</li></ul>"),
         ('VIDEO', 'Progression de la marche en simulation, du premier pas aux commandes moteur lissées.'),
         ('Résultats en simulation', "<p>Marche droite obtenue après 58 essais. Une politique unique permet d'avancer, de se déplacer latéralement et de faire demi-tour à la manette. Le robot résiste à une poussée de 60 N, pour un objectif de 80 N.</p>")],
   skills=['Apprentissage par renforcement','Simulation physique','Conception mécanique','Travail en équipe']),
 en=dict(tag='Student project · Robotech, FabLab Sorbonne', title='Biped robot legs that learn to walk',
   card="Reinforcement learning in MuJoCo and an ankle roll joint added to the K-Bot.",
   carto=[('Height','80 cm'),('Motors','12'),('Push','60 N')],
   eyebrow='Student project · Robotech, FabLab Sorbonne',
   lead="80 cm humanoid legs that learn to walk with reinforcement learning, with an ankle joint I added.",
   facts=[('Dates','Sep 2026 – Jan 2027'),('Team','M. Vinet, M. Bondil, N. Durand'),('Robot','80 cm · 17 kg · 12 motors'),('Tools','MuJoCo · PPO · CAD')],
   body=[('Context', "<p>The robot is based on the K-Bot, an open-source humanoid. Our team (<a href=\"https://matthieu-vinet.fr/\">Matthieu Vinet</a>, <a href=\"https://nicolas-durand.netlify.app/\">Nicolas Durand</a> and I) modified it and trains its gait in simulation before the physical build, which is waiting for university funding. More on the <a href=\"https://bipede.matthieu-vinet.fr/\">project website</a>.</p>"),
         ('My role', "<ul><li><strong>Extra degree of freedom in the foot:</strong> design of an ankle roll joint, missing from the original K-Bot, to test whether the gait becomes more human-like.</li><li><strong>Experiments in MuJoCo:</strong> training and testing walking policies on 4096 parallel simulated environments.</li></ul>"),
         ('VIDEO', 'Walking progress in simulation, from the first gait to smoothed motor commands.'),
         ('Simulation results', "<p>Straight walking reached after 58 trials. A single policy walks forward, sideways and turns around from a gamepad. The robot withstands a 60 N push, against an 80 N target.</p>")],
   skills=['Reinforcement learning','Physics simulation','Mechanical design','Teamwork'])))

# ---- graphiques de la veille mondiale (SVG inline, couleurs via classes CSS c1..c4/axis/grid/lbl)
# Données réelles : 12 rapports publiés dans github.com/SiMaxBond/veille-nuit/donnees (23 nov. – 7 déc. 2026)
import math as _vw_m

def _vw_fmt(v, lang, d=0):
    s = f'{v:,.{d}f}'.replace(',', ' ')
    return s.replace('.', ',') if lang == 'fr' else s.replace(' ', ',')

def _vw_svg(w, h, label, inner):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" '
            f'xmlns="http://www.w3.org/2000/svg" font-size="13">{inner}</svg>')

def _vw_fig(svg, cap, wide=False):
    return f'<figure class="chart{" wide" if wide else ""}">{svg}<figcaption>{cap}</figcaption></figure>'

_VW_AH = lambda i: (f'<defs><marker id="{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
                    f'<path d="M0 0L10 5L0 10z" fill="currentColor" fill-opacity=".7"/></marker></defs>')

# ---- Veille : architecture
def chart_vw_archi(lang):
    if lang == 'fr':
        t = dict(src="117 sources", srcs="RSS · Google News · GDELT", n8n="n8n", n8ns="orchestre 4 étapes", pg="PostgreSQL 16",
                 pgs="mémoire des articles", oll="Ollama · qwen2.5:3b", olls="IA locale : tri, résumés", groq="Groq · gpt-oss-120b",
                 groqs="IA distante : rédaction", gh="GitHub Pages", ghs="rapport .md + .json", app="Appli PWA", apps="téléphone, hors ligne",
                 box="Ancien PC portable · 8 Go · Ubuntu · Docker", lab="Architecture de la veille",
                 cap="Tout tourne dans des conteneurs Docker sur un vieux PC portable. n8n enchaîne les étapes, PostgreSQL garde la mémoire, l'IA locale fait le gros du travail. Seule la rédaction finale part vers un service gratuit en ligne, puis le résultat est publié sur GitHub Pages.")
    else:
        t = dict(src="117 sources", srcs="RSS · Google News · GDELT", n8n="n8n", n8ns="runs the 4 steps", pg="PostgreSQL 16",
                 pgs="article memory", oll="Ollama · qwen2.5:3b", olls="local AI: sort, summarise", groq="Groq · gpt-oss-120b",
                 groqs="remote AI: writing", gh="GitHub Pages", ghs="report .md + .json", app="PWA app", apps="phone, offline",
                 box="Old laptop · 8 GB · Ubuntu · Docker", lab="Architecture of the news monitor",
                 cap="Everything runs in Docker containers on an old laptop. n8n chains the steps, PostgreSQL keeps the memory, the local AI does the heavy lifting. Only the final writing goes to a free online service, then the result is published on GitHub Pages.")
    W, H = 800, 330
    def box(x, y, w, h, a, b, cls=None):
        r = (f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill-opacity=".18"/>' if cls else '')
        r += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="none" stroke="currentColor" stroke-opacity=".55" stroke-width="1.5"/>'
        r += f'<text class="lbl" x="{x+w/2}" y="{y+h/2-4}" text-anchor="middle" font-weight="600">{a}</text><text class="lbl" x="{x+w/2}" y="{y+h/2+14}" text-anchor="middle" opacity=".75">{b}</text>'
        return r
    def arr(x1, y1, x2, y2):
        return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="currentColor" stroke-opacity=".6" stroke-width="1.8" marker-end="url(#vwah1)"/>'
    g = _VW_AH('vwah1')
    g += '<rect x="196" y="12" width="400" height="262" rx="12" fill="none" stroke="currentColor" stroke-opacity=".35" stroke-dasharray="6 5"/>'
    g += f'<text class="lbl" x="396" y="296" text-anchor="middle" opacity=".75">{t["box"]}</text>'
    g += box(2, 110, 184, 58, t['src'], t['srcs'])
    g += box(212, 110, 150, 58, t['n8n'], t['n8ns'], 'c1')
    g += box(400, 32, 186, 58, t['pg'], t['pgs'], 'c2')
    g += box(400, 190, 186, 58, t['oll'], t['olls'], 'c3')
    g += box(614, 32, 184, 58, t['groq'], t['groqs'], 'c4')
    g += box(614, 150, 184, 58, t['gh'], t['ghs'])
    g += box(614, 262, 184, 58, t['app'], t['apps'])
    g += arr(186, 139, 210, 139) + arr(362, 124, 398, 70) + arr(362, 154, 398, 212)
    g += '<path d="M287 110 V22 H600 V61 H612" fill="none" stroke="currentColor" stroke-opacity=".6" stroke-width="1.8" stroke-linejoin="round" marker-end="url(#vwah1)"/>'  # n8n -> Groq, routed above PostgreSQL
    g += arr(362, 146, 612, 178) + arr(706, 208, 706, 260)
    return _vw_fig(_vw_svg(W, H, t['lab'], g), t['cap'], wide=True)

# ---- Veille : sources équilibrées (gaufre)
def chart_vw_sources(lang):
    if lang == 'fr':
        reg = ['Am. du Sud', 'Afrique', 'Océanie', 'Moyen-Orient', 'Asie', 'Am. N. et C.', 'Europe', 'Monde']
        leg = ['Google News thématique (4 par région)', 'Médias locaux via Google News (9)', 'GDELT, 2 pays par région', 'Sources mondiales (USGS, Crisis Group…)']
        lab = "Répartition des 117 sources par région et par type"
        cap = "Chaque carré est une source. Les sept régions ont exactement le même poids (15 sources), pour qu'une actualité africaine ou océanienne ait autant de chances d'entrer qu'une actualité européenne. Les médias locaux, majoritaires, évitent de ne voir le monde qu'à travers les grandes agences."
    else:
        reg = ['S. America', 'Africa', 'Oceania', 'Middle East', 'Asia', 'N. & C. Am.', 'Europe', 'World']
        leg = ['Thematic Google News (4 per region)', 'Local media via Google News (9)', 'GDELT, 2 countries per region', 'Global sources (USGS, Crisis Group…)']
        lab = "117 sources by region and type"
        cap = "Each square is one source. The seven regions carry exactly the same weight (15 sources), so African or Oceanian news is as likely to get in as European news. Local media, the majority, avoid seeing the world only through the big agencies."
    W, H, cs, gp = 660, 290, 18, 4
    g = ''
    for i, r in enumerate(reg):
        x = 20 + i * 80
        cells = ['c4'] * 12 if i == 7 else ['c1'] * 4 + ['c2'] * 9 + ['c3'] * 2
        for k, c in enumerate(cells):
            col, row = k % 3, k // 3
            g += f'<rect class="{c}" x="{x + col*(cs+gp)}" y="{150 - row*(cs+gp)}" width="{cs}" height="{cs}" rx="3"/>'
        g += f'<text class="lbl" x="{x + 31}" y="190" text-anchor="middle" font-size="11.5">{r}</text>'
        g += f'<text class="lbl" x="{x + 31}" y="{150 - (len(cells)-1)//3*(cs+gp) - 10}" text-anchor="middle" font-weight="600">{len(cells)}</text>'
    for k, (c, txt) in enumerate(zip(['c1', 'c2', 'c3', 'c4'], leg)):
        x = 20 + (k % 2) * 320; y = 222 + (k // 2) * 26
        g += f'<rect class="{c}" x="{x}" y="{y-11}" width="14" height="14" rx="3"/><text class="lbl" x="{x+22}" y="{y}">{txt}</text>'
    return _vw_fig(_vw_svg(W, H, lab, g), cap, wide=True)

# ---- Veille : entonnoir (plafonds par nuit)
def chart_vw_funnel(lang):
    if lang == 'fr':
        rows = [("Articles notés par l'IA locale", 910, '130 par région, par lots de 8', 'c2'), ('Articles résumés en français', 133, '19 par région, note ≥ 6/10', 'c3'), ('Réellement résumés (moyenne)', 18, '212 articles en 12 nuits', 'c1'), ('Rapport publié', 1, 'articles regroupés en événements', 'c4')]
        lab = "Plafonds d'articles à chaque étape d'une nuit"; cap = "Les deux premières barres sont des plafonds fixés par les quotas. La barre « réellement résumés » vient des rapports publiés : le plafond de 133 n'est jamais atteint, c'est le seuil de pertinence qui fait l'essentiel du tri. La surface des barres est proportionnelle au nombre d'articles."
    else:
        rows = [('Articles scored by the local AI', 910, '130 per region, in batches of 8', 'c2'), ('Articles summarised in French', 133, '19 per region, score ≥ 6/10', 'c3'), ('Actually summarised (average)', 18, '212 articles over 12 nights', 'c1'), ('Published report', 1, 'articles grouped into events', 'c4')]
        lab = "Article caps at each step of one night"; cap = "The first two bars are caps set by the quotas. The “actually summarised” bar comes from the published reports: the 133 cap is never reached, the relevance threshold does most of the sorting. Bar area is proportional to the number of articles."
    W, H = 640, 260
    g = ''
    for i, (n, v, s, c) in enumerate(rows):
        y = 14 + i * 60; w = max(10, 600 * _vw_m.sqrt(v / 910))
        x = 320 - w / 2
        g += f'<rect class="{c}" x="{x:.1f}" y="{y}" width="{w:.1f}" height="32" rx="5"/>'
        g += f'<text class="lbl" x="320" y="{y+48}" text-anchor="middle" font-size="11.5" opacity=".8">{n} · {s}</text>'
        g += f'<text class="lbl" x="{x + w + 10:.1f}" y="{y+21}" font-weight="700">{"≈ " if i == 2 else ""}{_vw_fmt(v, lang)}</text>'
    return _vw_fig(_vw_svg(W, H, lab, g), cap)

# ---- Veille : la nuit en chronologie
def chart_vw_night(lang):
    if lang == 'fr':
        st = [('Collecte', 22.5, 22.6, 'c1', 'quelques minutes'), ('Préfiltrage', 22 + 50/60, 22 + 50/60 + 10010/3600, 'c2', '910 articles × 11 s ≈ 2 h 47'),
              ('Résumés', 26.5, 26.5 + 5719/3600, 'c3', '133 articles × 43 s ≈ 1 h 35'), ('Rapport', 30, 30.2, 'c4', "8 appels, 65 s d'écart")]
        lab = "Déroulé d'une nuit de veille"; fin = "le tri doit finir avant 02h30"; marge = "marge ≈ 50 min"
        cap = "Les quotas ne sont pas arbitraires : ils sortent de ce calcul, fait dans le pire cas où tous les plafonds sont atteints. Le PC met environ 11 s à noter un article et 43 s à en résumer un. Le préfiltrage finit vers 01h40, avant le début des résumés à 02h30, et tout est fini vers 04h05, bien avant le rapport de 06h00."
        hr = lambda h: f'{int(h)%24:02d}h'
    else:
        st = [('Collection', 22.5, 22.6, 'c1', 'a few minutes'), ('Pre-filter', 22 + 50/60, 22 + 50/60 + 10010/3600, 'c2', '910 articles × 11 s ≈ 2 h 47'),
              ('Summaries', 26.5, 26.5 + 5719/3600, 'c3', '133 articles × 43 s ≈ 1 h 35'), ('Report', 30, 30.2, 'c4', '8 calls, 65 s apart')]
        lab = "Timeline of one night"; fin = "pre-filter must end by 2:30 am"; marge = "≈ 50 min margin"
        cap = "The quotas are not arbitrary: they come from this calculation, done for the worst case where every cap is reached. The laptop takes about 11 s to score an article and 43 s to summarise one. Pre-filtering ends around 1:40 am, before summaries start at 2:30 am, and everything is done around 4:05 am, well before the 6:00 am report."
        hr = lambda h: f'{(int(h)%24-1)%12+1} {"pm" if 12 <= int(h)%24 else "am"}'
    W, x0, x1, top, rh = 700, 120, 690, 34, 56
    H = top + 4 * rh + 30
    X = lambda h: x0 + (h - 22) / 9 * (x1 - x0)
    g = ''
    for h in range(22, 32):
        g += f'<line class="grid" x1="{X(h):.1f}" x2="{X(h):.1f}" y1="{top-8}" y2="{top+4*rh}"/><text class="lbl" x="{X(h):.1f}" y="{top-14}" text-anchor="middle">{hr(h)}</text>'
    for i, (n, a, b, c, note) in enumerate(st):
        y = top + i * rh + 6
        g += f'<text class="lbl" x="{x0-12}" y="{y+15}" text-anchor="end" font-weight="600">{n}</text>'
        g += f'<rect class="{c}" x="{X(a):.1f}" y="{y}" width="{max(6, X(b)-X(a)):.1f}" height="20" rx="4"/>'
        end = i == 3
        g += f'<text class="lbl" x="{(X(b) if end else X(a)):.1f}" y="{y+38}" text-anchor="{"end" if end else "start"}" opacity=".85">{note}</text>'
    xf = X(26.5)
    g += f'<line x1="{xf:.1f}" x2="{xf:.1f}" y1="{top-4}" y2="{top+4*rh+4}" stroke="currentColor" stroke-dasharray="4 3" stroke-opacity=".7"/>'
    g += f'<text class="lbl" x="{xf:.1f}" y="{top+4*rh+22}" text-anchor="middle" opacity=".85">{fin}</text>'
    e = 22 + 50/60 + 10010/3600; ym = top + rh + 6 + 10
    g += f'<line x1="{X(e)+3:.1f}" x2="{xf-3:.1f}" y1="{ym}" y2="{ym}" stroke="currentColor" stroke-opacity=".7" stroke-width="1.5"/>'
    g += f'<text class="lbl" x="{(X(e)+xf)/2:.1f}" y="{ym-16}" text-anchor="middle" font-weight="600">{marge}</text>'
    return _vw_fig(_vw_svg(W, H, lab, g), cap, wide=True)

# ---- Veille : machine à états
def chart_vw_states(lang):
    if lang == 'fr':
        n = dict(new='nouveau', kept='retenu', rej='rejete', sum='resume', err='erreur')
        e = dict(a='note ≥ 6', b='note < 6', c='résumé + extraction', d='échec répété')
        lab = "Cycle de vie d'un article dans la base"; cap = "Chaque article porte un statut dans PostgreSQL. Une étape ne prend que les articles dans « son » statut et les fait avancer : si une étape plante ou manque de temps, la nuit suivante reprend exactement là où elle s'était arrêtée, sans rien traiter deux fois."
    else:
        n = dict(new='nouveau', kept='retenu', rej='rejete', sum='resume', err='erreur')
        e = dict(a='score ≥ 6', b='score < 6', c='summary + extraction', d='repeated failure')
        lab = "Life cycle of an article in the database"; cap = "Each article carries a status in PostgreSQL (new, kept, rejected, summarised, error). A step only takes articles in “its” status and moves them forward: if a step crashes or runs out of time, the next night picks up exactly where it stopped, without processing anything twice."
    W, H = 640, 200
    def node(x, y, t, cls):
        return (f'<rect class="{cls}" x="{x}" y="{y}" width="110" height="40" rx="20" fill-opacity=".2"/>'
                f'<rect x="{x}" y="{y}" width="110" height="40" rx="20" fill="none" stroke="currentColor" stroke-opacity=".55" stroke-width="1.5"/>'
                f'<text class="lbl" x="{x+55}" y="{y+25}" text-anchor="middle" font-weight="600" font-family="IBM Plex Mono,monospace">{t}</text>')
    def arr(x1, y1, x2, y2, t, dy=-8):
        return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="currentColor" stroke-opacity=".6" stroke-width="1.8" marker-end="url(#vwah2)"/>'
                f'<text class="lbl" x="{(x1+x2)/2}" y="{(y1+y2)/2+dy}" text-anchor="middle" font-size="11">{t}</text>')
    g = _VW_AH('vwah2')
    g += node(10, 70, n['new'], 'c1') + node(240, 20, n['kept'], 'c2') + node(240, 130, n['rej'], 'c4') + node(500, 20, n['sum'], 'c3') + node(500, 130, n['err'], 'c4')
    g += arr(120, 82, 238, 44, e['a'], -10) + arr(120, 100, 238, 148, e['b'], 18)
    g += arr(350, 40, 498, 40, e['c']) + arr(350, 52, 498, 140, e['d'], 22)
    return _vw_fig(_vw_svg(W, H, lab, g), cap)

# ---- Veille : 12 nuits publiées (articles résumés et événements)
_VW_DAYS = [('23/11', 10, 5), ('26/11', 8, 6), ('28/11', 14, 10), ('29/11', 12, 11), ('30/11', 14, 12), ('01/12', 19, 13),
            ('02/12', 16, 15), ('03/12', 27, 21), ('04/12', 26, 21), ('05/12', 16, 15), ('06/12', 26, 15), ('07/12', 24, 16)]

def chart_vw_days(lang):
    if lang == 'fr':
        la, le, lab = 'Articles résumés', 'Événements publiés', "Articles résumés et événements publiés, nuit par nuit"
        cap = "Les 12 rapports publiés entre le 23 novembre et le 7 décembre 2026 (certaines nuits n'ont pas de rapport publié). Le volume moyen double entre la première et la deuxième semaine. En moyenne, 1,3 article résumé pour un événement : la plupart des événements ne reposent que sur une source."
        days = [d for d, _, _ in _VW_DAYS]
    else:
        la, le, lab = 'Articles summarised', 'Events published', "Articles summarised and events published, night by night"
        cap = "The 12 reports published between 23 November and 7 December 2026 (some nights have no published report). Average volume doubles between the first and second week. On average, 1.3 summarised articles per event: most events rest on a single source."
        days = [f'{d[3:]}/{d[:2]}' for d, _, _ in _VW_DAYS]
    W, H, x0, x1, y0, y1 = 660, 300, 50, 640, 250, 30
    Y = lambda v: y0 - v / 30 * (y0 - y1)
    bw = (x1 - x0) / len(_VW_DAYS)
    g = ''
    for v in range(0, 31, 10):
        g += f'<line class="grid" x1="{x0}" x2="{x1}" y1="{Y(v):.1f}" y2="{Y(v):.1f}"/><text class="lbl" x="{x0-8}" y="{Y(v)+4:.1f}" text-anchor="end">{v}</text>'
    for i, ((_, a, e), d) in enumerate(zip(_VW_DAYS, days)):
        x = x0 + i * bw + bw * 0.14; w = bw * 0.34
        g += f'<rect class="c2" x="{x:.1f}" y="{Y(a):.1f}" width="{w:.1f}" height="{y0-Y(a):.1f}" rx="2"><title>{la} : {a}</title></rect>'
        g += f'<rect class="c3" x="{x+w+2:.1f}" y="{Y(e):.1f}" width="{w:.1f}" height="{y0-Y(e):.1f}" rx="2"><title>{le} : {e}</title></rect>'
        g += f'<text class="lbl" x="{x+w:.1f}" y="{y0+18}" text-anchor="middle" font-size="11">{d}</text>'
    g += f'<line class="axis" x1="{x0}" x2="{x1}" y1="{y0}" y2="{y0}"/>'
    g += f'<rect class="c2" x="{x0+10}" y="{y1-22}" width="12" height="12" rx="2"/><text class="lbl" x="{x0+28}" y="{y1-12}">{la}</text>'
    g += f'<rect class="c3" x="{x0+190}" y="{y1-22}" width="12" height="12" rx="2"/><text class="lbl" x="{x0+208}" y="{y1-12}">{le}</text>'
    return _vw_fig(_vw_svg(W, H, lab, g), cap, wide=True)

# ---- barres horizontales génériques
def _vw_hbars(rows, total, lab, cap, hl=None, unit=''):
    W = 640; rh = 30; x0 = 200; x1 = 560
    H = 14 + rh * len(rows)
    mx = max(v for _, v in rows)
    g = ''
    for i, (n, v) in enumerate(rows):
        y = 8 + i * rh; w = max(2, (x1 - x0) * v / mx)
        c = 'c1' if (hl is None or i in hl) else 'c2'
        g += f'<text class="lbl" x="{x0-10}" y="{y+15}" text-anchor="end">{n}</text>'
        g += f'<rect class="{c}" x="{x0}" y="{y}" width="{w:.1f}" height="20" rx="3"/>'
        g += f'<text class="lbl" x="{x0+w+8:.1f}" y="{y+15}" font-weight="600">{v}<tspan font-weight="400" opacity=".7"> · {round(100*v/total)} %</tspan></text>'
    return _vw_fig(_vw_svg(W, H, lab, g), cap)

def chart_vw_regions(lang):
    if lang == 'fr':
        rows = [('Europe', 41), ('Moyen-Orient', 38), ('Afrique', 21), ('Am. du Nord et centrale', 20), ('Amérique du Sud', 19), ('Asie', 14), ('Océanie', 7)]
        return _vw_hbars(rows, 160, "Événements publiés par région", "Les 160 événements des 12 rapports, par région. Toutes les régions ont pourtant 15 sources chacune : à sources égales, l'Europe et le Moyen-Orient produisent cinq à six fois plus d'événements jugés pertinents que l'Océanie. L'équilibre des sources donne à chaque région sa chance, il ne force pas l'équilibre des résultats.")
    rows = [('Europe', 41), ('Middle East', 38), ('Africa', 21), ('North & Central America', 20), ('South America', 19), ('Asia', 14), ('Oceania', 7)]
    return _vw_hbars(rows, 160, "Events published by region", "The 160 events from the 12 reports, by region. Every region has 15 sources: with equal sources, Europe and the Middle East produce five to six times more relevant events than Oceania. Balanced sources give each region a chance; they do not force balanced results.")

def chart_vw_themes(lang):
    if lang == 'fr':
        rows = [('Instabilité politique', 79), ('Économie et secteurs', 27), ('Tourisme', 22), ('Sécurité et conflits', 15), ('Autre', 10), ('Santé', 4), ('Catastrophes et climat', 3)]
        return _vw_hbars(rows, 160, "Événements publiés par thème", "Près d'un événement sur deux relève de l'instabilité politique (grèves, crises gouvernementales, manifestations). Les catastrophes naturelles restent rares sur la période, ce qui reflète l'actualité des deux semaines mais aussi le choix des flux.", hl={0})
    rows = [('Political instability', 79), ('Economy and sectors', 27), ('Tourism', 22), ('Security and conflict', 15), ('Other', 10), ('Health', 4), ('Disasters and climate', 3)]
    return _vw_hbars(rows, 160, "Events published by topic", "Almost one event in two is about political instability (strikes, government crises, protests). Natural disasters are rare over the period, which reflects those two weeks of news but also the choice of feeds.", hl={0})

def chart_vw_quality(lang):
    if lang == 'fr':
        t = dict(g="Gravité attribuée (1 à 5)", s="Sources par événement", lab="Deux indicateurs de qualité sur 160 événements",
                 cap="À gauche, la gravité notée par l'IA locale : 158 événements sur 160 reçoivent un 3, la note « du milieu ». Seuls l'attaque de Kiev (5) et une manifestation à Taipei (2) y échappent. À droite, le nombre de sources qui confirment chaque événement : 79 % n'en ont qu'une. Ces deux chiffres disent où le système doit progresser.")
    else:
        t = dict(g="Severity assigned (1 to 5)", s="Sources per event", lab="Two quality indicators over 160 events",
                 cap="Left, the severity scored by the local AI: 158 of 160 events get a 3, the “middle” score. Only the attack on Kyiv (5) and a protest in Taipei (2) escape it. Right, the number of sources confirming each event: 79% have only one. These two numbers show where the system must improve.")
    W, H = 660, 230
    def panel(ox, title, rows, hl):
        mx = max(v for _, v in rows); r = f'<text class="lbl" x="{ox}" y="18" font-weight="600">{title}</text>'
        for i, (n, v) in enumerate(rows):
            y = 34 + i * 36; w = max(3, 220 * v / mx)
            r += f'<text class="lbl" x="{ox+14}" y="{y+16}" text-anchor="end">{n}</text>'
            r += f'<rect class="{"c1" if i == hl else "c2"}" x="{ox+24}" y="{y}" width="{w:.1f}" height="22" rx="3"/>'
            r += f'<text class="lbl" x="{ox+32+w:.1f}" y="{y+16}" font-weight="600">{v}</text>'
        return r
    g = panel(10, t['g'], [('1', 0), ('2', 1), ('3', 158), ('4', 0), ('5', 1)], 2)
    g += panel(345, t['s'], [('1', 126), ('2', 22), ('3', 7), ('4', 4), ('5', 1)], 0)
    return _vw_fig(_vw_svg(W, H, t['lab'], g), t['cap'], wide=True)

P.append(dict(slug='veille-mondiale', img='veille-carte.jpg', fit='cover',
 fr=dict(tag='Projet personnel', title='Veille mondiale automatisée',
   card="Un vieux PC lit 117 sources chaque nuit, une petite IA locale trie et résume, et un rapport est publié au réveil. Expliqué étape par étape, avec les vraies données.",
   carto=[('Sources','117'),('Régions','7'),('Coût','0 €')],
   eyebrow='Projet personnel · auto-hébergement et IA locale',
   lead="Chaque nuit, un ancien PC portable lit 117 sources du monde entier, fait trier et résumer les articles par une IA qui tourne sur place, et publie au matin un rapport et une appli mobile. Sans abonnement et sans carte bancaire.",
   facts=[('Serveur','Ancien PC portable, 8 Go, Ubuntu'),('Orchestration','n8n · Docker Compose'),('Données','PostgreSQL 16'),('IA','Ollama qwen2.5:3b · Groq')],
   body=[('En bref', """<div class="tldr"><p>Suivre l'actualité mondiale demande de lire des centaines d'articles par jour, dans des dizaines de langues. J'ai voulu confier ce travail à une machine que je possédais déjà : un vieux PC portable de 8 Go de RAM, sans carte graphique.</p><p>Le système fonctionne comme une chaîne de montage nocturne en <strong>4 étapes</strong> : collecter, trier, résumer, rédiger. Une base de données suit chaque article d'une étape à l'autre, une petite IA locale fait le tri et les résumés, et un grand modèle en ligne gratuit rédige la synthèse finale. Le point clé de la conception est un <strong>budget de temps</strong> : tout doit tenir entre 22h30 et 6h00 sur une machine lente.</p><p>Plus bas, les chiffres réels des 12 premiers rapports publiés montrent ce qui marche et ce qui reste à améliorer.</p></div>
<div class="kpis"><div><b>117</b><span>sources, 15 par région</span></div><div><b>4</b><span>étapes automatiques chaque nuit</span></div><div><b>160</b><span>événements publiés en 12 rapports</span></div><div><b>0 €</b><span>de coût de fonctionnement, hors électricité</span></div></div>"""),
         ("Poser le besoin", """<p class="kicker">Étape 1</p><p>Le but est de savoir, chaque matin, ce qui s'est passé dans le monde pendant les dernières 24 heures sur six thèmes : instabilité politique, sécurité et conflits, secteurs économiques menacés, tourisme, catastrophes et santé. Je voulais deux sorties distinctes :</p>
<ul><li><strong>Un fichier JSON compact</strong>, structuré et stockable, pensé pour être relu par une autre IA ou par un programme ;</li><li><strong>Un résumé lisible par un humain</strong>, publié sur un site et dans une appli de téléphone.</li></ul>
<p>Trois contraintes cadrent tout le reste : utiliser le matériel déjà disponible, ne rien payer, et ne pas dépendre d'un seul pays ou d'une seule agence de presse.</p>
<div class="note"><p><strong>Pour comprendre.</strong> Ces contraintes se contredisent en partie. Une IA performante demande une grosse machine ou un service payant. Le projet consiste donc surtout à trouver où placer chaque tâche : ce qui est long mais simple sur la machine locale, ce qui est court mais exigeant chez un service gratuit en ligne.</p></div>"""),
         ("Choisir l'architecture", """<p class="kicker">Étape 2</p><p>Le serveur est un ancien PC portable sous Ubuntu, branché en Ethernet à la box et accessible à distance par Tailscale, sans ouvrir de port sur Internet. Tous les logiciels tournent dans des conteneurs Docker décrits dans un seul fichier, ce qui permet de tout réinstaller en une commande.</p>""" + chart_vw_archi('fr') + """<ul><li><strong>n8n</strong> est un outil d'automatisation visuel : chaque étape est un « workflow » déclenché à heure fixe.</li><li><strong>PostgreSQL</strong> est la mémoire du système : sources, articles, événements et rapports.</li><li><strong>Ollama</strong> fait tourner sur place le modèle <strong>Qwen2.5 3B</strong> (environ 3 milliards de paramètres, plus de 29 langues comprises). C'est un « petit » modèle, assez léger pour un PC sans carte graphique.</li><li><strong>Groq</strong> donne accès gratuitement à <strong>gpt-oss-120b</strong>, un modèle près de 40 fois plus gros, mais avec des quotas stricts. Il ne sert qu'à la rédaction finale.</li></ul>"""),
         ("Choisir des sources équilibrées", """<p class="kicker">Étape 3</p><p>Si l'on prend simplement les grands médias, on voit le monde depuis l'Europe et l'Amérique du Nord. J'ai donc imposé la même règle à chacune des sept régions : 15 sources, réparties en trois familles.</p>""" + chart_vw_sources('fr') + """<ul><li><strong>4 recherches Google News thématiques</strong> par région, limitées aux dernières 24 h (paramètre <code>when:1d</code>), dans la langue et l'édition locales ;</li><li><strong>9 médias locaux</strong>, interrogés via Google News avec l'opérateur <code>site:</code> ;</li><li><strong>2 pays suivis par GDELT</strong>, une base qui surveille la presse mondiale et traduit automatiquement 65 langues.</li></ul>
<p>Douze sources « Monde » complètent l'ensemble, dont le flux des séismes de l'USGS et l'International Crisis Group. Reddit a été essayé puis abandonné, car il bloque les accès automatiques.</p>"""),
         ("Étape A : collecter sans doublons", """<p class="kicker">Étape 4 · 22h30</p><p>Le premier workflow télécharge tous les flux, poliment : une requête toutes les 1,5 s pour les flux RSS, une toutes les 15 s pour GDELT, qui renvoie souvent l'erreur 429 « trop de requêtes ». Il garde les articles des dernières 24 heures, retire les doublons et enregistre les autres avec le statut <code>nouveau</code>.</p>
<div class="note"><p><strong>Pour comprendre.</strong> Une même dépêche est reprise par dix journaux avec des liens différents. Le dédoublonnage ne se fait donc pas seulement sur l'adresse : le titre est aussi ramené à une forme standard, et la base refuse deux articles au même titre normalisé. C'est une contrainte <code>UNIQUE</code> dans PostgreSQL, donc le doublon est rejeté par la base elle-même, pas par du code qui pourrait l'oublier.</p></div>"""),
         ("Étape B : faire trier par une petite IA", """<p class="kicker">Étape 5 · 22h50</p><p>Des centaines d'articles arrivent chaque nuit, mais la plupart ne concernent pas les six thèmes. Le deuxième workflow demande à l'IA locale de noter la pertinence de chaque article de 0 à 10, par lots de 8. À 6 ou plus, l'article passe à <code>retenu</code>, sinon à <code>rejete</code>.</p>
<ul><li><strong>Température 0</strong> : le modèle donne toujours la réponse la plus probable, donc le même article reçoit la même note d'une nuit à l'autre.</li><li><strong>Sortie JSON imposée</strong> : la réponse est un objet structuré, lisible directement par le programme, et non une phrase à interpréter.</li><li><strong>Quota de 130 articles par région</strong> : une région très bavarde ne peut pas monopoliser le temps de calcul.</li></ul>""" + chart_vw_funnel('fr')),
         ("Dimensionner la nuit", """<p class="kicker">Étape 6</p><p>C'est le cœur du travail d'ingénieur sur ce projet. Le PC est lent : il met environ <strong>11 s</strong> pour noter un article et <strong>43 s</strong> pour en résumer un. Les étapes se lancent à heure fixe, donc si le tri déborde après 02h30, il entre en concurrence avec les résumés pour le même processeur.</p>
<p>On raisonne donc comme pour un budget, dans le pire cas où tous les quotas sont atteints :</p>
<ul><li>tri : 7 régions × 130 articles × 11 s = 10 010 s, soit <strong>2 h 47</strong>. Lancé à 22h50, il finit vers 01h37 ;</li><li>résumés : 7 régions × 19 articles × 43 s = 5 719 s, soit <strong>1 h 35</strong>. Lancés à 02h30, ils finissent vers 04h05 ;</li><li>rapport à 06h00, il reste près de 2 heures de marge.</li></ul>""" + chart_vw_night('fr') + """<div class="note"><p><strong>Pour comprendre.</strong> Les quotas de 130 et 19 ne sont pas choisis au hasard : on part du temps disponible et du temps par article, et on en déduit combien d'articles on peut se permettre. C'est le même raisonnement que pour dimensionner un moteur à partir du couple demandé.</p></div>"""),
         ("Étape C : résumer, extraire, regrouper", """<p class="kicker">Étape 7 · 02h30</p><p>Pour chaque article retenu, le troisième workflow télécharge la page, en garde les 450 premiers mots et demande à l'IA locale un résumé en français. Dans la même réponse, l'IA extrait des champs structurés : le thème, les pays concernés, les secteurs touchés, une gravité de 1 à 5 et une tendance (nouveau, aggravation, apaisement, stable).</p>
<p>Les articles sont ensuite regroupés en <strong>événements</strong> : tous ceux qui portent sur le même pays et le même thème le même jour forment un seul événement, avec la gravité maximale et le nombre de sources.</p>""" + chart_vw_states('fr') + """<div class="note"><p><strong>Pour comprendre.</strong> Utiliser la base de données comme une « machine à états » rend le système robuste sans effort. Si le PC redémarre en pleine nuit, rien n'est perdu : chaque article sait où il en est, et l'étape suivante reprend les articles dans le bon statut. Un compteur de tentatives envoie en <code>erreur</code> ceux qui échouent plusieurs fois, pour qu'ils ne bloquent pas la file.</p></div>"""),
         ("Étape D : rédiger et publier", """<p class="kicker">Étape 8 · 06h00</p><p>Le dernier workflow construit d'abord un JSON <strong>sans IA</strong>, directement depuis la base : statistiques, pays en alerte, secteurs menacés, liste des événements. Ces chiffres sont donc exacts par construction.</p>
<p>Ensuite seulement, gpt-oss-120b rédige le texte : un paragraphe par région, puis la synthèse « En bref » et le point tourisme. L'offre gratuite de Groq limite ce modèle à 30 requêtes et 8 000 tokens par minute, et 1 000 requêtes par jour. Chaque appel pouvant approcher la limite de tokens, une pause de <strong>65 s</strong> sépare les 8 appels : la fenêtre d'une minute est toujours remise à zéro. Si Groq ne répond pas, un rapport de secours est généré sans IA, pour qu'il y ait toujours une publication.</p>
<p>Le rapport en Markdown et le JSON sont envoyés sur GitHub par son API, avec un jeton limité à ce seul dépôt. GitHub Pages les publie, et une appli web installable (PWA) les affiche en trois onglets : l'actualité du jour, une carte du monde et les tendances sur 7 jours. Elle garde les 14 derniers rapports pour fonctionner hors connexion. <a href="https://simaxbond.github.io/veille-nuit/app/">Ouvrir l'appli</a> · <a href="https://github.com/SiMaxBond/veille-nuit">voir les rapports et les données</a>.</p>"""),
         ('FIGS', [('veille-carte.jpg','Onglet Carte : pays concernés, colorés selon la gravité.'),('veille-aujourdhui.jpg',"Onglet Aujourd'hui : synthèse « En bref » et événements filtrables.")]),
         ("Lire les résultats", """<p class="kicker">Étape 9</p><p>Les données publiées permettent de juger le système sur pièces. Entre le 23 novembre et le 7 décembre 2026, 12 rapports ont été publiés, avec 212 articles résumés regroupés en 160 événements.</p>""" + chart_vw_days('fr') + chart_vw_regions('fr') + """<p>Ce graphique corrige une idée intuitive : donner le même nombre de sources à chaque région ne suffit pas à obtenir le même nombre d'événements. Le tri par pertinence garde ce qui touche les six thèmes, et l'actualité européenne et moyen-orientale en fournit davantage sur la période.</p>""" + chart_vw_themes('fr')),
         ("Regarder les limites en face", """<p class="kicker">Étape 10</p><p>Un système automatique se juge aussi sur ses erreurs. Trois défauts ressortent clairement des données.</p>""" + chart_vw_quality('fr') + """<ul><li><strong>La gravité ne discrimine pas.</strong> Un modèle de 3 milliards de paramètres, à qui l'on demande une note de 1 à 5, répond presque toujours 3, la valeur « sûre ». Le champ existe mais n'aide pas encore à trier. Le seul 5 de la période, l'attaque russe sur le centre de Kiev, montre que le modèle réagit aux cas extrêmes.</li><li><strong>Le regroupement est trop grossier.</strong> La clé « jour, pays, thème » met dans le même événement des faits sans rapport : le 7 décembre, une grève des transports lyonnais et une grève des pompiers de Haute-Garonne partagent un événement, car tous deux sont en France et classés « instabilité politique ».</li><li><strong>L'extraction peut se tromper.</strong> Le même jour, un article sur le Hamas a été rattaché à l'Afrique du Sud. Le secteur « transport » est aussi attribué à 122 événements sur 160, bien plus que la réalité.</li></ul>
<div class="note"><p><strong>Pistes d'amélioration.</strong> Faire noter la gravité par le grand modèle à l'étape du rapport, avec une grille d'exemples par niveau. Regrouper les articles par similarité de sens (des « embeddings ») plutôt que par une clé fixe. Faire vérifier le pays par une règle simple : il doit apparaître dans le titre ou le texte.</p></div>"""),
         ('Conclusion', """<div class="conclusion"><p>Avec un PC de récupération et des services gratuits, la chaîne tourne seule chaque nuit et publie un rapport lisible au réveil. Ce que ce projet m'a appris va au-delà de l'IA : <strong>dimensionner un système à partir d'un budget de temps</strong>, confier l'état à la base de données pour qu'une panne ne casse rien, et répartir le travail entre une petite IA locale, lente mais gratuite et illimitée, et un grand modèle distant, rapide mais rationné.</p><p>Les chiffres publiés montrent aussi la limite d'un petit modèle : il trie et résume bien, mais il juge mal la gravité et regroupe trop large. C'est le prochain chantier.</p></div>""")],
   skills=['Automatisation','Bases de données','IA locale','Dimensionnement','Auto-hébergement','Développement web']),
 en=dict(tag='Personal project', title='Automated world news monitor',
   card="An old laptop reads 117 sources every night, a small local AI sorts and summarises, and a report is out by morning. Explained step by step, with real data.",
   carto=[('Sources','117'),('Regions','7'),('Cost','€0')],
   eyebrow='Personal project · self-hosting and local AI',
   lead="Every night, an old laptop reads 117 sources from around the world, has an AI running on the machine itself sort and summarise the articles, and publishes a report and a mobile app by morning. No subscription, no credit card.",
   facts=[('Server','Old laptop, 8 GB, Ubuntu'),('Orchestration','n8n · Docker Compose'),('Data','PostgreSQL 16'),('AI','Ollama qwen2.5:3b · Groq')],
   body=[('In short', """<div class="tldr"><p>Following world news means reading hundreds of articles a day in dozens of languages. I wanted a machine I already owned to do it: an old laptop with 8 GB of RAM and no graphics card.</p><p>The system works like an overnight assembly line in <strong>4 steps</strong>: collect, sort, summarise, write. A database tracks each article from one step to the next, a small local AI does the sorting and summaries, and a large free online model writes the final overview. The key design idea is a <strong>time budget</strong>: everything must fit between 10:30 pm and 6:00 am on a slow machine.</p><p>Further down, real figures from the first 12 published reports show what works and what still needs work.</p></div>
<div class="kpis"><div><b>117</b><span>sources, 15 per region</span></div><div><b>4</b><span>automatic steps every night</span></div><div><b>160</b><span>events published in 12 reports</span></div><div><b>€0</b><span>running cost, apart from electricity</span></div></div>"""),
         ("Defining the need", """<p class="kicker">Step 1</p><p>The goal is to know, every morning, what happened in the world over the last 24 hours on six topics: political instability, security and conflict, threatened economic sectors, tourism, disasters and health. I wanted two separate outputs:</p>
<ul><li><strong>A compact JSON file</strong>, structured and storable, meant to be read by another AI or a program;</li><li><strong>A human-readable summary</strong>, published on a website and in a phone app.</li></ul>
<p>Three constraints frame everything else: use hardware I already had, pay nothing, and not depend on a single country or news agency.</p>
<div class="note"><p><strong>To understand.</strong> These constraints partly contradict each other. A capable AI needs a big machine or a paid service. So the project is mostly about deciding where each task goes: long but simple work on the local machine, short but demanding work on a free online service.</p></div>"""),
         ("Choosing the architecture", """<p class="kicker">Step 2</p><p>The server is an old laptop running Ubuntu, wired to the home router and reachable remotely through Tailscale, with no port opened to the Internet. All the software runs in Docker containers described in a single file, so the whole stack can be reinstalled with one command.</p>""" + chart_vw_archi('en') + """<ul><li><strong>n8n</strong> is a visual automation tool: each step is a “workflow” triggered at a fixed time.</li><li><strong>PostgreSQL</strong> is the system's memory: sources, articles, events and reports.</li><li><strong>Ollama</strong> runs the <strong>Qwen2.5 3B</strong> model locally (about 3 billion parameters, over 29 languages). It is a “small” model, light enough for a laptop without a graphics card.</li><li><strong>Groq</strong> gives free access to <strong>gpt-oss-120b</strong>, a model almost 40 times larger, but with strict quotas. It is only used for the final writing.</li></ul>"""),
         ("Choosing balanced sources", """<p class="kicker">Step 3</p><p>If you only take the big outlets, you see the world from Europe and North America. So I applied the same rule to each of the seven regions: 15 sources, in three families.</p>""" + chart_vw_sources('en') + """<ul><li><strong>4 thematic Google News searches</strong> per region, limited to the last 24 hours (the <code>when:1d</code> parameter), in the local language and edition;</li><li><strong>9 local outlets</strong>, queried through Google News with the <code>site:</code> operator;</li><li><strong>2 countries followed through GDELT</strong>, a database that monitors the world's press and machine-translates 65 languages.</li></ul>
<p>Twelve “World” sources complete the set, including the USGS earthquake feed and the International Crisis Group. Reddit was tried and dropped, because it blocks automated access.</p>"""),
         ("Step A: collecting without duplicates", """<p class="kicker">Step 4 · 10:30 pm</p><p>The first workflow downloads every feed, politely: one request every 1.5 s for RSS feeds, one every 15 s for GDELT, which often returns error 429 “too many requests”. It keeps articles from the last 24 hours, removes duplicates and stores the rest with the status <code>nouveau</code> (new).</p>
<div class="note"><p><strong>To understand.</strong> The same wire story is picked up by ten papers under different links. So de-duplication is not just on the address: the title is also reduced to a standard form, and the database refuses two articles with the same normalised title. It is a <code>UNIQUE</code> constraint in PostgreSQL, so the duplicate is rejected by the database itself, not by code that might forget to check.</p></div>"""),
         ("Step B: sorting with a small AI", """<p class="kicker">Step 5 · 10:50 pm</p><p>Hundreds of articles arrive every night, but most have nothing to do with the six topics. The second workflow asks the local AI to score each article's relevance from 0 to 10, in batches of 8. At 6 or above, the article moves to <code>retenu</code> (kept), otherwise to <code>rejete</code> (rejected).</p>
<ul><li><strong>Temperature 0</strong>: the model always gives its most likely answer, so the same article gets the same score from one night to the next.</li><li><strong>Forced JSON output</strong>: the answer is a structured object the program can read directly, not a sentence to interpret.</li><li><strong>Quota of 130 articles per region</strong>: a very talkative region cannot hog the computing time.</li></ul>""" + chart_vw_funnel('en')),
         ("Sizing the night", """<p class="kicker">Step 6</p><p>This is the core engineering work in the project. The laptop is slow: it takes about <strong>11 s</strong> to score an article and <strong>43 s</strong> to summarise one. Steps start at fixed times, so if sorting runs past 2:30 am, it competes with the summaries for the same processor.</p>
<p>So we reason as with a budget, in the worst case where every quota is reached:</p>
<ul><li>sorting: 7 regions × 130 articles × 11 s = 10,010 s, i.e. <strong>2 h 47</strong>. Started at 10:50 pm, it ends around 1:37 am;</li><li>summaries: 7 regions × 19 articles × 43 s = 5,719 s, i.e. <strong>1 h 35</strong>. Started at 2:30 am, they end around 4:05 am;</li><li>report at 6:00 am, with almost 2 hours to spare.</li></ul>""" + chart_vw_night('en') + """<div class="note"><p><strong>To understand.</strong> The quotas of 130 and 19 are not picked at random: you start from the time available and the time per article, and deduce how many articles you can afford. It is the same reasoning as sizing a motor from the required torque.</p></div>"""),
         ("Step C: summarising, extracting, grouping", """<p class="kicker">Step 7 · 2:30 am</p><p>For each kept article, the third workflow downloads the page, keeps the first 450 words and asks the local AI for a summary in French. In the same answer, the AI extracts structured fields: topic, countries involved, sectors affected, a severity from 1 to 5 and a trend (new, worsening, easing, stable).</p>
<p>Articles are then grouped into <strong>events</strong>: all those about the same country and topic on the same day form one event, with the highest severity and the number of sources.</p>""" + chart_vw_states('en') + """<div class="note"><p><strong>To understand.</strong> Using the database as a “state machine” makes the system robust for free. If the laptop reboots in the middle of the night, nothing is lost: each article knows where it stands, and the next step picks up the articles in the right status. A retry counter moves the ones that fail several times to <code>erreur</code>, so they do not block the queue.</p></div>"""),
         ("Step D: writing and publishing", """<p class="kicker">Step 8 · 6:00 am</p><p>The last workflow first builds a JSON file <strong>without AI</strong>, straight from the database: statistics, countries on alert, threatened sectors, list of events. These figures are therefore exact by construction.</p>
<p>Only then does gpt-oss-120b write the text: one paragraph per region, then the “In brief” overview and the tourism section. Groq's free plan limits this model to 30 requests and 8,000 tokens per minute, and 1,000 requests per day. Since each call can come close to the token limit, a <strong>65 s</strong> pause separates the 8 calls, so the one-minute window has always reset. If Groq does not answer, a fallback report is generated without AI, so there is always something published.</p>
<p>The Markdown report and the JSON are pushed to GitHub through its API, with a token restricted to that single repository. GitHub Pages publishes them, and an installable web app (PWA) shows them in three tabs: today's news, a world map and 7-day trends. It keeps the last 14 reports to work offline. <a href="https://simaxbond.github.io/veille-nuit/app/">Open the app</a> · <a href="https://github.com/SiMaxBond/veille-nuit">see the reports and data</a>.</p>"""),
         ('FIGS', [('veille-carte.jpg','Map tab: affected countries, coloured by severity.'),('veille-aujourdhui.jpg','Today tab: “In brief” overview and filterable events.')]),
         ("Reading the results", """<p class="kicker">Step 9</p><p>The published data lets us judge the system on evidence. Between 23 November and 7 December 2026, 12 reports were published, with 212 summarised articles grouped into 160 events.</p>""" + chart_vw_days('en') + chart_vw_regions('en') + """<p>This chart corrects an intuitive idea: giving each region the same number of sources is not enough to get the same number of events. Relevance sorting keeps what touches the six topics, and European and Middle Eastern news supplied more of it over the period.</p>""" + chart_vw_themes('en')),
         ("Facing the limits", """<p class="kicker">Step 10</p><p>An automated system is also judged by its mistakes. Three weaknesses stand out clearly in the data.</p>""" + chart_vw_quality('en') + """<ul><li><strong>Severity does not discriminate.</strong> A 3-billion-parameter model asked for a score from 1 to 5 almost always answers 3, the “safe” value. The field exists but does not yet help sorting. The only 5 of the period, the Russian attack on central Kyiv, shows the model does react to extreme cases.</li><li><strong>Grouping is too coarse.</strong> The “day, country, topic” key puts unrelated facts in the same event: on 7 December, a Lyon public transport strike and a firefighters' strike in Haute-Garonne share one event, because both are in France and tagged “political instability”.</li><li><strong>Extraction can be wrong.</strong> The same day, an article about Hamas was attached to South Africa. The “transport” sector is also given to 122 of 160 events, far more than reality.</li></ul>
<div class="note"><p><strong>Next improvements.</strong> Have the large model score severity at the report step, with a grid of examples for each level. Group articles by meaning similarity (embeddings) rather than a fixed key. Check the country with a simple rule: it must appear in the title or the text.</p></div>"""),
         ('Conclusion', """<div class="conclusion"><p>With a recycled laptop and free services, the pipeline runs on its own every night and publishes a readable report by morning. What this project taught me goes beyond AI: <strong>sizing a system from a time budget</strong>, letting the database hold the state so a crash breaks nothing, and splitting the work between a small local AI, slow but free and unlimited, and a large remote model, fast but rationed.</p><p>The published figures also show the limit of a small model: it sorts and summarises well, but it judges severity poorly and groups too broadly. That is the next piece of work.</p></div>""")],
   skills=['Automation','Databases','Local AI','System sizing','Self-hosting','Web development'])))

# ---------------------------------------------------------------- templates
import re, unicodedata

def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;')

def slugify(s):
    s = re.sub(r'<[^>]+>', '', s)
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-') or 'section'

# UI strings owned by the layout (content strings live in T / P above)
U = {
 'fr': dict(skip='Aller au contenu', avail='Ouvert aux stages · 2027', place='Paris · Polytech Sorbonne',
            sec_projects='Sélection', sec_about='Profil', sec_contact='Me contacter', write='Écrire un e-mail',
            toc='Sommaire', tools='Outils et compétences', prev='Projet précédent', next='Projet suivant', top='Haut de page',
            course_label='Projets de cours'),
 'en': dict(skip='Skip to content', avail='Open to internships · 2027', place='Paris · Polytech Sorbonne',
            sec_projects='Selected work', sec_about='Profile', sec_contact='Get in touch', write='Send an email',
            toc='Contents', tools='Tools and skills', prev='Previous project', next='Next project', top='Back to top',
            course_label='Coursework'),
}

def head(lang, title, desc, root, extra=''):
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#e8e8e4" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#141517" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="https://simaxbond.github.io/assets/img/photo.jpg">
<link rel="icon" href="{root}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&family=Geist+Mono:wght@400;500;600&family=Instrument+Serif:ital@0;1&display=swap">
<link rel="stylesheet" href="{root}assets/style.css">
<script>document.documentElement.classList.add('js')</script>
<script src="{root}assets/site.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{U[lang]['skip']}</a>
{extra}'''

def header(lang, root, other_href):
    t = T[lang]; home = root + ('' if lang == 'fr' else 'en/')
    fr = '<b>FR</b>' if lang == 'fr' else f'<a href="{other_href}" hreflang="fr" lang="fr">FR</a>'
    en = '<b>EN</b>' if lang == 'en' else f'<a href="{other_href}" hreflang="en" lang="en">EN</a>'
    return f'''<header class="site"><div class="bar">
  <a class="logo" href="{home}index.html"><i>MB</i><span>Maxime Bondil</span></a>
  <nav class="main" aria-label="Navigation"><a href="{home}index.html#projets">{t['projects']}</a><a class="opt" href="{home}index.html#apropos">{t['about']}</a><a href="{home}index.html#contact">{t['contact']}</a><span class="lang">{fr}{en}</span></nav>
</div></header>
'''

def footer(lang='fr'):
    return f'''<footer><div class="wrap"><span>© 2026 Maxime Bondil</span><nav><a href="{GITHUB}">GitHub</a><a href="mailto:{EMAIL}">E-mail</a><a href="#top">{U[lang]['top']} ↑</a></nav></div></footer>
</body>
</html>
'''

def card(p, lang, base, n):
    c = p[lang]
    cls = 'vis' + (' dark' if p.get('dark') else '') + ('' if p['fit'] == 'contain' else ' cover')
    specs = ''.join(f'<span><i>{k}</i>{v}</span>' for k, v in c['carto'])
    feature = ' feature' if n == 0 else ''  # first project spans the row, the rest sit three across
    return f'''      <a class="card{feature} rv" style="--d:{(n % 2) * .08:.2f}s" href="{base}{p['slug']}.html">
        <div class="{cls}"><img src="{ROOT_IMG}{p['img']}" alt="{esc(c['title'])}" loading="lazy"><span class="num">{n + 1:02d}</span><span class="go" aria-hidden="true">→</span></div>
        <div class="body"><div class="tag">{c['tag']}</div>
          <h3>{c['title']}</h3>
          <p>{c['card']}</p>
          <div class="specs">{specs}</div></div>
      </a>
'''

def home(lang):
    global ROOT_IMG
    t = T[lang]; u = U[lang]; root = '' if lang == 'fr' else '../'
    ROOT_IMG = root + 'assets/img/'
    base = 'projets/' if lang == 'fr' else 'projects/'
    other = '../index.html' if lang == 'en' else 'en/index.html'
    cards = ''.join(card(p, lang, base, n) for n, p in enumerate(P))
    now = ''.join(f'<li>{x}</li>' for x in t['now_items'])
    courses = ''.join(f'<li><em>{k + 1:02d}</em><b>{a}</b><span>{b}</span></li>' for k, (a, b) in enumerate(t['courses']))
    skills = ''.join(f'<span>{s}</span>' for s in SKILLS[lang])
    marquee = [s for s in SKILLS[lang] if s not in ('Onshape', 'Isaac Sim')] + ['Reinforcement learning', 'Model-based', 'Model-free']
    loop = ''.join(f'<span>{s}</span>' for s in marquee)
    cv = f'{root}assets/cv/Maxime_Bondil_CV.pdf'
    return head(lang, t['title'], t['desc'], root, '') + header(lang, root, other) + f'''<main id="main">
<div class="wrap" id="top">
  <section class="hero" id="accueil">
    <div class="tile intro rv">
      <div>
        <p class="eyebrow">{t['eyebrow']}</p>
        <h1>Maxime <em>Bondil</em></h1>
        <p class="lead">{t['lead']}</p>
        <div class="cta"><a class="btn primary" href="{cv}">{t['cv']} <span class="arr">↓</span></a><a class="btn" href="#projets">{t['projects']} <span class="arr">→</span></a></div>
      </div>
    </div>
    <figure class="tile portrait rv" style="--d:.08s"><img src="{root}assets/img/photo.jpg" alt="{t['photo_alt']}" width="640" height="900"><figcaption><span>{u['place']}</span><span>2025 → 2028</span></figcaption></figure>
    <div class="tile now rv" style="--d:.16s"><h2>{t['now']}</h2><ul>{now}</ul></div>
  </section>
</div>
<div class="marquee" aria-hidden="true"><div class="track">{loop}{loop}</div></div>
<div class="wrap">
  <section class="block" id="projets">
    <div class="sechead rv"><div><p class="eyebrow">{u['sec_projects']}</p><h2>{t['projects']}</h2></div><p>{t['main_count']}</p></div>
    <div class="grid">
{cards}    </div>
    <div class="course rv">
      <h3>{t['course']} · {t['course_sub']}</h3>
      <ul>{courses}</ul>
    </div>
  </section>

  <section class="block about" id="apropos">
    <div class="tile rv">
      <p class="eyebrow">{u['sec_about']}</p>
      <h2>{t['about']}</h2>
      <p>{t['about_text']}</p>
      <div class="skills">{skills}</div>
    </div>
    <div class="tile contact rv" id="contact" style="--d:.08s">
      <div>
        <p class="eyebrow">{u['sec_contact']}</p>
        <h2>{t['contact']}</h2>
        <p>{t['contact_text']}</p>
        <a class="mail" href="mailto:{EMAIL}">{EMAIL}</a>
      </div>
      <div class="cta" style="margin-top:0"><a class="btn primary" href="mailto:{EMAIL}">{u['write']} <span class="arr">→</span></a><a class="btn" href="{cv}">CV (PDF)</a><a class="btn" href="{GITHUB}">GitHub</a></div>
    </div>
  </section>
</div>
</main>
''' + footer(lang)

def project(p, lang, i):
    t = T[lang]; u = U[lang]; c = p[lang]
    root = '../' if lang == 'fr' else '../../'
    img = root + 'assets/img/'
    other = (f"../en/projects/{p['slug']}.html" if lang == 'fr' else f"../../projets/{p['slug']}.html")
    facts = ''.join(f'<div><span>{k}</span><b>{v}</b></div>' for k, v in c['facts'])
    parts, toc, seen = [], [], set()
    def anchor(h):
        a = slugify(h); k = 2
        while a in seen: a = f'{slugify(h)}-{k}'; k += 1
        seen.add(a); toc.append((a, h)); return a
    for h, b in c['body']:
        if h == 'FIGS':
            figs = ''.join(f'<figure><img src="{img}{f}" alt="{esc(re.sub(r"<[^>]+>", "", cap))}" loading="lazy"><figcaption>{cap}</figcaption></figure>' for f, cap in b)
            parts.append(f'<div class="figs">{figs}</div>')
        elif h == 'VIDEO':
            parts.append(f'<div class="figs"><figure class="wide"><video src="{img}bipede-mujoco.mp4" poster="{img}bipede-mujoco.jpg" controls muted loop playsinline preload="metadata"></video><figcaption>{b}</figcaption></figure></div>')
        elif h in ('HTML', ''):
            parts.append(b)
        elif b == 'CMP':
            hd, rows = c['cmp']
            th = ''.join(f'<th{" class=\"win\"" if k == 2 else ""}>{x}</th>' for k, x in enumerate(hd))
            tr = ''.join(f'<tr><th>{r[0]}</th><td>{r[1]}</td><td class="win">{r[2]}</td></tr>' for r in rows)
            parts.append(f'<h2 id="{anchor(h)}">{h}</h2><div class="cmp"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>')
        else:
            # a leading kicker paragraph is lifted above the heading
            m = re.match(r'\s*(<p class="kicker">.*?</p>)(.*)', b, re.S)
            kick, rest = (m.group(1), m.group(2)) if m else ('', b)
            parts.append(f'{kick}<h2 id="{anchor(h)}">{h}</h2>{rest}')
    skills = ''.join(f'<span>{s}</span>' for s in c['skills'])
    tocl = ''.join(f'<li><a href="#{a}">{re.sub(r"<[^>]+>", "", h)}</a></li>' for a, h in toc)
    prev_p = P[i - 1]; next_p = P[(i + 1) % len(P)]
    cover_cls = 'cover' + (' dark' if p.get('dark') else '')
    homeidx = '../index.html'
    return head(lang, f"{c['title']} · Maxime Bondil", c['lead'], root, '<div class="progress" aria-hidden="true"></div>\n') + header(lang, root, other) + f'''<main id="main">
<div class="wrap" id="top">
  <div class="crumbs"><a href="{homeidx}#projets">{t['back']}</a></div>
  <section class="phero rv">
    <p class="eyebrow">{c['eyebrow']}</p>
    <h1>{c['title']}</h1>
    <p class="lead">{c['lead']}</p>
  </section>
  <figure class="{cover_cls} rv"><img src="{img}{p['img']}" alt="{esc(c['title'])}"></figure>
  <div class="facts rv">{facts}</div>
  <div class="article">
    <aside class="toc" aria-label="{u['toc']}"><p>{u['toc']}</p><ol>{tocl}</ol></aside>
    <article class="prose">
      {''.join(parts)}
      <div class="tools"><p>{u['tools']}</p><div class="skills">{skills}</div></div>
    </article>
  </div>
  <nav class="next" aria-label="{u['prev']} / {u['next']}"><a href="{prev_p['slug']}.html"><span>← {u['prev']}</span><b>{prev_p[lang]['title']}</b></a><a href="{next_p['slug']}.html"><span>{u['next']} →</span><b>{next_p[lang]['title']}</b></a></nav>
</div>
</main>
''' + footer(lang)

# ---------------------------------------------------------------- write
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(f'{OUT}/assets/img'); os.makedirs(f'{OUT}/assets/cv')
os.makedirs(f'{OUT}/projets'); os.makedirs(f'{OUT}/en/projects')
shutil.copy(f'{SRC}/style.css', f'{OUT}/assets/style.css')
shutil.copy(f'{SRC}/site.js', f'{OUT}/assets/site.js')
shutil.copy(CV, f'{OUT}/assets/cv/Maxime_Bondil_CV.pdf')
for f in os.listdir(IMG):
    shutil.copy(f'{IMG}/{f}', f'{OUT}/assets/img/{f}')
open(f'{OUT}/assets/img/favicon.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><circle cx="16" cy="16" r="16" fill="#16181b"/><text x="16" y="20.5" font-family="Arial,sans-serif" font-weight="700" font-size="12" fill="#e8e8e4" text-anchor="middle">MB</text></svg>')
open(f'{OUT}/index.html', 'w').write(home('fr'))
open(f'{OUT}/en/index.html', 'w').write(home('en'))
for i, p in enumerate(P):
    open(f"{OUT}/projets/{p['slug']}.html", 'w').write(project(p, 'fr', i))
    open(f"{OUT}/en/projects/{p['slug']}.html", 'w').write(project(p, 'en', i))
open(f'{OUT}/.nojekyll', 'w').write('')
open(f'{OUT}/README.md', 'w').write("# Portfolio de Maxime Bondil\n\nSite statique publié sur GitHub Pages : https://simaxbond.github.io\n\n- `index.html` : accueil en français, `en/` : version anglaise\n- `projets/` et `en/projects/` : une page par projet\n- `assets/` : feuille de style, script, images et CV\n")
print('ok')
