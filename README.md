# BPR281 - Kitap Yönetim API

Kitap Yönetim API, kitap kayıtlarını SQLite veritabanında saklayan ve JSON
üzerinden CRUD (oluşturma, listeleme, güncelleme ve silme) işlemleri sunan bir
Flask REST API uygulamasıdır.

## Projenin Amacı ve Hedef Kullanıcılar

Bu proje, BPR281 dersi kapsamında temel bir REST API'nin nasıl geliştirildiğini,
HTTP isteklerinin nasıl işlendiğini ve verilerin SQLite ile nasıl kalıcı olarak
saklandığını göstermek amacıyla hazırlanmıştır. Flask, HTTP ve veritabanı
temellerini uygulamalı olarak öğrenmek isteyen öğrenciler ve başlangıç
seviyesindeki geliştiriciler için uygundur.

## Kullanılan Teknolojiler

| Teknoloji | Kullanım amacı |
| --- | --- |
| Python | Uygulama ve API mantığı |
| Flask | HTTP rotaları, istek/yanıt işleme ve JSON yanıtları |
| SQLite | Kitap verilerinin dosya tabanlı kalıcı saklanması |
| pytest | API ve veritabanı davranışlarının otomatik testleri |

### Flask ve SQLite neden seçildi?

- **Flask**, küçük bir API için sade bir yapı sunar. Rotaları, HTTP metotlarını
  ve JSON yanıtlarını az miktarda kodla tanımlamayı kolaylaştırır.
- **SQLite**, ayrıca bir veritabanı sunucusu kurmayı gerektirmez. Python ile
  birlikte kullanılabilir ve bu projenin öğrenci çalışması ölçeğindeki veri
  saklama ihtiyacını karşılar.

## Proje Dizini

```text
BPR281-Kitap-Yonetim-API/
├── app.py              # Flask uygulaması, rotalar ve doğrulama
├── db.py               # SQLite bağlantısı ve veritabanı başlatma yardımcıları
├── schema.sql          # kitap tablosunun SQL şeması
├── requirements.txt    # Flask ve pytest bağımlılıkları
├── .gitignore          # Sanal ortamı, SQLite dosyasını ve Python önbelleğini dışlar
├── README.md           # Proje ve kullanım dokümantasyonu
├── AI_NOTLARI.md       # Proje notları
├── TEST_NOTLARI.md     # Test notları
├── tests/
│   └── test_api.py     # pytest API testleri
├── screenshots/        # Ekran görüntüleri için klasör
├── kitaplar.db         # Uygulama tarafından oluşturulan SQLite veritabanı
└── venv/               # Yerel Python sanal ortamı (kurulum sırasında oluşturulur)
```

`kitaplar.db`, `venv/`, `__pycache__/` ve `.pyc` dosyaları `.gitignore`
kuralları nedeniyle Git'e eklenmez. `screenshots/` klasörü şu anda boş olabilir.

## Kurulum

Aşağıdaki komutları proje kök dizininde Windows PowerShell ile çalıştırın.

### 1. Sanal ortam oluşturma ve etkinleştirme

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

PowerShell betik çalıştırma ilkesi etkinleştirmeyi engellerse, yalnızca açık olan
PowerShell oturumu için aşağıdaki komutu çalıştırıp etkinleştirme komutunu
tekrar deneyin:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

Sanal ortam etkin olduğunda terminal satırının başında genellikle `(venv)`
görünür.

### 2. Bağımlılıkları yükleme

```powershell
pip install -r requirements.txt
```

Bu dosya Flask uygulaması ve pytest testleri için gereken paketleri listeler.

## Veritabanı

Veritabanı dosyasının varsayılan konumu proje kökündeki `kitaplar.db` dosyasıdır.
`db.py` içindeki `init_db()` fonksiyonu `schema.sql` dosyasını çalıştırarak
`kitap` tablosunu oluşturur. Uygulama başlatılırken `create_app()` bu
başlatmayı otomatik olarak yaptığı için normal kullanımda ayrıca bir veritabanı
kurulum adımı gerekmez.

İsterseniz veritabanını uygulamayı başlatmadan önce elle de
başlatabilirsiniz:

```powershell
python -c "from db import init_db; init_db()"
```

Bu komut varsayılan `kitaplar.db` dosyasını oluşturur veya mevcut dosyada
eksik tabloyu oluşturur; mevcut kitap kayıtlarını silmez.

## Uygulamayı Başlatma

Sanal ortam etkin ve bağımlılıklar yüklenmiş durumdayken:

```powershell
python app.py
```

Flask geliştirme sunucusu varsayılan olarak `http://127.0.0.1:5000` adresinde
çalışır. Ana sayfayı tarayıcıda açabilir veya API rotalarına HTTP istemcisiyle
istek gönderebilirsiniz. Flask'ın yerleşik sunucusu geliştirme ve ders
çalışmaları içindir; üretim sunucusu olarak tasarlanmamıştır.

## Testleri Çalıştırma

Proje kök dizininde:

```powershell
python -m pytest -q
```

Testler `pytest` ve Flask `test_client` kullanır. Her test, `tmp_path`
aracılığıyla kendine ait geçici SQLite veritabanı kullanır; böylece testler
projedeki `kitaplar.db` dosyasını kullanmaz veya değiştirmez.

## API Uç Noktaları

Tüm rotalar yerel sunucu adresine göre verilmiştir
(`http://127.0.0.1:5000`).

| HTTP metodu | Uç nokta | Açıklama | Başarılı durum kodu | Hata durum kodları |
| --- | --- | --- | --- | --- |
| `GET` | `/` | API adını ve uç nokta listesini döndürür. | `200 OK` | — |
| `GET` | `/api/kitaplar` | Tüm kitapları listeler. | `200 OK` | — |
| `GET` | `/api/kitaplar?q=<arama>` | Başlık veya yazar alanında arama yapar. | `200 OK` | — |
| `GET` | `/api/kitaplar/<id>` | Belirtilen ID'ye sahip kitabı döndürür. | `200 OK` | `404 Not Found` |
| `POST` | `/api/kitaplar` | Yeni kitap oluşturur. | `201 Created` | `400 Bad Request` |
| `PUT` | `/api/kitaplar/<id>` | Gönderilen kitap alanlarını günceller. | `200 OK` | `400 Bad Request`, `404 Not Found` |
| `DELETE` | `/api/kitaplar/<id>` | Belirtilen kitabı siler. | `204 No Content` | `404 Not Found` |

Arama için `q` parametresi isteğe bağlıdır. Arama terimi başlık ve yazar içinde
büyük/küçük harf duyarsız aranır. `q` verilmezse veya boşsa tüm kitaplar
döndürülür.

### HTTP durum kodları

| Kod | Anlamı |
| --- | --- |
| `200` | İstek başarılı; yanıt gövdesinde istenen veya güncellenen veri bulunur. |
| `201` | Kitap başarıyla oluşturuldu. |
| `204` | Kitap başarıyla silindi; yanıt gövdesi boştur. |
| `400` | İstek JSON'u bozuk veya alanlar geçersiz/eksiktir. |
| `404` | Kitap ID'si veya istenen adres bulunamadı. |
| `405` | İstenen HTTP metodu bu adres için desteklenmiyor. |
| `500` | Beklenmeyen sunucu hatası. Teknik ayrıntılar istemciye gönderilmez. |

Hata yanıtları JSON biçimindedir:

```json
{
  "hata": "Açıklayıcı hata mesajı"
}
```

## İstek ve Yanıt Örnekleri

### Kitap oluşturma

`POST /api/kitaplar`

İstek:

```json
{
  "baslik": "Kürk Mantolu Madonna",
  "yazar": "Sabahattin Ali",
  "yayin_yili": 1943
}
```

Başarılı yanıt (`201 Created`):

```json
{
  "id": 1,
  "baslik": "Kürk Mantolu Madonna",
  "yazar": "Sabahattin Ali",
  "yayin_yili": 1943,
  "olusturma": "2026-12-13 12:00:00"
}
```

`id` ve `olusturma` veritabanı tarafından oluşturulur; örnekteki değerler
temsili niteliktedir.

### Kitapları listeleme

`GET /api/kitaplar`

Yanıt (`200 OK`):

```json
[
  {
    "id": 1,
    "baslik": "Kürk Mantolu Madonna",
    "yazar": "Sabahattin Ali",
    "yayin_yili": 1943,
    "olusturma": "2026-12-13 12:00:00"
  }
]
```

Başlığa veya yazara göre arama:

```text
GET /api/kitaplar?q=madonna
```

### Kitap bilgisi güncelleme

`PUT /api/kitaplar/1`

PUT isteği yalnızca değiştirilecek alanları içerebilir:

```json
{
  "yazar": "Sabahattin Ali (güncel)"
}
```

Başarılı yanıt (`200 OK`), güncellenmiş kitabın tüm alanlarını içerir.

### Kitap silme

`DELETE /api/kitaplar/1`

Başarılı yanıt `204 No Content` durum kodudur ve yanıt gövdesi boştur.

### Hatalı istek

`POST /api/kitaplar` isteğinde `baslik` alanı gönderilmezse:

```json
{
  "hata": "Gerekli alanlar eksik: baslik."
}
```

Yanıt durumu `400 Bad Request` olur.

## Girdi Doğrulama Kuralları

`POST` ve `PUT` isteklerinin gövdesi JSON biçiminde bir nesne olmalıdır.
Desteklenmeyen alanlar reddedilir. Doğrulama kuralları:

| Alan | Kural |
| --- | --- |
| `baslik` | Kitap oluştururken zorunludur. Metin olmalı, boş veya yalnızca boşluklardan oluşmamalı ve baştaki/sondaki boşluklar temizlendikten sonra en fazla 200 karakter olmalıdır. |
| `yazar` | Kitap oluştururken zorunludur. Metin olmalı ve boş veya yalnızca boşluklardan oluşmamalıdır. |
| `yayin_yili` | İsteğe bağlıdır. Gönderilirse `null` olmayan bir tam sayı olmalı ve 1450 ile sistemin geçerli yılı arasında bulunmalıdır. |

`PUT` kısmi güncellemeyi destekler; yalnızca güncellenecek alanlar gönderilebilir.
Ancak en az bir desteklenen alan gönderilmelidir. Eksik/bozuk JSON veya geçersiz
alan değerleri `400` döndürür.

## GitHub Deposu

Projenin GitHub adresi:

```text
https://github.com/<KULLANICI_ADI>/<DEPO_ADI>
```

`<KULLANICI_ADI>` ve `<DEPO_ADI>` bölümlerini kendi GitHub kullanıcı adınız ve
depo adınızla değiştirin.
