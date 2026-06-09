document.addEventListener('DOMContentLoaded', () => {
    // If user is already logged in, redirect to dashboard
    if (getAuthTckn()) {
        window.location.href = 'dashboard.html';
        return;
    }

    const loginForm = document.getElementById('login-form');
    const registerForm = document.getElementById('register-form');
    const submitBtn = document.getElementById('auth-submit-btn');
    const tcknInput = document.getElementById('tckn');
    const passwordInput = document.getElementById('password');

    if (loginForm) {
        loginForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            await handleAuth('/auth/login', true);
        });
    }

    if (registerForm) {
        registerForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            await handleAuth('/auth/register', false);
        });
    }

    async function handleAuth(endpoint, isLogin) {
        const tckn = tcknInput.value.trim();
        const password = passwordInput.value.trim();
        
        if (tckn.length !== 11) {
            showToast("TCKN 11 haneli olmalıdır.", "error");
            return;
        }

        try {
            submitBtn.disabled = true;
            submitBtn.textContent = "Bekleyiniz...";

            const response = await fetch(`${API_BASE_URL}${endpoint}`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ tckn, password })
            });

            const dataText = await response.text();

            if (response.ok) {
                showToast(dataText, "success");
                
                if (isLogin) {
                    // Login basarili, token/tckn kaydet ve dashboard'a git
                    setAuthTckn(tckn);
                    setTimeout(() => window.location.href = 'dashboard.html', 1000);
                } else {
                    // Kayit basarili, login sayfasina at
                    setTimeout(() => window.location.href = 'login.html', 1000);
                }
            } else {
                showToast(dataText, "error");
            }
        } catch (error) {
            showToast("Sunucuya bağlanılamadı.", "error");
        } finally {
            submitBtn.disabled = false;
            submitBtn.textContent = isLogin ? "Giriş Yap" : "Kayıt Ol";
        }
    }
});
