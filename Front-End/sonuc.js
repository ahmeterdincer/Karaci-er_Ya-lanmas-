document.addEventListener('DOMContentLoaded', () => {
    requireAuth();

    const resultStr = localStorage.getItem('latestResult');
    if (!resultStr) {
        showToast("Görüntülenecek yeni bir analiz bulunamadı. Lütfen tahlil yükleyin.", "error");
        setTimeout(() => window.location.href = 'dashboard.html', 2000);
        return;
    }

    const data = JSON.parse(resultStr);

    const statusText = document.getElementById('status-text');
    const adviceText = document.getElementById('advice-text');
    const modelUsed = document.getElementById('model-used');
    const circularProgress = document.getElementById('circular-progress');
    const riskPercentageText = document.getElementById('risk-percentage');
    
    modelUsed.textContent = data.model_used || "Python Model";
    adviceText.textContent = data.advice;
    
    const riskScore = data.risk_score_percentage || 0;
    
    let startValue = 0;
    const endValue = Math.round(riskScore);
    const duration = 1500; 
    const stepTime = endValue > 0 ? Math.abs(Math.floor(duration / endValue)) : 0;
    
    let color = 'var(--success)';
    if (endValue >= 40 && endValue < 70) color = 'var(--warning)';
    if (endValue >= 70) color = 'var(--danger)';
    
    statusText.style.color = color;
    if (data.status === 1) {
         statusText.textContent = "Riskli (Hastalık Olasılığı Yüksek)";
    } else if (data.status === 0) {
         statusText.textContent = "Sağlıklı (Risk Düşük)";
    } else {
         statusText.textContent = "Analiz Tamamlandı";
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
});
