// Préparation de l'AppImage : le jeu est un seul HTML, on le copie ici pour
// qu'il entre dans l'archive, et on vérifie que le binaire Electron est là.
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const nm = path.join(__dirname, 'node_modules', 'electron');
if (!fs.existsSync(nm)) {
  console.error('Dépendances absentes : lance « npm install » dans electron/.');
  process.exit(1);
}
// npm 11 et suivants bloquent les scripts d'installation : le binaire Electron
// n'est alors pas téléchargé, on relance son installateur au besoin.
if (!fs.existsSync(path.join(nm, 'dist'))) {
  console.log('binaire Electron absent : téléchargement…');
  execFileSync(process.execPath, [path.join(nm, 'install.js')], { stdio: 'inherit' });
}

const src = path.join(__dirname, '..', 'SuperTopCity.html');
const dst = path.join(__dirname, 'SuperTopCity.html');
fs.copyFileSync(src, dst);
console.log('jeu copié : SuperTopCity.html (%d Ko)', Math.round(fs.statSync(dst).size / 1024));
