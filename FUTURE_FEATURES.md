# İleri Seviye (Gelecek) Özellikler - Roadmap

Bu belge, MVP (Minimum Viable Product) aşamasından sonra projeye eklenecek, performansı ve profesyonelliği artıracak olan "İleri Seviye" mimari güncellemelerin listesini içerir.

## 1. JWT (JSON Web Tokens) Tabanlı Kimlik Doğrulama
**Neden Gerekli?** 
Şu an Frontend sistemi kullanıcının (hastanın) kimliğini bir JavaScript değişkeninde (`currentTckn`) tutuyor ve her istekte TCKN'yi Form Data olarak gönderiyor. Sayfa yenilendiğinde kullanıcı çıkış yapmış oluyor.
**Nasıl Yapılacak?**
- `spring-boot-starter-security` ve `jjwt` kütüphaneleri eklenecek.
- Kullanıcı başarılı giriş yaptığında Backend şifreli bir JWT dönecek.
- Frontend bu JWT'yi `localStorage` veya `HttpOnly Cookie` olarak saklayıp, sonraki tüm tahlil yükleme isteklerinde Header (Authorization: Bearer <token>) olarak gönderecek.

## 2. Swagger / OpenAPI Dokümantasyonu
**Neden Gerekli?**
Şu an API uç noktalarımızı test etmek için Postman kullanıyoruz. Bir frontend geliştiricisi projeye dahil olduğunda API'lerin nasıl çalıştığını tek tek kod okuyarak anlamak zorunda.
**Nasıl Yapılacak?**
- `springdoc-openapi-starter-webmvc-ui` bağımlılığı eklenecek.
- Controller metodlarına `@Operation`, `@ApiResponse` gibi tagler eklenecek.
- Proje çalıştığında `http://localhost:8080/swagger-ui.html` adresinde otomatik test edilebilir, şık bir dokümantasyon sayfası çıkacak.

## 3. Global Exception Handler (Merkezi Hata Yönetimi)
**Neden Gerekli?**
Şu an hataları (yanlış şifre vb.) String olarak (örn: "Hatali sifre.") dönüyoruz. Profesyonel sistemlerde hatalar belirli bir standartta JSON formatında iletilir.
**Nasıl Yapılacak?**
- `@RestControllerAdvice` ve `@ExceptionHandler` anotasyonlarına sahip bir sınıf oluşturulacak.
- Özel bir `ErrorResponseDto` oluşturularak, tüm Backend hataları şu formata sokulacak:
```json
{
    "timestamp": "2026-05-08T22:00:00",
    "status": 401,
    "error": "Unauthorized",
    "message": "Hatali sifre."
}
```

## 4. Frontend - Backend CORS Optimizasyonu
**Neden Gerekli?**
Şu an Controller'ımızda `@CrossOrigin(origins = "*")` var. Bu durum geliştirme (dev) aşaması için iyidir ancak üretim (prod) aşamasında güvenlik zafiyeti yaratır.
**Nasıl Yapılacak?**
- `*` işareti kaldırılarak, sadece Frontend projemizin barındırıldığı (Deploy edildiği) domain adresleri (Örn: `https://nafld-ai.com`) beyaz listeye eklenecek.
