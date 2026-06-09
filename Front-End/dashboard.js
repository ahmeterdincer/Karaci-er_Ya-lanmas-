document.addEventListener('DOMContentLoaded', () => {
    requireAuth();

    const tckn = getAuthTckn();
    document.getElementById('user-tckn-display').textContent = tckn;

    const dropArea = document.getElementById('drop-area');
    const fileInput = document.getElementById('pdf-file');
    const selectedFileName = document.getElementById('selected-file-name');
    const uploadBtn = document.getElementById('upload-btn');
    const uploadForm = document.getElementById('upload-form');
    const loadingIndicator = document.getElementById('loading-indicator');

    // Drag & Drop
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

    // Upload
    uploadForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        if (!currentFile || !tckn) return;

        const formData = new FormData();
        formData.append('tckn', tckn);
        formData.append('file', currentFile);

        try {
            uploadBtn.classList.add('hidden');
            loadingIndicator.classList.remove('hidden');

            const response = await fetch(`${API_BASE_URL}/predict`, {
                method: 'POST',
                body: formData
            });

            if (response.ok) {
                const resultData = await response.json();
                
                // Store result in localStorage to show on sonuc.html
                localStorage.setItem('latestResult', JSON.stringify(resultData));
                
                showToast("Analiz tamamlandı. Yönlendiriliyorsunuz...", "success");
                setTimeout(() => window.location.href = 'sonuc.html', 1500);

            } else {
                const errorText = await response.text();
                showToast(errorText, "error");
                uploadBtn.classList.remove('hidden');
            }
        } catch (error) {
            showToast("Sunucuyla iletişim kurulurken bir hata oluştu.", "error");
            uploadBtn.classList.remove('hidden');
        } finally {
            loadingIndicator.classList.add('hidden');
        }
    });
});
