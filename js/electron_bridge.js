(function() {
    if (window.electronAPI) {
        console.log('Running in Electron mode');
        
        const originalFetch = window.fetch;
        window.fetch = function(url, options) {
            if (typeof url === 'string' && url.startsWith('/')) {
                url = 'http://localhost:8000' + url;
            }
            return originalFetch.call(this, url, options);
        };
        
        window.isElectron = true;
        window.platform = window.electronAPI.platform;
        
        window.quitApp = function() {
            if (window.confirm('Вы уверены, что хотите выйти?')) {
                window.electronAPI.quit();
            }
        };
        
        document.addEventListener('keydown', function(e) {
            if (e.ctrlKey && e.key === 'q') {
                window.quitApp();
            }
        });
    } else {
        console.log('Running in browser mode');
        window.isElectron = false;
    }
})();