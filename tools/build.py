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

P.append(dict(slug='pince', img='pince-vue-3d.jpg', fit='contain',
 fr=dict(tag='Stage · Fluid Wire Robotics, Pise', title='Pince pour bras robotique spatial',
   card="Deux architectures comparées pour une pince légère et sans frottement, validées par éléments finis.",
   carto=[('Effort','2000 N'),('Masse','900 g'),('Durée','16 sem.')],
   eyebrow='Stage de 4e année · Fluid Wire Robotics, Pise',
   lead="Concevoir une pince légère, sans frottement et capable d'encaisser 2000 N, pour un bras robotique destiné à l'espace.",
   facts=[('Période','20 avr. – 7 août 2026'),('Rôle','Conception seul, supervisé'),('Outils','CAO · FEA · poutres'),('Matériaux','Al 7075-T6 · AISI 630')],
   body=[('Le défi', "<p>Fluid Wire Robotics conçoit des bras sans moteur dans les articulations : tout est transmis par câbles depuis un boîtier déporté, ce qui permet de travailler en zone radioactive, en atmosphère explosive ou dans le vide spatial.</p><p>La pince devait être la plus légère possible pour réduire le coût de lancement, limiter les frottements (une microparticule en orbite devient un projectile), tenir dans un cylindre de 160 mm de diamètre et résister aux 2000 N du piston central.</p>"),
         ('Deux architectures comparées', 'CMP'),
         ('FIGS', [('pince-schema-slider2.jpg','Schéma cinématique de Slider2.'),('pince-elements-finis.jpg','Contraintes de Von Mises sous 2000 N : maximum 458 MPa.')]),
         ('Validation et résultat', "<p>Le calcul par éléments finis a été vérifié par la théorie des poutres d'Euler-Bernoulli sur la pièce critique (« bridge ») : les deux méthodes concordent. Crank7 a été retenue comme la solution la plus robuste. Les plans et fichiers STEP sont partis à l'usine et les composants sont commandés pour le prototype.</p>")],
   cmp=(['', 'Pince linéaire · Slider2', 'Pince non linéaire · Crank7'],
        [('Principe','Glissières et plans inclinés','Deux pivots reliés par une tige'),('Masse','750 g','900 g'),('Force exploitée','Limitée par les guides LMUF6','Totalité des 2000 N'),('Déformation (FEA)','2,59 mm, risque de blocage','Sous les limites élastiques')]),
   skills=['Conception mécanique','Dimensionnement','Éléments finis','Choix de roulements','Spatial']),
 en=dict(tag='Internship · Fluid Wire Robotics, Pisa', title='Gripper for a space robotic arm',
   card="Two architectures compared for a light, low-friction gripper, validated by finite element analysis.",
   carto=[('Force','2000 N'),('Mass','900 g'),('Length','16 wks')],
   eyebrow='4th-year internship · Fluid Wire Robotics, Pisa',
   lead="Design a light, low-friction gripper able to withstand 2000 N, for a robotic arm meant for space.",
   facts=[('Dates','Apr 20 – Aug 7, 2026'),('Role','Sole designer, supervised'),('Tools','CAD · FEA · beam theory'),('Materials','Al 7075-T6 · AISI 630')],
   body=[('The challenge', "<p>Fluid Wire Robotics builds arms with no motors in the joints: everything is driven by cables from a remote box, so the arm can work in radioactive areas, explosive atmospheres or the vacuum of space.</p><p>The gripper had to be as light as possible to cut launch costs, minimise friction (a microparticle in orbit becomes a projectile), fit in a 160 mm diameter cylinder and withstand the 2000 N of the central piston.</p>"),
         ('Two architectures compared', 'CMP'),
         ('FIGS', [('pince-schema-slider2.jpg','Kinematic diagram of Slider2.'),('pince-elements-finis.jpg','Von Mises stress under 2000 N: 458 MPa maximum.')]),
         ('Validation and outcome', "<p>The finite element results were checked against Euler-Bernoulli beam theory on the critical part (the “bridge”), and both methods agree. Crank7 was selected as the most robust design. Drawings and STEP files went to the factory and parts are ordered for the prototype.</p>")],
   cmp=(['', 'Linear gripper · Slider2', 'Non-linear gripper · Crank7'],
        [('Principle','Slides and inclined planes','Two pivots linked by a rod'),('Mass','750 g','900 g'),('Usable force','Limited by LMUF6 guides','Full 2000 N'),('Deformation (FEA)','2.59 mm, risk of jamming','Within elastic limits')]),
   skills=['Mechanical design','Sizing','Finite elements','Bearing selection','Space'])))

P.append(dict(slug='changeur-outil', img='atc-cellule-ur5e.jpg', fit='contain',
 fr=dict(tag='Projet industriel · Renault', title="Changeur d'outil automatique pour UR5e",
   card="Un bras collaboratif qui saisit et échange seul ses objets : changeur d'outil, bibliothèque et porte-échantillons.",
   carto=[('Échantillons','12'),('Tolérance','6 mm · 12°'),('Équipe','4')],
   eyebrow="Projet d'école à 4 étudiants · client Renault",
   lead="Permettre à un bras collaboratif UR5e de saisir et d'échanger seul des objets et des échantillons de matière, de façon sûre et rapide.",
   facts=[],
   body=[('Le défi', "<p>Deux objectifs : concevoir un changeur d'outil automatique sûr, rapide, léger et compact, et un porte-échantillons plus ergonomique qui accueille davantage d'échantillons. J'ai participé à l'ensemble du projet, de l'état de l'art aux prototypes.</p>"),
         ('Contraintes de conception', "<p>Le changeur d'outil devait composer avec l'incertitude de repérage dans l'espace : la position de la bibliothèque (environ 3 mm) et celle du robot s'additionnent, soit jusqu'à 6 mm d'écart en translation et 12° en rotation. Il devait aussi rester mécaniquement le plus simple possible : pas de moteur ni d'électronique dans la bibliothèque, seulement un électroaimant et un bouton de détection côté robot.</p><div class=\"pc\"><div><h3>Ce que ça permet</h3><ul><li>Bibliothèque sans électronique, montée sur profilés, que l'opérateur peut déplacer et repositionner sans calibration fine.</li><li>Système passif et robuste : des chanfreins de 12 mm recentrent l'outil tout seuls à l'approche.</li><li>Une seule fixation pour tous les objets, réels ou imprimés, et peu de pièces à fabriquer.</li></ul></div><div><h3>Ce que ça impose</h3><ul><li>Des guidages et chanfreins plus grands, donc un changeur plus encombrant.</li><li>Un bouton de détection pour confirmer que l'outil est bien en place.</li><li>Une précision finale limitée par la géométrie, sans correction active.</li></ul></div></div>"),
         ('Démarche', "<ul><li><strong>Changeur d'outil :</strong> une pièce fixée au robot, une pièce femelle commune à tous les objets, et un adaptateur intégré à l'objet dès sa modélisation. Un électroaimant aimanté hors tension garde l'objet en cas de coupure.</li><li><strong>Bibliothèque d'objets :</strong> un rangement sans électronique sur une base en profilés, placé grâce à une étude d'atteignabilité entre risque de collision et singularité.</li><li><strong>Porte-échantillons :</strong> 12 échantillons de 100 × 100 mm, démontables rapidement et d'une seule main.</li></ul>"),
         ('FIGS', [('atc-coupe-changeur.jpg',"Vue en coupe du changeur d'outil : électroaimant, plaque en fer et bouton de détection."),('atc-etude-statique.jpg','Étude statique de la pince de la bibliothèque sous 5 kg.'),('atc-bibliotheque.jpg','Bibliothèque en profilés avec deux objets en attente.')]),
         ('Résultat', "<p>Changeur d'outil sécurisé, bibliothèque prototypée et porte-échantillons fonctionnel. Sous 5 kg, la pince de la bibliothèque reste 124 fois sous sa limite d'élasticité. Livrables : plans, modèles 3D, prototypes, manuel d'utilisation et vidéo, en version école et en version industrielle.</p>")],
   skills=['Conception mécanique','Robotique collaborative','Prototypage rapide','Client industriel']),
 en=dict(tag='Industrial project · Renault', title='Automatic tool changer for a UR5e',
   card="A collaborative arm that picks up and swaps its own objects: tool changer, object library and sample holder.",
   carto=[('Samples','12'),('Tolerance','6 mm · 12°'),('Team','4')],
   eyebrow='School project, team of 4 · client: Renault',
   lead="Let a UR5e collaborative arm pick up and swap objects and material samples on its own, safely and quickly.",
   facts=[],
   body=[('The challenge', "<p>Two goals: design an automatic tool changer that is safe, fast, light and compact, and a more ergonomic sample holder that carries more samples. I took part in every part of the project, from the state of the art to the prototypes.</p>"),
         ('Design constraints', "<p>The tool changer had to cope with positioning uncertainty in space: the error on the library position (about 3 mm) adds up with the robot's, up to 6 mm in translation and 12° in rotation. It also had to stay as mechanically simple as possible: no motor or electronics in the library, only an electromagnet and a detection button on the robot side.</p><div class=\"pc\"><div><h3>What it enables</h3><ul><li>A library with no electronics, on an aluminium-profile frame, that an operator can move and reposition without fine calibration.</li><li>A passive, robust system: 12 mm chamfers re-centre the tool on their own as it approaches.</li><li>One fastener for every object, real or 3D-printed, and few parts to make.</li></ul></div><div><h3>What it costs</h3><ul><li>Larger guides and chamfers, so a bulkier tool changer.</li><li>A detection button to confirm the tool is properly seated.</li><li>Final accuracy limited by the geometry, with no active correction.</li></ul></div></div>"),
         ('Approach', "<ul><li><strong>Tool changer:</strong> one part on the robot, one female part shared by every object, and an adapter built into each object at the modelling stage. A magnet that holds when unpowered keeps the object in a power cut.</li><li><strong>Object library:</strong> storage with no electronics on an aluminium-profile frame, positioned with a reachability study between collision risk and singularity.</li><li><strong>Sample holder:</strong> 12 samples of 100 × 100 mm, removable quickly and with one hand.</li></ul>"),
         ('FIGS', [('atc-coupe-changeur.jpg','Cross-section of the tool changer: electromagnet, iron plate and detection button.'),('atc-etude-statique.jpg','Static study of the library clamp under 5 kg.'),('atc-bibliotheque.jpg','Profile-frame library holding two objects.')]),
         ('Outcome', "<p>A safe tool changer, a prototyped library and a working sample holder. Under 5 kg, the library clamp stays 124 times below its yield strength. Deliverables: drawings, 3D models, prototypes, user manual and video, in a school version and an industrial version.</p>")],
   skills=['Mechanical design','Collaborative robotics','Rapid prototyping','Industrial client'])))

P.append(dict(slug='bipede', img='bipede-mujoco.jpg', fit='cover', dark=True,
 fr=dict(tag='Projet étudiant · Robotech, FabLab Sorbonne', title='Jambes de robot bipède apprenant à marcher',
   card="Apprentissage par renforcement sous MuJoCo et ajout d'un roulis de cheville au K-Bot.",
   carto=[('Hauteur','80 cm'),('Moteurs','12'),('Poussée','60 N')],
   eyebrow='Projet étudiant · Robotech, FabLab Sorbonne',
   lead="Des jambes d'humanoïde de 80 cm qui apprennent à marcher par apprentissage par renforcement, avec un degré de liberté de cheville que j'ai ajouté.",
   facts=[('Période','Sept. 2026 – janv. 2027'),('Équipe','M. Vinet, M. Bondil, N. Durand'),('Robot','80 cm · 17 kg · 12 moteurs'),('Outils','MuJoCo · PPO · CAO')],
   body=[('Contexte', "<p>Le robot s'appuie sur le K-Bot, un humanoïde open source. L'équipe (Matthieu Vinet, Nicolas Durand et moi) l'a modifié et entraîne sa marche en simulation avant la construction physique, qui attend le financement de l'université. Plus de détails sur le <a href=\"https://bipede.matthieu-vinet.fr/\">site du projet</a>.</p>"),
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
   body=[('Context', "<p>The robot is based on the K-Bot, an open-source humanoid. Our team (Matthieu Vinet, Nicolas Durand and I) modified it and trains its gait in simulation before the physical build, which is waiting for university funding. More on the <a href=\"https://bipede.matthieu-vinet.fr/\">project website</a>.</p>"),
         ('My role', "<ul><li><strong>Extra degree of freedom in the foot:</strong> design of an ankle roll joint, missing from the original K-Bot, to test whether the gait becomes more human-like.</li><li><strong>Experiments in MuJoCo:</strong> training and testing walking policies on 4096 parallel simulated environments.</li></ul>"),
         ('VIDEO', 'Walking progress in simulation, from the first gait to smoothed motor commands.'),
         ('Simulation results', "<p>Straight walking reached after 58 trials. A single policy walks forward, sideways and turns around from a gamepad. The robot withstands a 60 N push, against an 80 N target.</p>")],
   skills=['Reinforcement learning','Physics simulation','Mechanical design','Teamwork'])))

P.append(dict(slug='veille-mondiale', img='veille-carte.jpg', fit='cover',
 fr=dict(tag='Projet personnel', title='Veille mondiale automatisée',
   card="Un serveur maison lit 117 sources chaque nuit, une IA locale trie et résume, une appli publie le rapport.",
   carto=[('Sources','117'),('Régions','7'),('Étapes','4 / nuit')],
   eyebrow='Projet personnel',
   lead="Chaque nuit, un serveur auto-hébergé lit 117 sources du monde entier, les fait trier et résumer par une IA locale, et publie au matin un rapport et une appli mobile.",
   facts=[('Serveur','Ancien PC portable, Ubuntu'),('Orchestration','n8n · Docker'),('Données','PostgreSQL 16'),('IA','Ollama · Groq')],
   body=[('Objectif', "<p>Suivre l'actualité mondiale des dernières 24 heures : instabilité politique, conflits, secteurs économiques menacés, tourisme, catastrophes et santé. Les sources sont équilibrées entre 7 régions et vont au-delà des grands médias.</p>"),
         ('Fonctionnement : 4 étapes chaque nuit', "<ol><li><strong>Collecte (22h30) :</strong> flux RSS et GDELT, filtrage sur 24 h et dédoublonnage.</li><li><strong>Préfiltrage (22h50) :</strong> l'IA locale note la pertinence de chaque article, avec un quota par région.</li><li><strong>Résumés (02h30) :</strong> résumé en français, extraction du thème, des pays, des secteurs, de la gravité et de la tendance, puis regroupement en événements.</li><li><strong>Rapport (06h00) :</strong> un grand modèle de langage rédige la synthèse, publiée en Markdown et en JSON.</li></ol><p>PostgreSQL sert de machine à états : chaque article passe de « nouveau » à « retenu » ou « rejeté », puis à « résumé ». Les quotas garantissent que tout finit dans la nuit sur un PC de 8 Go de RAM, avec des services gratuits.</p>"),
         ('FIGS', [('veille-carte.jpg','Onglet Carte : pays concernés, colorés selon la gravité.'),('veille-aujourdhui.jpg',"Onglet Aujourd'hui : synthèse « En bref » et événements filtrables.")]),
         ("L'application", "<p>Une application web installable (PWA), sans framework et utilisable hors connexion, avec trois onglets : l'actualité du jour, une carte du monde et les tendances sur 7 jours. <a href=\"https://simaxbond.github.io/veille-nuit/app/\">Ouvrir l'appli</a> · <a href=\"https://github.com/SiMaxBond/veille-nuit\">voir le code</a>.</p>")],
   skills=['Automatisation','Bases de données','IA locale','Auto-hébergement','Développement web']),
 en=dict(tag='Personal project', title='Automated world news monitor',
   card="A home server reads 117 sources every night, a local AI sorts and summarises, an app publishes the report.",
   carto=[('Sources','117'),('Regions','7'),('Steps','4 / night')],
   eyebrow='Personal project',
   lead="Every night, a self-hosted server reads 117 sources from around the world, has a local AI sort and summarise them, and publishes a report and a mobile app by morning.",
   facts=[('Server','Old laptop, Ubuntu'),('Orchestration','n8n · Docker'),('Data','PostgreSQL 16'),('AI','Ollama · Groq')],
   body=[('Goal', "<p>Follow world news from the last 24 hours: political instability, conflicts, threatened economic sectors, tourism, disasters and health. Sources are balanced across 7 regions and go beyond major outlets.</p>"),
         ('How it works: 4 steps every night', "<ol><li><strong>Collection (10:30 pm):</strong> RSS feeds and GDELT, 24-hour filter and de-duplication.</li><li><strong>Pre-filtering (10:50 pm):</strong> the local AI scores each article's relevance, with a quota per region.</li><li><strong>Summaries (2:30 am):</strong> French summary, extraction of topic, countries, sectors, severity and trend, then grouping into events.</li><li><strong>Report (6:00 am):</strong> a large language model writes the overview, published as Markdown and JSON.</li></ol><p>PostgreSQL acts as a state machine: each article moves from “new” to “kept” or “rejected”, then to “summarised”. Quotas make sure everything finishes overnight on an 8 GB laptop, using free services only.</p>"),
         ('FIGS', [('veille-carte.jpg','Map tab: affected countries, coloured by severity.'),('veille-aujourdhui.jpg','Today tab: “In brief” overview and filterable events.')]),
         ('The app', "<p>An installable web app (PWA), framework-free and usable offline, with three tabs: today's news, a world map and 7-day trends. <a href=\"https://simaxbond.github.io/veille-nuit/app/\">Open the app</a> · <a href=\"https://github.com/SiMaxBond/veille-nuit\">see the code</a>.</p>")],
   skills=['Automation','Databases','Local AI','Self-hosting','Web development'])))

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
    loop = ''.join(f'<span>{s}</span>' for s in SKILLS[lang])
    cv = f'{root}assets/cv/Maxime_Bondil_CV.pdf'
    return head(lang, t['title'], t['desc'], root, '<div class="bg-grid" aria-hidden="true"></div>\n') + header(lang, root, other) + f'''<main id="main">
<div class="wrap" id="top">
  <section class="hero" id="accueil">
    <div class="tile intro rv">
      <div class="avail"><span class="pulse" aria-hidden="true"></span>{u['avail']}</div>
      <div>
        <p class="eyebrow">{t['eyebrow']}</p>
        <h1>Maxime <em>Bondil</em></h1>
        <p class="lead">{t['lead']}</p>
        <div class="cta"><a class="btn primary" href="{cv}">{t['cv']} <span class="arr">↓</span></a><a class="btn" href="#projets">{t['projects']} <span class="arr">→</span></a></div>
      </div>
    </div>
    <figure class="tile portrait rv" style="--d:.08s"><img src="{root}assets/img/photo.jpg" alt="{t['photo_alt']}" width="640" height="900"><figcaption><span>{u['place']}</span><span>2025 → 2028</span></figcaption></figure>
    <div class="tile now rv" style="--d:.16s"><h2><span class="pulse" aria-hidden="true"></span>{t['now']}</h2><ul>{now}</ul></div>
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
    return head(lang, f"{c['title']} · Maxime Bondil", c['lead'], root, '<div class="progress" aria-hidden="true"></div>\n<div class="bg-grid" aria-hidden="true"></div>\n') + header(lang, root, other) + f'''<main id="main">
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
