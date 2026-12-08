# SUPER TOP-CITY 1987 — v 1.0.0

Jeu d'action urbain en vue de dessus, graphisme 8 bits, **un seul fichier** :
`SuperTopCity.html` (HTML + CSS + JS, aucune ressource externe : tout est dessiné
au pixel dans des canvas, 256 × 224).

Trois villes fixes (`LIBERTY HEIGHTS`, `LE VIEUX PORT`, `NÉO-KOWLOON`), tramway et
train, piétons et circulation, police à pied, camion de pompiers (incendies),
ambulance (mission de secours), port industriel, cheat code, **quatre langues**
(français, anglais, espagnol, allemand).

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

**Creative Commons Attribution — Pas d'utilisation commerciale — Partage dans les mêmes
conditions 4.0 International (CC BY-NC-SA 4.0)** — texte intégral dans [`LICENSE`](LICENSE).

Tu peux jouer, copier, modifier et redistribuer le jeu et ses ressources (code et
graphismes) à trois conditions : **citer l'auteur** (*GitKernelDesign*), **ne pas en
faire un usage commercial**, et **partager tes versions modifiées sous la même licence**.

```
SPDX-License-Identifier: CC-BY-NC-SA-4.0
© 2026 GitKernelDesign
```

Résumé lisible et texte de référence :
<https://creativecommons.org/licenses/by-nc-sa/4.0/> (et sa [traduction française](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.fr)).

## Ressources

`assets/` contient tous les PNG extraits du jeu (galerie à ouvrir : `assets/index.html`),
la planche récapitulative et la documentation détaillée : `assets/README.md`.
