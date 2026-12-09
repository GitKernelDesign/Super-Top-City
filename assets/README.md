# Ressources graphiques — SUPER TOP-CITY 1987 (v 1.1.0)

Tous les visuels du jeu `SuperTopCity.html`, sortis en PNG séparés.

Le jeu ne charge aucune image : il **dessine ses sprites au pixel**, en JavaScript,
dans des canvas. Ces fichiers ne sont donc pas des captures d'écran ni des
agrandissements : on rejoue les mêmes fonctions de dessin (`paintCar`, `paintMoto`,
`drawRoof`, `glyphCanvas`, `drawPed`, `drawMenu`…) dans un canvas logiciel, puis on
encode le résultat en PNG. Ce que tu vois ici est exactement ce que le jeu affiche,
à la résolution d'origine.

Ouvre **`index.html`** pour tout parcourir d'un coup d'œil (galerie avec agrandissement
pixel-perfect) ; `planche_nouveautes.png` rassemble en une image les derniers ajouts
(policiers à pied, conducteur éjecté, pompiers et camion de pompier, hangars industriels,
caserne, hôpital et ambulance, port industriel).

## Les trois cartes

| # | Nom | Inspiration | Architecture | Ce qui change |
|---|---|---|---|---|
| 1 | `LIBERTY HEIGHTS` | États-Unis | simple | grille régulière (7 % d'îlots fusionnés), grands immeubles, parkings asphaltés — **ni tramway ni train** |
| 2 | `LE VIEUX PORT` | Europe | moyenne | maisons à toits de tuiles, cours de gravier, îlots fusionnés (27 %), places et bassins — **tramway, pas de train**, **port industriel sur toute la rangée du haut** |
| 3 | `NÉO-KOWLOON` | Asie (Tokyo) | complexe | labyrinthe : 55 % d'îlots fusionnés (jusqu'à 2 × 2 et plus), Sumida, monuments — **tramway et train** |

Dans les trois villes, **10 % des pâtés** forment des **zones industrielles** : quatre
grappes de hangars à sheds — toiture métallique, verrières, cheminée à bande rouge,
silos, quais de chargement et cour bétonnée — collées aux quatre bords de la carte,
**jamais au centre**. Elles évitent la caserne des pompiers, l'hôpital, les monuments
de NÉO-KOWLOON et la Sumida. Sur `LE VIEUX PORT`, la **rangée du haut** n'est pas
bâtie : c'est le port (voir plus bas).

Chaque carte a une **graine fixe** : la ville est identique à chaque chargement, et
on choisit la sienne dans le menu (*Choisir la carte*). Le menu offre quatre entrées :
*Lancer le jeu*, *Règles du jeu* (un simple mémo des commandes : se déplacer, agir),
*Choisir la carte* et *Langue*.

## Langues — version 1.1.0

Le jeu est **intégralement traduit** en quatre langues : **français** (langue de
référence), **anglais**, **espagnol** et **allemand**.

- menu principal → dernière entrée *LANGUE* : on l'ouvre avec **Entrée** et elle
  tourne **FR → EN → ES → DE** ; le choix est retenu d'une session à l'autre
  (`localStorage`, avec repli silencieux si le navigateur le refuse) ;
- **tout** passe par la fonction `TRAD()` : menus, écran de commandes, choix de
  carte, HUD (jauge de fuite, chronos d'incendie et de secours, prompts de tram et
  de train), messages de mission, écran d'arrestation et de game over, étiquettes
  d'armurerie et noms de véhicules ;
- les clés du dictionnaire sont les **phrases françaises elles-mêmes**, ce qui rend
  le fichier lisible : `TRAD('FEU ! FONCE AU MARQUEUR')` ; le dictionnaire
  (`DICO`) donne pour chaque clé un triplet `[anglais, espagnol, allemand]` et gère
  les **gabarits** `{0}`, `{1}` pour les nombres et les durées ;
- la police bitmap du jeu a reçu les glyphes qui manquaient : **Ñ** (espagnol) et
  **Ä** (allemand), en plus des accents déjà présents (É È Ê Ë À Â Ô Ö Ü Ç Í Ó) ;
  le ß est écrit « SS » et les accents espagnols évités (texte en capitales) ;
- la version s'affiche en haut à droite du menu (**V 1.1.0**) et dans le titre de
  la page.

## NÉO-KOWLOON, Tokyo vue de dessus

La troisième carte est une carte de monde de RPG, peinte dans la carte elle-même
(rien n'est plaqué à l'écran) :

- **Sumida** : un fleuve continu sur toute la largeur, avec quais au nord, cinq
  **ponts rouges** qui sont les seuls passages — l'axe routier qui longe la rive
  reste praticable. Chaque pont est **symbolisé sur la carte** : tablier de même
  asphalte que l'avenue (la chaussée se lit d'une rive à l'autre, axe compris),
  deux garde-corps rouges à lisse claire, piles sous la lisse, **culées de pierre**
  sur les deux rives et **ombre tramée de 50 %** portée sur l'eau ; les cinq ponts
  figurent aussi en **encoches rouges et blanches** sur la mini-carte, pour qu'on
  voie du premier coup d'œil où traverse la Sumida ;
- **Shibuya** : le carrefour en damier de 48 × 48 px avec ses zébrures et son feu
  piéton cyan ;
- **Tokyo Tower**, **pagode et hall de Senso-ji** à Asakusa, **sanctuaires** et
  **portiques torii**, **tours vitrées de Shinjuku**, **boutiques à néons
  d'Akihabara**, **parc d'Ueno** et ses cerisiers en fleurs ;
- **ruelles** : distributeurs automatiques contre les murs, poches de verdure entre
  les bâtiments ;
- étiquettes de quartier façon carte de monde (SHINJUKU, UENO, ASAKUSA, AKIHABARA,
  SHIBUYA, SUMIDA), ombres en trame de 50 %, palette rétro, bords nets.

## LE VIEUX PORT, le port industriel

Toute la **rangée de pâtés du haut** de la carte européenne est remplacée par un
port de commerce, peint dans la carte comme le reste :

- **la mer** occupe les quatre premières rangées de tuiles, puis **le quai de béton**
  (dalles, couronnement, ligne jaune de sécurité) et la promenade ; les avenues
  descendent jusqu'au quai et s'y arrêtent. On s'y promène à pied (le quai et les
  pontons sont piétons) ; le trafic, lui, ne quitte jamais la chaussée ;
- **à l'ouest, la pêche** : trois doigts de **ponton** en planches, chacun avec deux
  **petits bateaux de pêche** de chaque bord (coque peinte, pont de bois, rouf,
  casiers, mât et feu, amarre au ponton), la **criée** et la **glacière** sur le
  quai, caisses et casiers empilés ;
- **au centre, le terminal à conteneurs** : deux **porte-conteneurs** à couple
  (coque à étrave pointue, pont chargé de conteneurs colorés en travées, passerelle
  blanche, cheminée, défenses le long du quai), quatre **portiques de quai** — pieds
  sur le rail, flèche en treillis par-dessus le navire, chariot, spreader et
  conteneur — et des **rangées de conteneurs** empilés (douze en tout) ;
- **à l'est, la grue de levage** (socle à marquage de sécurité, couronne, longue
  flèche en treillis vers le large, contrepoids, conteneur au câble), l'**entrepôt**
  du port et, au bout de son **môle**, le **phare** : tour ronde à bandes rouges et
  blanches, galerie, lanterne et feu, ombre ronde en trame et faisceau vers le large ;
- **bornes d'amarrage** peintes le long du quai et **rails des portiques** sur le
  terre-plein ; deux nouvelles **tuiles de sol** : le **quai** (dalles de béton,
  couronnement et ligne jaune côté eau) et le **ponton** (bois, lisses, clous).

## Tramway

Une ligne de tramway fait le tour du centre-ville, sur `LE VIEUX PORT` et
`NÉO-KOWLOON` (`LIBERTY HEIGHTS` n'en a pas) :

- **rails au sol** (traverses + deux rails, **sans ombre**) le long des avenues, avec de
  vraies **courbes** aux quatre angles ;
- là où le tracé traverse un pâté de maisons (ou la Sumida à NÉO-KOWLOON), la ligne
  **monte sur un viaduc** : rampe d'accès, tablier, garde-corps, rails et **ombre en
  trame de 50 %** portée sur les toits ;
- **trois rames** minimum **78 px** d'écart ; elles se suivent sans jamais se rattraper
  (un convoi qui se resserre) mais sont **réparties sur toute la ligne** au départ ;
- **six à huit stations**, toutes au sol, avec quai, abri et panneau ; la rame marque
  l'arrêt **7 secondes** à chaque station, et tout le convoi s'arrête avec elle ;
- on monte avec **E** (à pied, à côté d'une rame arrêtée), on redescend avec **E** ;
- on peut **rouler sur les rails** en voiture ; sur le viaduc il n'y a plus de
  collision avec les maisons du dessous, mais **passer par-dessus bord = game over** ;
- la **rampe** monte **droite**, dans l'axe de la voie, sans jamais casser d'angle,
  et **ne se pose jamais sur la chaussée** : la pente est prise dans le pâté
  d'immeubles, du bord du pâté au tablier qui occupe le milieu. Elle s'éclaire en
  montant et se termine par une **culée de pierre** au sol ;
- **la rame grossit avec la hauteur** (+14 % sur le viaduc) : elle paraît monter
  vers la caméra ;
- les **arrêts** sont sur les trottoirs ou en bord de pâté, jamais sur la chaussée.

## Train

Une voie ferrée fait le tour de la ville, à l'extérieur de la ligne de tramway (elle
ne la croise jamais). **`NÉO-KOWLOON` seulement** : `LIBERTY HEIGHTS` et
`LE VIEUX PORT` n'ont pas de train.

- **rails au sol uniquement, sans ombre** : ballast en trame et traverses, deux rails
  clairs, dessinés aussi bien sur l'asphalte que dans les corridors ouverts dans les
  pâtés de maisons ;
- la voie **traverse la rivière** (là où le tracé passe sur un pont, les rails suivent
  le tablier) ;
- **trois véhicules solidaires** : une locomotive jaune et deux wagons bleus, qui se
  suivent à 46 px et ne se rattrapent jamais ;
- **gares** posées sur le trottoir (quai, abri bleu, panneau jaune au pictogramme de
  motrice) : le train s'y arrête **7 secondes**, comme le tramway ;
- on monte avec **E** à côté d'une voiture à l'arrêt, on redescend avec **E** en gare ;
- **le train et les tramways poussent tout ce qui bloque la voie** : voiture du joueur
  comme du trafic, à l'arrêt comme en marche ; la caisse est écartée de côté (ou
  traînée le long de la voie si un mur l'en empêche), freinée et fait des étincelles ;
- **à pied, on ne traverse ni une voiture, ni une rame, ni un wagon** : il faut en faire
  le tour ; l'ouverture (**E**) reste possible à 26 px. La règle vaut pour **tout le
  monde** : aucun piéton ne passe à travers une caisse (la tienne comprise), et quand
  un véhicule arrive droit sur eux ils **se poussent sur le côté** pour le laisser
  passer — la rue se dégage devant le camion de pompiers et devant l'ambulance ;
- les piétons **volent toujours une caisse garée** (berline, taxi, camion de
  livraison, bécane) : ils marchent jusqu'à elle et repartent au volant. En revanche
  **personne ne monte dans le camion de pompiers, dans l'ambulance ni dans une
  voiture de police** : ces véhicules restent à leur place, réservés au joueur ;

## Hôpital et ambulance

Chaque carte a un **hôpital**, sur un pâté entier comme la caserne (jamais collé à
elle, jamais sur une zone industrielle) :

- toit plat blanc, **grande croix rouge** sur panneau clair, **héliport** cerclé de
  rouge avec son H dans un angle, édicules techniques, et **entrée des urgences**
  tournée vers la rue (auvent rouge et blanc) ;
- l'**ambulance** attend devant les urgences : caisse blanche à bande rouge, croix
  sur la cellule, vitres arrière, **gyrophare bleu** (16 × 30 px, comme le camion de
  pompiers, avec ses 32 rotations) ;
- on **monte dedans avec E**, comme dans le camion de pompiers. Un appel tombe
  alors : « APPEL : UN BLESSÉ — FONCE AU MARQUEUR ». Un **blessé est allongé** au
  marqueur, dans une flaque ; on se gare dessus ( moins de 55 px/s, à moins de
  16 px) pour le charger, puis on le **ramène aux urgences** (marqueur H) ;
- le **délai est calculé sur les distances** (aller + retour + 12 s de manœuvre) et
  s'affiche en haut de l'écran avec une jauge : « BLESSE 18 S » puis « URGENCES 9 S » ;
- **arrivée à temps : +25 $** ; **trop tard : −20 $** (« TROP TARD ! LE BLESSÉ EST
  PERDU ») ;
- abandonnée loin des urgences, l'ambulance **rentre toute seule au bout d'une
  minute** (l'appel est annulé) ; détruite, l'hôpital en regarnit une au bout d'une
  minute également ;
- les **piétons ne volent jamais** un véhicule de secours, et un pompier ou une
  ambulance qui roule vite **n'est pas verbalisé** par les agents à pied.

## Police

- **trois agents en faction** sur les trottoirs de chaque carte : uniforme bleu nuit,
  casquette à insigne dorée, radio à la main ; ils restent dans un rayon de 60 px ;
- **excès de vitesse** : passer à plus de 110 px/s à moins de 72 px d'un agent, alors
  qu'on n'est pas encore recherché, et il **appelle du renfort** (radio visible,
  « EXCÈS DE VITESSE — RENFORT APPELÉ ! ») : une voiture de police surgit aussitôt.
  **Si la police est déjà à tes trousses, rien ne se passe** ; **les véhicules de
  secours (camion de pompiers, ambulance) ne sont jamais verbalisés** : on ne les
  suit pas, on les laisse passer ;
- **à pied, la voiture de police pile** à moins de 190 px et **deux agents en
  descendent** pour te courir après (58 px/s contre tes 62 px/s) : au contact, c'est
  l'arrestation. Si tu les distancies de plus de 430 px, ils regagnent la voiture,
  qui reprend la chasse et redéploie plus loin ;
- **on ne frappe pas un agent à pied** : il **esquive** le coup de poing (il recule
  d'un pas, pas de butin, il n'est pas tué), saisit sa radio et te signale —
  « IL ESQUIVE — ON NE FRAPPE PAS UN AGENT ! » : tu deviens recherché et la police
  se lance à tes trousses. Les autres piétons, eux, encaissent toujours le coup ;
- les agents **ne volent jamais de voiture** et **ne traversent pas les murs** ; un
  agent renversé compte comme un piéton fauché (crime +1) ;
- **la circulation se range** sur le côté dès qu'une sirène approche à moins de
  112 px : les voitures se décalent de 13 px vers le trottoir opposé, lèvent le pied
  et pilent si le véhicule prioritaire est juste devant, puis reprennent leur file
  dès qu'il est passé. Même chose pour le **camion de pompiers** et l'**ambulance**
  quand on les conduit (un véhicule de secours à l'arrêt, lui, ne fige pas la rue).

## Cheat code

Un seul, le même sur les trois cartes : **tape `cash`** au clavier pour encaisser
**1500 $**. Il n'est valable qu'**en début de partie**, tant que le personnage n'a
pas bougé (12 px de tolérance) : dès qu'on a roulé ou marché, la frappe répond
« CHEAT CASH REFUSÉ : TU AS DÉJÀ BOUGÉ ». Il revient à neuf après une nouvelle
partie ou un changement de carte. La touche finale `h` est avalée par le code, elle
n'achète donc pas de fusil au passage.

## Icône

L'icône du jeu, à la manière de macOS : un **carré arrondi vert** (dégradé du vert
clair en haut au vert profond en bas, reflet de verre sur le bord haut), la
**voiture du joueur** au centre — le sprite 12 × 18 du jeu, agrandi au plus près
pour garder les pixels nets — et une ombre douce sous la caisse.

- `icone.png` (racine des ressources) : l'original **1024 × 1024**, avec ses coins
  transparents ; c'est le fichier utilisé par l'AppImage Linux (`electron/build/icons/`) ;
- `icones/` : les tailles dérivées **512, 256, 128, 64, 32, 24 et 16 px**, pour les
  docks et les gestionnaires de fichiers.

Le carré mesure 824 px de côté sur 1024 (marges de 100 px) et son rayon de coin est
de 185 px, comme les icônes du système. Les découpes sont calculées par une fonction
de distance signée : les bords restent lisses à toutes les tailles.

## Arborescence

| Dossier | Contenu | Fichiers |
|---|---|---|
| `apercus/` | écrans complets 256 × 224 : menu (français, anglais, espagnol, allemand), commandes, choix de carte, une partie par ville, poursuite à pied, pause, arrestation, game over | 14 |
| `monde/cartes/` | les trois villes en entier (2016 × 2016) + leur vignette de mini-carte (72 × 72) | 6 |
| `monde/tuiles/` | tuiles de sol 16 × 16 : asphalte, égout, marquage, passage piéton, trottoir, bordure, pelouse, arbre, cour, allée, bassin, cerisier, parvis, distributeur, **quai**, **bordure de quai**, **ponton** | 17 |
| `monde/toits/` | immeubles, maisons, magasins (quatre coloris), hangars industriels (quatre teintes), caserne des pompiers et hôpital (deux orientations chacun), enseigne et porte d'armurerie | 22 |
| `monde/quartiers/` | un pâté de maisons représentatif par carte, 144 × 144 | 3 |
| `monde/industrie/` | deux pâtés industriels autour d'une grappe de hangars, par carte, 288 × 288 | 3 |
| `monde/port/` | le port du VIEUX PORT découpé dans la carte : ponton de pêche, terminal à conteneurs, porte-conteneurs, grue de levage et phare | 4 |
| `monde/tramway/` | la voie au sol, un quai, la rampe et le viaduc, découpés dans la carte | 3 |
| `monde/train/` | la voie ferrée (ballast, traverses, rails) et une gare sur trottoir, découpées dans la carte | 2 |
| `monde/monuments/` | les pièces uniques de NÉO-KOWLOON : Tokyo Tower, pagode et hall de Senso-ji, tour de Shinjuku, boutique néon, sanctuaire, pont de la Sumida, carrefour de Shibuya | 8 |
| `vehicules/` | planches de 32 rotations par véhicule (dont tramway, locomotive, wagon, camion de pompier et ambulance) | 31 |
| `vehicules/sprites_base/` | le même véhicule, non tourné, avant en haut, plus les six pilotes de moto | 32 |
| `personnages/` | piétons (7 couleurs × 2 images de marche), joueur à pied, coup de poing, client de taxi, policier (marche, radio, cinq carnations), conducteur éjecté, pompier (2 images) | 26 |
| `interface/` | police bitmap 5 × 7, étoiles de recherche, exemple de texte | 4 |
| `effets/` | fumée, brûlure, sang, 3 images d'explosion, marqueurs de mission | 8 |
| `icones/` | l'icône du jeu en 512, 256, 128, 64, 32, 24 et 16 px (l'original 1024 px est `icone.png` à la racine) | 7 |

190 PNG dans les dossiers ci-dessus + `planche_nouveautes.png` et `icone.png` à la racine, soit **192**, fond transparent partout où c'est utile.

## Conventions

**Planches de rotations (véhicules).** Une planche = 32 images carrées côte à côte.
L'image `0` montre le véhicule tourné vers le **haut**, puis l'angle augmente de
`11,25°` par image dans le sens horaire. C'est le découpage du jeu lui-même
(`buildSprite` / `sprIndex`) :

```js
// index de l'image pour un cap "ang" (radians)
const i = Math.round((ang + Math.PI/2) / (Math.PI*2/32)) & 31;
```

Taille d'une case : **24 px** pour les berlines (voiture 12 × 18), **36 px** pour
les camions (16 × 28), **18 px** pour les motos (8 × 12).

**Tramway.** La caisse mesure 13 × 36 px (toit vu de dessus, avant vers le haut) et
suit le même découpage en 32 rotations que les voitures ; la case de la planche fait
42 px.

**Train.** Même principe : `locomotive.png` (caisse 13 × 40, case de 42 px) et
`wagon.png` (caisse 13 × 36, case de 42 px), plus leurs versions non tournées dans
`vehicules/sprites_base/`.

**Motos.** Trois jeux par couleur de bécane (rouge, bleue, verte, jaune) :
`moto_<couleur>.png` (un **pilote de la circulation** au guidon),
`moto_<couleur>_stationnee.png` (bécane **vide**, garée) et
`moto_<couleur>_joueur.png` (le **personnage du joueur** sur la moto). Les pilotes
sont de vrais personnages — veste, carnation, cheveux ou casque et visière — au
nombre de **six**, associés aux quatre coloris de bécane : **24 sprites** de
circulation, les mêmes sur les trois cartes. `sprites_base/motos_pilotes.png`
les montre tous côte à côte. Le pilote éjecté quand on vole une moto est
**celui de la moto** (même veste, même carnation), et un piéton qui enfourche une
bécane garée devient son pilote.

**Villes.** Les cartes complètes sont les plans exacts des trois villes fixes du jeu
(une graine chacune), pas des exemples : ce sont les mêmes à chaque partie.

**Couleurs.** Palette NES-like. Les images sont en RGBA 8 bits, sans compression
avec perte ; aucune image n'a été retouchée après rendu.

## Régénérer

`_outils/` contient la chaîne d'extraction (à relancer si le jeu change) :

```bash
pip install mini-racer
python3 assets/_outils/extraire.py            # réécrit tous les PNG
python3 assets/_outils/planche_nouveautes.py  # réécrit planche_nouveautes.png
python3 assets/_outils/faire_la_galerie.py    # réécrit index.html
```

- `cv_shim.js` — canvas 2D minimal (fillRect, drawImage, rotation, `source-in`…),
  en voisin le plus proche pour rester fidèle au pixel art ;
- `pngtool.py` — écriture/lecture PNG en Python pur (zlib), sans Pillow ;
- `extraire.py` — rejoue les fonctions de dessin du jeu et écrit les fichiers ;
- `planche_nouveautes.py` — la planche récapitulative des derniers ajouts, dessinée avec
  les mêmes fonctions (`drawPed`, `drawRoof`, `text`) et légendée avec la police du jeu.

L'extraction est déterministe : deux exécutions donnent des PNG identiques.

## Licence

Tout ce dossier (les PNG, la galerie, les scripts d'extraction et cette documentation)
est publié sous **GNU General Public License v3.0 ou ultérieure**, comme le jeu :
réutilisation, modification et redistribution libres, à condition de conserver la même
licence et de citer *GitKernelDesign*. Texte intégral : `../LICENSE`.
