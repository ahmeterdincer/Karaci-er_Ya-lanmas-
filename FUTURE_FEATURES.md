# Proje Özellikleri ve Geliştirme Yol Haritası (Roadmap)

Bu belge, NAFLD (Karaciğer Yağlanması) projesinin geliştirme sürecinde başarıyla tamamlanan kritik mimari güncellemeleri ve gelecekte projeyi daha da profesyonelleştirecek olan "İleri Seviye" planları listelemektedir.

---

## ✅ Tamamlanan Kritik Özellikler (Yapılanlar)

Geliştirme sürecimizde MVP (Minimum Viable Product) hedefini aşarak sisteme kattığımız profesyonel detaylar:

1.  **Gelişmiş Kriptografi ve Güvenlik:** 
    *   TCKN'ler için `SHA-256 + Pepper` kullanılarak veritabanında aratılabilir ama kırılamaz deterministik şifreleme sağlandı.
    *   Kullanıcı şifreleri için `BCrypt` algoritması entegre edildi.
2.  **Çoklu Sayfa (Multi-Page) Mimarisi:**
    *   Frontend tarafı tek bir sayfadan (SPA) çıkarılıp; `login`, `register`, `dashboard`, `sonuc` ve `history` olmak üzere yönetilebilir modüler sayfalara ayrıldı.
3.  **Tarayıcı Hafızası (Local Storage) Yönetimi:**
    *   Sayfalar arası geçişlerde kullanıcı oturumunu kaybetmemek için TCKN bazlı güvenli veri taşıma altyapısı kuruldu.
4.  **Geçmiş Takibi (History Endpoint):**
    *   Backend tarafında `GET /api/history` uç noktası yazılarak hastanın tüm eski tahlillerini kronolojik bir tabloda görmesi sağlandı.
5.  **Sunum (Demo) Şablonları:**
    *   Yatırımcı/Jüri sunumları için, Backend'i çalıştırmaya gerek kalmadan sistemi simüle eden sahte (Mock) şablonlar (`templates/`) üretildi.

---

## 🚀 İleri Seviye Gelecek Özellikler (Yapılacaklar)

Projeyi kurumsal (Enterprise) bir SaaS veya hastane otomasyon ürününe dönüştürmek için ileride entegre edilmesi planlanan özellikler:

### 1. JWT (JSON Web Tokens) Tabanlı Kimlik Doğrulama
**Durum:** Şu an oturum yönetimi Frontend'de `localStorage` üzerinde basit TCKN tutularak yapılıyor. 
**Nasıl Yapılacak?**
- `spring-boot-starter-security` ve `jjwt` kütüphaneleri eklenecek.
- Kullanıcı giriş yaptığında Backend şifreli, süreli (expire) bir JWT dönecek ve sonraki API istekleri `Authorization: Bearer <token>` başlığıyla doğrulanacak.

### 2. Swagger / OpenAPI Dokümantasyonu
**Durum:** Şu an API'ler manuel olarak test ediliyor, otomatik bir dökümantasyon paneli yok.
**Nasıl Yapılacak?**
- `springdoc-openapi-starter-webmvc-ui` bağımlılığı projeye eklenecek.
- `http://localhost:8080/swagger-ui.html` adresinde, tüm Backend metodlarının test edilebileceği şık bir arayüz otomatik üretilecek.

### 3. Global Exception Handler (Merkezi Hata Yönetimi)
**Durum:** Hatalar basit metin (String) olarak döndürülüyor.
**Nasıl Yapılacak?**
- `@RestControllerAdvice` ve `@ExceptionHandler` kullanılarak, sistemdeki tüm hatalar kurumsal bir JSON formatına (timestamp, status, error, message) standardize edilecek.

### 4. Frontend - Backend CORS Optimizasyonu
**Durum:** Geliştirme (Dev) aşaması için `@CrossOrigin(origins = "*")` kullanılarak herkese açık bırakıldı.
**Nasıl Yapılacak?**
- Uygulama yayına alındığında (Prod), güvenlik için bu ayar sadece Frontend'in barındırıldığı sunucunun IP adresi/Domain'i ile sınırlandırılacak.
