// Escola Feliz — aplicação para computador (Windows e Mac)
const { app, BrowserWindow, shell, Menu } = require('electron');
const path = require('path');

if (!app.requestSingleInstanceLock()) app.quit();

function criarJanela() {
  const janela = new BrowserWindow({
    width: 1280, height: 860, minWidth: 900, minHeight: 600,
    title: 'Escola Feliz',
    icon: path.join(__dirname, 'www', 'icons', 'icon-512.png'),
    backgroundColor: '#ffc93c',
    autoHideMenuBar: true,
    webPreferences: { contextIsolation: true, sandbox: true }
  });
  janela.loadFile(path.join(__dirname, 'www', 'index.html'));
  // Ligações para a internet abrem no navegador, não dentro da app
  janela.webContents.setWindowOpenHandler(({ url }) => {
    if (/^https?:/i.test(url)) shell.openExternal(url);
    return { action: 'deny' };
  });
  janela.webContents.on('will-navigate', (e, url) => {
    if (/^https?:/i.test(url)) { e.preventDefault(); shell.openExternal(url); }
  });
}

app.on('second-instance', () => {
  const [j] = BrowserWindow.getAllWindows();
  if (j) { if (j.isMinimized()) j.restore(); j.focus(); }
});
app.whenReady().then(() => {
  if (process.platform !== 'darwin') Menu.setApplicationMenu(null);
  criarJanela();
  app.on('activate', () => { if (BrowserWindow.getAllWindows().length === 0) criarJanela(); });
});
app.on('window-all-closed', () => { if (process.platform !== 'darwin') app.quit(); });
