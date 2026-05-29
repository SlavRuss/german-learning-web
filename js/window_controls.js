// frontend/js/window_controls.js
if (window.isElectron) {
    const controls = document.createElement('div');
    controls.className = 'window-controls';
    controls.innerHTML = `
        <button class="window-btn window-btn-min">─</button>
        <button class="window-btn window-btn-max">□</button>
        <button class="window-btn window-btn-close">✕</button>
    `;
    document.body.appendChild(controls);
    document.body.classList.add('electron-mode');
    
    document.querySelector('.window-btn-min')?.addEventListener('click', () => {
        if (window.electronAPI) window.electronAPI.minimize?.();
    });
    
    document.querySelector('.window-btn-max')?.addEventListener('click', () => {
        if (window.electronAPI) window.electronAPI.maximize?.();
    });
    
    document.querySelector('.window-btn-close')?.addEventListener('click', () => {
        window.quitApp();
    });
}