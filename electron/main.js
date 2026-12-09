// Fenêtre Electron de SUPER TOP-CITY 1987.
// Le jeu est un seul fichier HTML : on le charge tel quel, sans intégration Node.
const { app, BrowserWindow, Menu, shell } = require('electron');
const path = require('path');

const JEU = path.join(__dirname, 'SuperTopCity.html');

function creerFenetre() {
  const win = new BrowserWindow({
    width: 1024,            // 256 x 224 au facteur 4
    height: 896,            // 224 x 4
    minWidth: 512,
    minHeight: 448,
    backgroundColor: '#000000',
    title: 'SUPER TOP-CITY 1987',
    icon: path.join(__dirname, 'build', 'icons', '1024x1024.png'),
    autoHideMenuBar: true,
    webPreferences: {
      contextIsolation: true,
      nodeIntegration: false,
      backgroundThrottling: false,   // le jeu continue quand la fenêtre perd le focus
      spellcheck: false
    }
  });

  win.loadFile(JEU);

  // F11 : plein écran ; Échap : on en sort (le jeu utilise Échap pour ses menus,
  // on ne l'intercepte donc que si la fenêtre est en plein écran)
  win.webContents.on('before-input-event', (evt, touche) => {
    if (touche.type !== 'keyDown') return;
    if (touche.key === 'F11') { win.setFullScreen(!win.isFullScreen()); evt.preventDefault(); }
    else if (touche.key === 'Escape' && win.isFullScreen()) { win.setFullScreen(false); evt.preventDefault(); }
  });

  // un lien externe s'ouvre dans le navigateur, jamais dans la fenêtre du jeu
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (/^https?:/.test(url)) shell.openExternal(url);
    return { action: 'deny' };
  });

  return win;
}

app.whenReady().then(() => {
  Menu.setApplicationMenu(null);
  creerFenetre();
  app.on('activate', () => {
    if (BrowserWindow.getAllWindows().length === 0) creerFenetre();
  });
});

app.on('window-all-closed', () => {
  if (process.platform !== 'darwin') app.quit();
});
