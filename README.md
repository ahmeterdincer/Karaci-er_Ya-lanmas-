<div align="center">
  <h1>🩺 NAFLD Yapay Zeka Teşhis Sistemi</h1>
  <p><strong>Karaciğer Yağlanması (NAFLD) Erken Teşhis ve Risk Analizi Web Platformu</strong></p>

  <!-- Badges -->
  <img src="https://img.shields.io/badge/Java-17+-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white" />
  <img src="https://img.shields.io/badge/Spring_Boot-3.x-6DB33F?style=for-the-badge&logo=spring-boot&logoColor=white" />
  <img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white" />
  <img src="https://img.shields.io/badge/Gemini_API-8E75B2?style=for-the-badge&logo=googlebard&logoColor=white" />
</div>

<br />

## 📖 Proje Hakkında
Bu proje, hastaların kan tahlil sonuçlarını yükleyerek **Non-Alkolik Yağlı Karaciğer Hastalığı (NAFLD)** risklerini yapay zeka yardımıyla analiz edebildikleri uçtan uca (End-to-End) bir SaaS uygulamasıdır. 

Sistem, yüklenen PDF formatındaki laboratuvar sonuçlarını **Google Gemini API** (LLM) ile okuyup anlamlı verilere dönüştürür. Ardından bu verileri arka planda çalışan **Python tabanlı Makine Öğrenmesi (Machine Learning)** modellerine ileterek saniyeler içinde hastaya yüzdelik bir risk skoru ve tıbbi tavsiyeler sunar.

---

## ✨ Temel Özellikler
*   **📄 PDF Veri Çıkarımı (OCR/NLP):** Tahlil PDF'leri içindeki karmaşık tıbbi değerler Google Gemini API ile otomatik olarak ayrıştırılır.
*   **🤖 Akıllı Risk Modeli:** Hastanın sisteme ilk kez mi girdiği yoksa geçmiş verilerinin (Longitudinal) olup olmadığı kontrol edilerek, en doğru makine öğrenmesi modeline (Model A veya B) yönlendirilir.
*   **🔒 İleri Seviye Güvenlik:** 
    *   Kullanıcı şifreleri **BCrypt** algoritması ile korunur.
    *   TCKN gibi hassas sağlık verileri veritabanına kaydedilirken **SHA-256 + Pepper** ile deterministik olarak şifrelenir (Geri döndürülemez ama aratılabilir).
*   **📱 Platform Bağımsız Arayüz:** Vanilla HTML5, CSS3 ve JS (Glassmorphism stili) kullanılarak geliştirilmiş, tüm mobil ve masaüstü tarayıcılarla %100 uyumlu "Multi-Page" arayüz.
*   **📊 Geçmiş Takibi:** Hastalar `Geçmiş Analizler` paneli üzerinden eski tahlillerindeki risk değişimlerini kronolojik olarak takip edebilir.

---

## 🛠 Teknoloji Yığını (Tech Stack)

| Kategori | Teknolojiler |
| :--- | :--- |
| **Back-End** | Java, Spring Boot, Spring Data JPA, Maven |
| **Veritabanı** | PostgreSQL |
| **Yapay Zeka (AI/ML)** | Python, Scikit-Learn, Pandas, Google Gemini API |
| **Güvenlik** | jBcrypt, SHA-256 |
| **Front-End** | HTML5, CSS3, Vanilla JavaScript (ES6+), LocalStorage API |

---

## 📂 Klasör Yapısı
Projeyi klonladığınızda karşılaşacağınız temel mimari aşağıdaki gibidir:
```text
Karaciger_Yaglanmasi/
├── Back-End/         # Java Spring Boot REST API kaynak kodları
├── Front-End/        # İstemci (UI) dosyaları (Giriş, Dashboard, Sonuç ekranları)
│   ├── css/          # Modern stil dosyaları
│   ├── js/           # API isteklerini ve animasyonları yöneten scriptler
│   ├── pages/        # HTML sayfaları
│   └── templates/    # API gerektirmeyen (Mock) sunum şablonları
└── Makine_Ogrenmesi/ # Model eğitim scriptleri ve veri ön işleme (Python) dosyaları
```

---

## 🚀 Kurulum ve Çalıştırma

### Gereksinimler
*   Java 17+
*   PostgreSQL (Port 5432)
*   Python 3.9+

### Adımlar
1. **Veritabanı:** PostgreSQL'de `nafld_db` adında boş bir veritabanı oluşturun (Tablolar Spring Boot tarafından otomatik oluşturulacaktır).
2. **Çevresel Değişkenler:** `Back-End/nafld-backend/` klasörüne gidip `.env` dosyasını oluşturun ve kendi anahtarlarınızı girin:
   ```env
   GEMINI_API_KEY=sizin_gemini_api_anahtariniz
   TCKN_PEPPER=sizin_rastgele_guvenlik_tuzunuz
   ```
3. **Backend'i Başlatma:** Spring Boot projesini Maven (`mvn spring-boot:run`) veya IDE üzerinden çalıştırın (Port: 8080).
4. **Makine Öğrenmesi Servisi:** `Makine_Ogrenmesi` klasörüne gidip gerekli kütüphaneleri yükleyin (`pip install pandas scikit-learn`) ve `Main.py` dosyasını çalıştırın.
5. **Frontend:** `Front-End/index.html` dosyasına çift tıklayarak tarayıcınızda açın ve sistemi kullanmaya başlayın!

---

## 🛣 Gelecek Özellikler (Roadmap)
*   [ ] **JWT Kimlik Doğrulama:** LocalStorage yerine süreli ve daha güvenli Bearer Token altyapısına geçiş.
*   [ ] **Swagger API Dokümantasyonu:** Springdoc kullanılarak tüm uç noktaların interaktif bir panelde toplanması.
*   [ ] **Global Exception Handler:** Tüm Backend hatalarının kurumsal bir JSON standartına oturtulması.
*   [ ] **CORS Optimizasyonu:** Uygulama Prod ortamına (Sunucuya) alınırken sıkılaştırılmış güvenlik politikalarının eklenmesi.

---

> **⚠️ Yasal Uyarı (Disclaimer):** Bu proje akademik araştırma ve konsept kanıtlama (Proof of Concept) amacıyla geliştirilmiştir. Sistem tarafından üretilen sonuçlar kesin tıbbi teşhis niteliği taşımaz. Şüpheli bir durum halinde daima uzman bir hekime başvurulmalıdır.

---

**Projenin Geliştiricileri:**
*   [ ] **keremify:** Back-End ve Front-End Geliştirici (/Back-End & /Front-End)
*   [ ] **ahmeterdincer:** Makine Öğrenmesi ve Yapay Zeka Modeli Geliştirici (/Karaciger_Yaglanmasi)
