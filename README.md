# SUPER TOP-CITY 1987 — v 1.0.0

Jeu d'action urbain en vue de dessus, graphisme 8 bits, **un seul fichier** :
`SuperTopCity.html` (HTML + CSS + JS, aucune ressource externe : tout est dessiné
au pixel dans des canvas, 256 × 224).

Trois villes fixes (`LIBERTY HEIGHTS`, `LE VIEUX PORT`, `NÉO-KOWLOON`), tramway et
train, piétons et circulation, police à pied, camion de pompiers (incendies),
ambulance (mission de secours), port industriel, cheat code, **quatre langues**
(français, anglais, espagnol, allemand).

<img src="screenshot.png" alt="Capture d'écran du jeu : carrefour de LIBERTY HEIGHTS, voiture du joueur à l'arrêt, HUD argent et étoiles de recherche, mini-carte en bas à droite" width="512">

*Capture d'écran du jeu en pleine partie (rendu réel, 256 × 224, agrandi ×2) :
carrefour à quatre voies, voiture du joueur au centre, HUD (argent, étoiles de
recherche, chrono) et mini-carte du quartier.*

## Jouer

Ouvrir `SuperTopCity.html` dans un navigateur — ou, pour éviter tout blocage local :

```bash
python3 -m http.server 8000
# puis http://localhost:8000/SuperTopCity.html
```

Commandes : flèches ou WASD, **E** monter/descendre, **Espace** freiner, **K** frapper,
**F** tirer, **G** pistolet, **H** fusil, **P** pause, **M** muet. La langue se change
dans le menu (*Langue*).

## Licence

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

## Ressources

`assets/` contient tous les PNG extraits du jeu (galerie à ouvrir : `assets/index.html`),
la planche récapitulative et la documentation détaillée : `assets/README.md`.
