document.addEventListener('DOMContentLoaded', () => {
    const navActions = document.getElementById('nav-actions');
    const heroCtaContainer = document.getElementById('hero-cta-container');
    
    const tckn = getAuthTckn();

    if (tckn) {
        // Logged In State
        navActions.innerHTML = `
            <div class="logged-in-group">
                <span id="welcome-text" style="color:var(--text-main); font-weight:500;">Hoş geldin, <b>${tckn}</b></span>
                <button onclick="window.location.href='dashboard.html'" class="btn btn-primary" style="padding: 8px 16px;">Tahlil Yükle</button>
                <button onclick="logout()" class="btn btn-outline" style="padding: 8px 16px;"><i class="fa-solid fa-right-from-bracket"></i></button>
            </div>
        `;
        
        heroCtaContainer.innerHTML = `
            <button onclick="window.location.href='dashboard.html'" class="btn btn-primary" style="font-size: 1.1rem; padding: 16px 32px;">Panele Git <i class="fa-solid fa-arrow-right" style="margin-left:8px;"></i></button>
            <button onclick="window.location.href='history.html'" class="btn btn-outline" style="font-size: 1.1rem; padding: 16px 32px;">Geçmiş Analizler</button>
        `;
    } else {
        // Not Logged In State
        navActions.innerHTML = `
            <div class="auth-buttons-group">
                <button onclick="window.location.href='login.html'" class="btn btn-outline" style="padding: 8px 16px;">Giriş Yap</button>
                <button onclick="window.location.href='register.html'" class="btn btn-primary" style="padding: 8px 16px;">Kayıt Ol</button>
            </div>
        `;
        
        heroCtaContainer.innerHTML = `
            <button onclick="window.location.href='register.html'" class="btn btn-primary" style="font-size: 1.1rem; padding: 16px 32px;">Hemen Başlayın <i class="fa-solid fa-arrow-right" style="margin-left:8px;"></i></button>
            <button onclick="window.location.href='login.html'" class="btn btn-outline" style="font-size: 1.1rem; padding: 16px 32px;">Giriş Yap</button>
        `;
    }
});
