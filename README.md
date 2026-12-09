# SUPER TOP-CITY 1987 — v 1.1.0

<p align="center"><img src="assets/icone.png" alt="Icône : carré arrondi vert avec la voiture du joueur" width="128"></p>

**English** · [Français](#français)

<img src="screenshot.png" alt="In-game screenshot: a four-way junction in LIBERTY HEIGHTS with the player car, the HUD (money, wanted stars, timer) and the minimap" width="512">

*In-game capture — real 256 × 224 rendering, shown at 2× (money, wanted stars, timer,
minimap) · Capture du jeu — rendu réel 256 × 224, affiché ×2 (argent, étoiles de
recherche, chrono, mini-carte).*

## English

Top-down 8-bit action game, **a single file**: `SuperTopCity.html` (HTML + CSS + JS,
no external assets: everything is drawn pixel by pixel in canvases, 256 × 224).

Three fixed cities (`LIBERTY HEIGHTS`, `LE VIEUX PORT`, `NÉO-KOWLOON`), tram and
train, pedestrians and **busy traffic** (around 60 cars per city, which pull over
to let the police through), police on foot, fire truck (blazes), ambulance
(rescue missions), industrial harbour, cheat code, **four languages** (French,
English, Spanish, German) and a **light CRT effect** (scanlines, vignette, glass
glare), **off by default** — switch it on with the *CRT* entry of the main menu
or the **V** key.

### Play

Open `SuperTopCity.html` in a browser — or, to avoid any local restriction:

```bash
python3 -m http.server 8000
# then http://localhost:8000/SuperTopCity.html
```

Controls: arrows or WASD, **E** get in / get out, **Space** brake, **K** punch,
**F** shoot, **G** pistol, **H** rifle, **P** pause, **M** mute, **V** CRT filter
on/off. The language is changed in the main menu (*Language*, cycles FR → EN → ES → DE).

### Linux (AppImage)

`electron/` holds a minimal Electron wrapper (one window, no menu bar) that plays the
HTML file exactly as-is. A ready-made binary is attached to the
[**v1.1.0 release**](https://github.com/GitKernelDesign/Super-Top-City/releases/latest)
(`SuperTopCity-1.1.0-x86_64.AppImage`, 121 MB, with its `.sha256`). To build it
yourself:

```bash
cd electron
npm install      # Node 20+ ; downloads Electron (~120 MB)
npm run build    # -> dist/SuperTopCity-1.1.0-x86_64.AppImage (~121 MB)
```

Then `chmod +x dist/SuperTopCity-*.AppImage && ./dist/SuperTopCity-*.AppImage`.
The window opens at 1024 × 896 (the 256 × 224 canvas ×4); **F11** toggles full screen
and **Échap** leaves it. The AppImage is **not** committed: at 121 MB it is too heavy
for git. Its icon is `assets/icone.png` — a green rounded square holding the player's
car — also shipped in eight sizes under `electron/build/icons/`.

### Windows (portable and setup)

Two builds are attached to the
[**v1.1.0 release**](https://github.com/GitKernelDesign/Super-Top-City/releases/latest):

| File | What it is |
|---|---|
| `SuperTopCity-1.1.0-portable.exe` | a single file, no installation: run it and the game starts (the first launch unpacks to `%TEMP%`, a few seconds) |
| `SuperTopCity-1.1.0-Setup.exe` | classic installer: folder of your choice, Start-menu and desktop shortcuts, uninstaller |

Both are unsigned (no code-signing certificate), so Windows may show *Windows protected
your PC* on first run: **More info → Run anyway**. Rebuild them with
`cd electron && npm run build -- --win`; the icon comes from `build/icon.ico` (seven
sizes, 16 to 256 px).

### License

Free software under the **GNU General Public License, version 3 or later**
(`GPL-3.0-or-later`) — full text in [`LICENSE`](LICENSE).

The game, its code, graphics and sounds are covered: you may use, study, modify and
redistribute it, including modified versions, provided you **keep the same licence**
(copyleft) and **credit the author**. The GPL also allows commercial use; it does not
allow turning a derivative into proprietary software.

```
Copyright (C) 2026 GitKernelDesign
SPDX-License-Identifier: GPL-3.0-or-later
```

The game ships as-is, in its preferred form for modification: `SuperTopCity.html` holds
the whole readable source, with no build step. Reference text:
<https://www.gnu.org/licenses/gpl-3.0.html>.

### Assets

`assets/` holds every PNG extracted from the game (open `assets/index.html` for the
gallery), the recap sheet and the detailed documentation: `assets/README.md` (in French).

---

## Français

Jeu d'action urbain en vue de dessus, graphisme 8 bits, **un seul fichier** :
`SuperTopCity.html` (HTML + CSS + JS, aucune ressource externe : tout est dessiné
au pixel dans des canvas, 256 × 224).

Trois villes fixes (`LIBERTY HEIGHTS`, `LE VIEUX PORT`, `NÉO-KOWLOON`), tramway et
train, piétons et une **circulation dense** (environ 60 voitures par ville, qui se
rangent pour laisser passer la police), police à pied, camion de pompiers
(incendies), ambulance (mission de secours), port industriel, cheat code,
**quatre langues** (français, anglais, espagnol, allemand) et un **léger effet
CRT** (lignes de balayage, vignettage, reflet de verre), **éteint par défaut** —
on l'allume par l'entrée *CRT* du menu principal ou la touche **V**.

### Jouer

Ouvrir `SuperTopCity.html` dans un navigateur — ou, pour éviter tout blocage local :

```bash
python3 -m http.server 8000
# puis http://localhost:8000/SuperTopCity.html
```

Commandes : flèches ou WASD, **E** monter/descendre, **Espace** freiner, **K** frapper,
**F** tirer, **G** pistolet, **H** fusil, **P** pause, **M** muet, **V** filtre CRT
(actif/inactif). La langue se change dans le menu principal (*Langue*, cycle
FR → EN → ES → DE).

### Linux (AppImage)

`electron/` contient une enveloppe Electron minimale (une fenêtre, sans barre de
menus) qui joue le fichier HTML tel quel. Un binaire tout prêt est joint à la
[**release v1.1.0**](https://github.com/GitKernelDesign/Super-Top-City/releases/latest)
(`SuperTopCity-1.1.0-x86_64.AppImage`, 121 Mo, avec son `.sha256`). Pour la
construire toi-même :

```bash
cd electron
npm install      # Node 20+ ; télécharge Electron (~120 Mo)
npm run build    # -> dist/SuperTopCity-1.1.0-x86_64.AppImage (~121 Mo)
```

Puis `chmod +x dist/SuperTopCity-*.AppImage && ./dist/SuperTopCity-*.AppImage`.
La fenêtre s'ouvre en 1024 × 896 (le canevas 256 × 224 ×4) ; **F11** bascule en plein
écran, **Échap** en sort. L'AppImage n'est **pas** versionnée : 121 Mo, trop lourd
pour git. Son icône est `assets/icone.png` — un carré arrondi vert avec la voiture du
joueur — également livrée en huit tailles dans `electron/build/icons/`.

### Windows (portable et setup)

Deux binaires sont joints à la
[**release v1.1.0**](https://github.com/GitKernelDesign/Super-Top-City/releases/latest) :

| Fichier | Ce que c'est |
|---|---|
| `SuperTopCity-1.1.0-portable.exe` | un seul fichier, sans installation : on le lance, le jeu démarre (le premier démarrage décompresse dans `%TEMP%`, quelques secondes) |
| `SuperTopCity-1.1.0-Setup.exe` | installateur classique : dossier au choix, raccourcis menu Démarrer et bureau, désinstalleur |

Les deux sont non signés (pas de certificat de signature de code) : Windows peut
afficher *Windows a protégé votre PC* au premier lancement — **Informations
complémentaires → Exécuter quand même**. Pour les reconstruire :
`cd electron && npm run build -- --win` ; l'icône vient de `build/icon.ico` (sept
tailles, de 16 à 256 px).

### Licence

Logiciel libre sous **GNU General Public License, version 3 ou ultérieure**
(`GPL-3.0-or-later`) — texte intégral dans [`LICENSE`](LICENSE).

Le jeu, son code, ses graphismes et ses sons sont couverts : tu peux l'utiliser,
l'étudier, le modifier et le redistribuer, y compris sous forme modifiée, à condition
de **conserver la même licence** (copyleft) et de **citer l'auteur**. La GPL autorise
aussi un usage commercial ; en revanche elle ne permet pas de rendre une version
dérivée propriétaire.

```
Copyright (C) 2026 GitKernelDesign
SPDX-License-Identifier: GPL-3.0-or-later
```

Le jeu est distribué tel quel, dans sa forme préférée pour la modification : le fichier
`SuperTopCity.html` contient tout le code source lisible, sans étape de compilation.
Texte de référence : <https://www.gnu.org/licenses/gpl-3.0.html> (et sa
[traduction française non officielle](https://www.gnu.org/licenses/gpl-3.0.fr.html)).

### Ressources

`assets/` contient tous les PNG extraits du jeu (galerie à ouvrir : `assets/index.html`),
la planche récapitulative et la documentation détaillée : `assets/README.md`.
