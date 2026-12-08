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

## Ressources

`assets/` contient tous les PNG extraits du jeu (galerie à ouvrir : `assets/index.html`),
la planche récapitulative et la documentation détaillée : `assets/README.md`.
