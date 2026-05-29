const { app, BrowserWindow } = require('electron');

let win;

function createWindow() {
    win = new BrowserWindow({
        width: 1200,
        height: 800,
        icon: 'assets/icon.ico'
    });
    
    win.loadURL('http://localhost:8000');
    win.maximize();
}

app.whenReady().then(createWindow);