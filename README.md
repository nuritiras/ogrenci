# Öğrenci Yönetim Sistemi - Django API

Bu proje, bir Öğrenci Yönetim Sistemi için geliştirilmiş basit ve hafif bir Django tabanlı RESTful API projesidir. Frontend uygulamalarının (Örn: Flutter) öğrenci verilerini okumasına, eklemesine, düzenlemesine ve silmesine (CRUD) olanak tanır.

## 🚀 Özellikler

- **Django Models:** Öğrenci bilgilerini (Ad, Soyad, Yaş) veritabanında saklama.
- **JSON API:** Tüm veri alışverişleri JSON formatında yapılır.
- **CSRF Exempt:** Harici mobil uygulamalardan (Flutter) gelen POST, PUT ve DELETE isteklerini kabul etmek için özel olarak yapılandırılmıştır.
- Herhangi bir ekstra kütüphane (Django REST Framework vb.) kullanılmadan, saf Django ile geliştirilmiştir.

## 📡 API Uç Noktaları (Endpoints)

| HTTP Metodu | Uç Nokta (Endpoint) | Açıklama |
| :--- | :--- | :--- |
| `GET` | `/api/ogrenciler/` | Kayıtlı tüm öğrencileri listeler. |
| `POST` | `/api/ogrenci-ekle/` | Yeni bir öğrenci ekler. (Body: `ad`, `soyad`, `yas`) |
| `PUT` | `/api/ogrenci-guncelle/<id>/` | Belirtilen ID'ye sahip öğrenciyi günceller. |
| `DELETE`| `/api/ogrenci-sil/<id>/` | Belirtilen ID'ye sahip öğrenciyi siler. |

## 🛠️ Kurulum ve Çalıştırma

Projeyi yerel bilgisayarında çalıştırmak için aşağıdaki adımları izleyebilirsin:

1. **Projeyi Klonlayın veya İndirin:**
   ```bash
   git clone <repo-url>
   cd proje_klasoru