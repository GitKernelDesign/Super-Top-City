# -*- coding: utf-8 -*-
import os, struct, html
ICI = os.path.dirname(os.path.abspath(__file__))
A = os.path.dirname(ICI) if os.path.basename(ICI) == '_outils' else ICI

def size(p):
    d = open(p,'rb').read(33)
    return struct.unpack('>II', d[16:24])

# ordre de lecture des apercus : le menu d'abord, puis une ville par carte
ORDRE = {'apercus': ['ecran_menu.png', 'ecran_menu_carte.png', 'ecran_regles.png',
                     'ecran_choix_carte.png',
                     'ecran_menu_anglais.png', 'ecran_menu_espagnol.png',
                     'ecran_menu_allemand.png', 'ecran_jeu_liberty_heights.png',
                     'ecran_jeu_vieux_port.png', 'ecran_jeu_neo_kowloon.png',
                     'ecran_police.png', 'ecran_pause.png', 'ecran_arrestation.png',
                     'ecran_game_over.png'],
         'icones': ['icone_512.png', 'icone_256.png', 'icone_128.png', 'icone_64.png',
                    'icone_32.png', 'icone_24.png', 'icone_16.png']}

def ls(rel, skip=()):
    p = os.path.join(A, rel)
    if not os.path.isdir(p): return []
    noms = sorted(f for f in os.listdir(p) if f.endswith('.png') and rel+'/'+f not in skip)
    rang = ORDRE.get(rel)
    if rang:
        noms.sort(key=lambda f: rang.index(f) if f in rang else len(rang))
    return noms

# (dossier, titre, description, echelle)
SECTIONS = [
 ('apercus', 'Aperçus — écrans réels du jeu',
  "Rendus par le moteur du jeu lui-même (256 × 224) : menu, règles, choix de la carte, "
  "une partie sur chaque ville, la police qui poursuit à pied, pause, arrestation, "
  "game over.", 2),
 ('monde/cartes', 'Les trois cartes',
  "<b>LIBERTY HEIGHTS</b> (États-Unis, architecture simple : grille d'avenues, gratte-ciel et "
  "parkings), <b>LE VIEUX PORT</b> (Europe, moyenne : maisons à toits de tuiles, cours de "
  "gravier, ruelles), <b>NÉO-KOWLOON</b> (Asie, complexe : Tokyo vue de dessus, îlots "
  "fusionnés en L, la Sumida et ses cinq ponts rouges, Shibuya, "
  "la Tokyo Tower, la pagode de Senso-ji, Ueno en fleurs, Shinjuku et Akihabara). "
  "Chaque ville est fixe : même graine à chaque chargement.", 4),
 ('monde/tuiles', 'Tuiles de sol (16 × 16)',
  "Découpées dans les cartes telles que le jeu les dessine. Ce sont des motifs, pas des pièces "
  "de puzzle : le jeu peint chaque tuile à partir de son type et de ses voisines. "
  "<b>cerisier</b>, <b>parvis</b> et <b>distributeur</b> n'existent que sur NÉO-KOWLOON ; "
  "<b>quai</b>, <b>quai_bordure</b> et <b>ponton</b> que sur LE VIEUX PORT.", 6),
 ('monde/toits', 'Toits et enseignes',
  "Immeubles (terrasse), maisons (toit à deux pans), magasins (auvent), <b>hangars "
  "industriels</b> à sheds (quatre teintes), <b>caserne des pompiers</b> (portes à l'est ou "
  "au sud), enseigne et porte d'armurerie. L'ombre portée est incluse, comme en jeu.", 2),
 ('monde/monuments', 'Monuments de NÉO-KOWLOON',
  "Les pièces uniques de la carte asiatique, dessinées au pixel et ombrées en trame de 50 % : "
  "Tokyo Tower, pagode et hall de Senso-ji, tour vitrée de Shinjuku, boutique à néons "
  "d'Akihabara, sanctuaire, pont rouge de la Sumida et le "
  "carrefour en damier de Shibuya.", 3),
 ('monde/quartiers', 'Quartiers (144 × 144)',
  "Un pâté de maisons représentatif par carte.", 3),
 ('monde/industrie', 'Zones industrielles (288 × 288)',
  "Les grappes de hangars, découpées dans les cartes : deux pâtés autour d'une usine, "
  "toiture à sheds et verrières, cheminée à bande rouge, silos, quais de chargement et "
  "cour bétonnée. Elles occupent 10 % des pâtés et restent collées aux bords.", 2),
 ('monde/port', 'Le port industriel (LE VIEUX PORT)',
  "La rangée du haut de la carte européenne, découpée telle que le jeu la peint : la mer, "
  "le quai de béton et sa ligne jaune, le <b>ponton de pêche</b> et ses petits bateaux, le "
  "<b>terminal à conteneurs</b> (porte-conteneurs à couple, portiques de quai, rangées de "
  "conteneurs), la <b>grue de levage</b> et le <b>phare</b> au bout de son môle.", 2),
 ('monde/train', 'Train',
  "La voie ferrée peinte dans la carte (<b>NÉO-KOWLOON</b> seulement) : ballast en trame et "
  "traverses, deux rails clairs, <b>toujours au sol et sans ombre</b>, et une <b>gare</b> posée "
  "sur le trottoir — quai, abri bleu et panneau jaune au pictogramme de motrice.", 3),
 ('monde/tramway', 'Tramway',
  "La ligne peinte dans la carte (<b>LE VIEUX PORT</b> et <b>NÉO-KOWLOON</b>) : la voie au sol "
  "(traverses + deux rails, sans ombre), un quai "
  "avec son abri et son panneau, la rampe d'accès et le viaduc qui passe au-dessus des maisons, "
  "avec son ombre en trame de 50 %.", 2),
 ('vehicules', 'Véhicules — planches de 32 rotations',
  "Chaque PNG est une planche de 32 images côte à côte : image <b>0</b> = véhicule tourné vers "
  "le <b>haut</b>, puis 11,25° par image dans le sens horaire. C'est exactement le découpage "
  "utilisé par le jeu (<code>sprIndex()</code>). Case : 24 px (berlines), 36 px (camions), "
  "18 px (motos), 42 px (tramway, caisse de 13 × 36), 42 px (locomotive, caisse de 13 × 40), "
  "42 px (camion de pompier, caisse de 16 × 30).", 2),
 ('vehicules/sprites_base', 'Véhicules — sprites de base',
  "Le dessin d'origine, avant rotation (avant du véhicule en haut). En bas, la "
  "planche <b>motos_pilotes</b> : les six pilotes de la circulation, chacun avec sa "
  "veste, sa carnation et son casque (ou ses cheveux) — ce sont eux qu'on voit "
  "rouler dans les rues des trois cartes, et celui qui est éjecté quand on vole la moto.", 6),
 ('personnages', 'Personnages',
  "Piétons (7 couleurs de veste, 2 images de marche), joueur à pied, coup de poing, client de "
  "taxi, <b>policier</b> (marche, appel radio, cinq carnations), <b>conducteur éjecté</b> "
  "(au sol, étourdi) et <b>pompier</b> (2 images).", 6),
 ('interface', 'Interface',
  "Police bitmap 5 × 7 (planche de caractères), étoiles de recherche, exemple de texte.", 4),
 ('effets', 'Effets',
  "Fumée, brûlure, sang, trois images d'explosion, marqueurs de mission.", 6),
 ('icones', "Icône de l'application",
  "Carré arrondi <b>vert</b> à la manière de macOS, avec la <b>voiture du joueur</b> "
  "(sprite 12 × 18 du jeu, agrandi au plus près, ombre douce). L'original "
  "<b>1024 × 1024</b> est <code>assets/icone.png</code>, à la racine : c'est lui qui "
  "sert d'icône à l'AppImage Linux. Les tailles ci-dessous en sont tirées.", 1),
]
SKIP = {}

HEAD = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Super Top-City 1987 — ressources graphiques</title>
<style>
  :root{ color-scheme: dark; }
  body{ margin:0; padding:28px 32px 64px; background:#0d0d13; color:#d8d8e0;
        font:14px/1.5 ui-monospace,"DejaVu Sans Mono",monospace; }
  h1{ font-size:20px; letter-spacing:1px; color:#f8b800; margin:0 0 6px; }
  h2{ font-size:15px; color:#20e8d8; margin:40px 0 2px; letter-spacing:1px; }
  p{ margin:6px 0 14px; color:#9a9aa8; max-width:95ch; }
  code{ color:#f8d878; }
  nav{ margin:14px 0 0; padding:10px 12px; background:#15151e; border:1px solid #242432; }
  nav a{ color:#8fb8ff; text-decoration:none; margin-right:16px; white-space:nowrap; }
  nav a:hover{ color:#fff; }
  figure{ display:inline-block; vertical-align:top; margin:0 14px 18px 0; padding:8px;
          background:#12121a; border:1px solid #262634; }
  figure img{ display:block; image-rendering:pixelated; image-rendering:crisp-edges;
              background:#08080c; }
  figcaption{ margin-top:6px; font-size:11px; color:#8a8a9a; }
  figcaption b{ color:#c8c8d8; font-weight:normal; }
  .scroll{ max-width:100%; overflow-x:auto; scrollbar-color:#3c3c50 #12121a;
           scrollbar-width:thin; }
  figure.large{ display:block; width:max-content; max-width:100%; }
  figure.large img{ max-width:100%; height:auto; image-rendering:auto; }
</style>
</head>
<body>
<h1>SUPER TOP-CITY 1987 — ressources graphiques</h1>
<p>Extraction directe depuis <code>SuperTopCity.html</code> : le jeu dessine ses sprites au pixel
en JavaScript, donc chaque image ici est produite en rejouant les fonctions de dessin du jeu,
sans agrandissement ni retouche. Les tailles indiquées sont les tailles réelles des fichiers ;
l'agrandissement à l'écran est du CSS (<code>image-rendering:pixelated</code>).</p>
<figure class="figure" style="width:600px;height:auto">
<img src="planche_nouveautes.png" alt="planche des nouveautes" style="width:600px;height:auto">
<figcaption><b>planche_nouveautes.png</b><br>300 × 470 px — policiers à pied, conducteur
éjecté, pompiers, camion de pompier, hangars industriels, caserne, port industriel</figcaption></figure>
<nav>
"""
parts = [HEAD]
ETIQUETTES = {'vehicules': 'Véhicules', 'vehicules/sprites_base': 'Sprites de base',
              'monde/tuiles': 'Tuiles', 'monde/toits': 'Toits',
              'monde/quartiers': 'Quartiers', 'monde/monuments': 'Monuments',
              'monde/tramway': 'Tramway', 'monde/train': 'Train',
              'monde/industrie': 'Industrie', 'monde/port': 'Port'}
for rel, titre, _, _ in SECTIONS:
    parts.append('  <a href="#%s">%s</a>\n' %
                 (rel.replace('/', '-'),
                  html.escape(ETIQUETTES.get(rel, titre.split(' — ')[0].split(' (')[0]))))
parts.append('</nav>\n')

for rel, titre, desc, k in SECTIONS:
    parts.append('<section id="%s">\n<h2>%s</h2>\n<p>%s</p>\n<div class="scroll">\n' %
                 (rel.replace('/', '-'), html.escape(titre), desc))
    for f in ls(rel, SKIP.get(rel, ())):
        w, h = size(os.path.join(A, rel, f))
        large = w > 900
        fig = 'figure large' if large else 'figure'
        st = '' if large else ' style="width:%dpx;height:auto"' % (w*k)
        parts.append('<figure class="%s"><img src="%s" alt="%s"%s>'
                     '<figcaption><b>%s</b><br>%d × %d px</figcaption></figure>\n'
                     % ('' if not large else 'large', html.escape(rel+'/'+f), html.escape(f),
                        st, html.escape(f), w, h))
    parts.append('</div>\n</section>\n')

parts.append('</body>\n</html>\n')
open(os.path.join(A, 'index.html'), 'w', encoding='utf-8').write(''.join(parts))
print('index.html :', os.path.getsize(os.path.join(A, 'index.html')), 'octets')
