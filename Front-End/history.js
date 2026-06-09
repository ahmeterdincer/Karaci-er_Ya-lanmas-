document.addEventListener('DOMContentLoaded', async () => {
    requireAuth();
    
    const tckn = getAuthTckn();
    const loadingState = document.getElementById('loading-history');
    const contentState = document.getElementById('history-content');
    const noHistoryState = document.getElementById('no-history-msg');
    const tbody = document.getElementById('history-tbody');

    try {
        const response = await fetch(`${API_BASE_URL}/history?tckn=${tckn}`);
        
        if (response.ok) {
            const records = await response.json();
            
            if (records.length === 0) {
                loadingState.classList.add('hidden');
                noHistoryState.classList.remove('hidden');
                return;
            }

            records.forEach(record => {
                const dateObj = new Date(record.recordDate);
                const dateStr = dateObj.toLocaleDateString('tr-TR') + ' ' + dateObj.toLocaleTimeString('tr-TR', {hour: '2-digit', minute:'2-digit'});
                
                const riskScore = record.riskScorePercentage !== null ? Math.round(record.riskScorePercentage) + '%' : 'N/A';
                
                let statusHtml = '<span class="status-badge">Bilinmiyor</span>';
                if (record.status === 1) {
                    statusHtml = '<span class="status-badge status-risk">Riskli</span>';
                } else if (record.status === 0) {
                    statusHtml = '<span class="status-badge status-safe">Sağlıklı</span>';
                }

                const tr = document.createElement('tr');
                tr.innerHTML = `
                    <td>${dateStr}</td>
                    <td style="font-weight: 600;">${riskScore}</td>
                    <td>${statusHtml}</td>
                    <td><span class="badge badge-info">${record.modelUsed || 'N/A'}</span></td>
                `;
                tbody.appendChild(tr);
            });

            loadingState.classList.add('hidden');
            contentState.classList.remove('hidden');

        } else {
            showToast("Geçmiş kayıtlar alınamadı.", "error");
            loadingState.innerHTML = "<p>Veriler yüklenirken hata oluştu.</p>";
        }
    } catch (error) {
        showToast("Sunucuyla bağlantı kurulamadı.", "error");
        loadingState.innerHTML = "<p>Sunucuya ulaşılamadı.</p>";
    }
});
