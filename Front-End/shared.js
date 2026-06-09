const API_BASE_URL = 'http://localhost:8080/api';

function showToast(message, type = 'success') {
    let container = document.getElementById('toast-container');
    if (!container) {
        container = document.createElement('div');
        container.id = 'toast-container';
        container.className = 'toast-container';
        document.body.appendChild(container);
    }

    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    
    const icon = type === 'success' ? '<i class="fa-solid fa-circle-check"></i>' : '<i class="fa-solid fa-circle-exclamation"></i>';
    toast.innerHTML = `${icon} <span>${message}</span>`;
    
    container.appendChild(toast);
    
    setTimeout(() => toast.classList.add('show'), 100);
    
    setTimeout(() => {
        toast.classList.remove('show');
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

function getAuthTckn() {
    return localStorage.getItem('tckn');
}

function setAuthTckn(tckn) {
    localStorage.setItem('tckn', tckn);
}

function logout() {
    localStorage.removeItem('tckn');
    window.location.href = 'login.html';
}

function requireAuth() {
    if (!getAuthTckn()) {
        window.location.href = 'login.html';
    }
}
