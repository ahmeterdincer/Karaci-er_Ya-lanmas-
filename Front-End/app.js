const API_BASE_URL = 'http://localhost:8080/api';

// --- STATE ---
let isLoginMode = true;
let currentTckn = null; // Aktif giren hastanin tcknsi

// --- DOM ELEMENTS ---
const authView = document.getElementById('auth-view');
const dashboardView = document.getElementById('dashboard-view');
const toastContainer = document.getElementById('toast-container');

// Auth Form
const authTitle = document.getElementById('auth-title');
const authSubtitle = document.getElementById('auth-subtitle');
const authSubmitBtn = document.getElementById('auth-submit-btn');
const switchText = document.getElementById('switch-text');
const switchLink = document.getElementById('switch-link');
const authForm = document.getElementById('auth-form');
const tcknInput = document.getElementById('tckn');
const passwordInput = document.getElementById('password');

// Dashboard Elements
const userTcknDisplay = document.getElementById('user-tckn-display');
const logoutBtn = document.getElementById('logout-btn');
const dropArea = document.getElementById('drop-area');
const fileInput = document.getElementById('pdf-file');
const selectedFileName = document.getElementById('selected-file-name');
const uploadBtn = document.getElementById('upload-btn');
const uploadForm = document.getElementById('upload-form');
const loadingIndicator = document.getElementById('loading-indicator');
const resultsSection = document.getElementById('results-section');

// --- TOAST NOTIFICATIONS ---
function showToast(message, type = 'success') {
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    
    const icon = type === 'success' ? '<i class="fa-solid fa-circle-check"></i>' : '<i class="fa-solid fa-circle-exclamation"></i>';
    toast.innerHTML = `${icon} <span>${message}</span>`;
    
    toastContainer.appendChild(toast);
    
    // Animate in
    setTimeout(() => toast.classList.add('show'), 100);
    
    // Remove after 3 seconds
    setTimeout(() => {
        toast.classList.remove('show');
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

// --- AUTH LOGIC ---
switchLink.addEventListener('click', (e) => {
    e.preventDefault();
    isLoginMode = !isLoginMode;
    
    if (isLoginMode) {
        authTitle.textContent = "Giriş Yap";
        authSubtitle.textContent = "Devam etmek için bilgilerinizi giriniz.";
        authSubmitBtn.textContent = "Giriş Yap";
        switchText.innerHTML = 'Hesabınız yok mu? <a href="#" id="switch-link">Kayıt Ol</a>';
    } else {
        authTitle.textContent = "Kayıt Ol";
        authSubtitle.textContent = "Sisteme dahil olmak için şifre belirleyin.";
        authSubmitBtn.textContent = "Kayıt Ol";
        switchText.innerHTML = 'Zaten hesabınız var mı? <a href="#" id="switch-link">Giriş Yap</a>';
    }
    
    // Re-attach event listener since we overwrote innerHTML
    document.getElementById('switch-link').addEventListener('click', arguments.callee);
});

authForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const tckn = tcknInput.value.trim();
    const password = passwordInput.value.trim();
    
    if (tckn.length !== 11) {
        showToast("TCKN 11 haneli olmalıdır.", "error");
        return;
    }

    const endpoint = isLoginMode ? '/auth/login' : '/auth/register';
    
    try {
        authSubmitBtn.disabled = true;
        authSubmitBtn.textContent = "Bekleyiniz...";

        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ tckn, password })
        });

        const dataText = await response.text();

        if (response.ok) {
            showToast(dataText, "success");
            
            if (isLoginMode) {
                // Basarili giris
                currentTckn = tckn;
                userTcknDisplay.textContent = tckn;
                authView.classList.add('hidden');
                dashboardView.classList.remove('hidden');
                authForm.reset();
            } else {
                // Basarili kayit, login moduna gecir
                document.getElementById('switch-link').click();
            }
        } else {
            // Sifre yanlis, tckn kayitli vs hatalari
            showToast(dataText, "error");
        }
    } catch (error) {
        showToast("Sunucuya bağlanılamadı.", "error");
    } finally {
        authSubmitBtn.disabled = false;
        authSubmitBtn.textContent = isLoginMode ? "Giriş Yap" : "Kayıt Ol";
    }
});

logoutBtn.addEventListener('click', () => {
    currentTckn = null;
    dashboardView.classList.add('hidden');
    authView.classList.remove('hidden');
    resultsSection.classList.add('hidden');
    selectedFileName.classList.add('hidden');
    uploadBtn.disabled = true;
    showToast("Başarıyla çıkış yapıldı.", "success");
});

// --- DRAG & DROP LOGIC ---
['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
    dropArea.addEventListener(eventName, preventDefaults, false);
});

function preventDefaults(e) {
    e.preventDefault();
    e.stopPropagation();
}

['dragenter', 'dragover'].forEach(eventName => {
    dropArea.addEventListener(eventName, () => dropArea.classList.add('dragover'), false);
});

['dragleave', 'drop'].forEach(eventName => {
    dropArea.addEventListener(eventName, () => dropArea.classList.remove('dragover'), false);
});

dropArea.addEventListener('drop', handleDrop, false);
fileInput.addEventListener('change', function() {
    handleFiles(this.files);
});

function handleDrop(e) {
    let dt = e.dataTransfer;
    let files = dt.files;
    handleFiles(files);
}

let currentFile = null;

function handleFiles(files) {
    if (files.length > 0) {
        const file = files[0];
        if (file.type === "application/pdf") {
            currentFile = file;
            selectedFileName.querySelector('span').textContent = file.name;
            selectedFileName.classList.remove('hidden');
            uploadBtn.disabled = false;
        } else {
            showToast("Sadece PDF dosyası yükleyebilirsiniz.", "error");
        }
    }
}

// --- FILE UPLOAD & PREDICTION ---
uploadForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    if (!currentFile || !currentTckn) return;

    const formData = new FormData();
    formData.append('tckn', currentTckn);
    formData.append('file', currentFile);

    try {
        uploadBtn.classList.add('hidden');
        loadingIndicator.classList.remove('hidden');
        resultsSection.classList.add('hidden');

        const response = await fetch(`${API_BASE_URL}/predict`, {
            method: 'POST',
            body: formData
        });

        if (response.ok) {
            const resultData = await response.json();
            renderResults(resultData);
            showToast("Analiz başarıyla tamamlandı!", "success");
        } else {
            const errorText = await response.text();
            showToast(errorText, "error");
        }
    } catch (error) {
        showToast("Sunucuyla iletişim kurulurken bir hata oluştu.", "error");
    } finally {
        loadingIndicator.classList.add('hidden');
        uploadBtn.classList.remove('hidden');
    }
});

// --- RENDER RESULTS ---
function renderResults(data) {
    // Note: The response currently contains model_used, risk_score_percentage, status, advice
    // To show extracted data values, the backend needs to return them or we just show the score.
    // For now we will mock the badges or wait for backend update if it sends full data.
    // Let's assume we display what we have.
    
    const riskScore = data.risk_score_percentage;
    const statusText = document.getElementById('status-text');
    const adviceText = document.getElementById('advice-text');
    const modelUsed = document.getElementById('model-used');
    const circularProgress = document.getElementById('circular-progress');
    const riskPercentageText = document.getElementById('risk-percentage');
    
    modelUsed.textContent = data.model_used || "Python Model";
    adviceText.textContent = data.advice;
    
    // Animate circular progress
    let startValue = 0;
    const endValue = Math.round(riskScore);
    const duration = 1500; 
    const stepTime = Math.abs(Math.floor(duration / endValue));
    
    let color = 'var(--success)';
    if (endValue >= 40 && endValue < 70) color = 'var(--warning)';
    if (endValue >= 70) color = 'var(--danger)';
    
    // Update texts and colors
    statusText.style.color = color;
    if (data.status === 1) {
         statusText.textContent = "Riskli";
    } else if (data.status === 0) {
         statusText.textContent = "Sağlıklı";
    } else {
         statusText.textContent = "Analiz Edildi";
    }

    if(endValue > 0) {
        let counter = setInterval(() => {
            startValue += 1;
            riskPercentageText.textContent = `${startValue}%`;
            circularProgress.style.background = `conic-gradient(${color} ${startValue * 3.6}deg, var(--border) 0deg)`;
            
            if (startValue === endValue) clearInterval(counter);
        }, stepTime);
    } else {
        riskPercentageText.textContent = `0%`;
        circularProgress.style.background = `conic-gradient(${color} 0deg, var(--border) 0deg)`;
    }

    // Populate Mock/Empty Badges since backend only returns predictions
    const badgesContainer = document.getElementById('data-badges-container');
    badgesContainer.innerHTML = `
        <div class="badge-item"><span class="badge-label">Model Durumu</span><span class="badge-value">Başarılı</span></div>
        <div class="badge-item"><span class="badge-label">Zaman Damgası</span><span class="badge-value">${new Date().toLocaleTimeString()}</span></div>
    `;

    resultsSection.classList.remove('hidden');
}
