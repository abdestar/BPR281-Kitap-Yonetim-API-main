# Yapay Zekâ Kullanım Notları

## Kayıtların doğruluk notu

Bu belgede, proje geliştirme geçmişinde doğrulanan beş farklı istemin tam
metni, aracı, amacı, yanıt özeti ve kararı yer almaktadır. README istemi
yalnızca bir kez kaydedilmiştir; yinelenen ikinci kayıt kaldırılmıştır.

## İstem kayıtları

### 1. SQLite veritabanı tasarımı ve bağlantısı

- **Tarih:** 2026-12-13
- **Kullanılan AI aracı:** Copilot SDK in VS Code
- **İstemin amacı:** `kitap` tablosunun şemasını ve SQLite bağlantı/başlatma
  yardımcılarını oluşturmak; testler için ayrı veritabanı yolunu desteklemek.
- **Özgün istem metni (tam):**

```text
Act as an experienced Python and SQLite Backend Developer.

Implement the database layer for my BPR281 project: Kitap Yönetim API.

Create the following files:

1. schema.sql
2. db.py
DATABASE TABLE: kitap

Fields:

- id: INTEGER PRIMARY KEY AUTOINCREMENT
- baslik: TEXT NOT NULL
- yazar: TEXT NOT NULL
- yayin_yili: INTEGER (optional)
- olusturma: TEXT DEFAULT CURRENT_TIMESTAMP
Requirements:

1. Use Python sqlite3.
2. Create a database connection function.
3. Create an initialization function that executes schema.sql.
4. Use parameterized SQL queries to prevent SQL injection.
5. Handle database connections safely.
6. Make the database persistent between application restarts.
7. Allow a separate database path for pytest.
8. Explain the SQL schema and Python functions in Turkish.
9. Include clear comments in the code.
Do not implement Flask routes yet.

At the end, show how to initialize and verify the database.
```

- **AI yanıtının özeti:** `schema.sql` ile istenen alanlara sahip `kitap`
  tablosu tanımlandı. `db.py` içinde SQLite bağlantısı, bağlantıyı güvenli
  kapatan bağlam yöneticisi ve şemayı çalıştıran `init_db()` hazırlandı;
  varsayılan ve özel veritabanı yolu desteklendi. Doğrulamada bir test
  geçtiği ve Pylance tanılamalarının temiz olduğu bildirildi.
- **Karar:** Kabul edildi.
- **Kararın gerekçesi:** Mevcut `db.py` ve `schema.sql`, istenen tablo
  alanlarını, kalıcı varsayılan veritabanı yolunu, güvenli bağlantı yaşam
  döngüsünü ve testler için değiştirilebilir veritabanı yolunu sağlıyor;
  sonraki Flask uygulaması bu katmanı kullanıyor.

### 2. Flask REST API ve CRUD

- **Tarih:** 2026-12-13
- **Kullanılan AI aracı:** Copilot SDK in VS Code
- **İstemin amacı:** Var olan veritabanı katmanını kullanarak kitap API'sinin
  listeleme, arama, tek kayıt okuma, oluşturma, güncelleme ve silme uçlarını
  uygulamak.
- **Özgün istem metni (tam):**

```text
Act as a senior Python Flask REST API developer.

Implement the complete REST API for my BPR281 project: Kitap Yönetim API.

Use the existing db.py and schema.sql files.

Required endpoints:

1. GET /
Return API name and available endpoints as JSON.
2. GET /api/kitaplar
Return all books as a JSON array.
Support searching using ?q=.
Search must be case-insensitive.
Empty q returns all books.
3. GET /api/kitaplar/<id>
Return one book.
Return 404 if it does not exist.
4. POST /api/kitaplar
Create a new book.
Required fields: baslik and yazar.
Optional field: yayin_yili.
Return HTTP 201.
5. PUT /api/kitaplar/<id>
Update an existing book.
Return 404 if it does not exist.
6. DELETE /api/kitaplar/<id>
Delete a book.
Return HTTP 204.
Return 404 if it does not exist.
Technical requirements:

- Use Flask.
- Use SQLite through db.py.
- All request and response bodies must use JSON.
- All errors must return JSON.
- Use correct HTTP status codes.
- Use parameterized SQL queries.
- Keep the code clean and beginner-friendly.
- Do not introduce unnecessary frameworks.
- Do not implement JWT authentication because it is not required.
Explain every endpoint in Turkish.

At the end, provide example requests and JSON responses for all endpoints.
```

- **AI yanıtının özeti:** Mevcut konuşma kaydında bu istem için ayrı bir son
  yanıt metni yoktur. İstemden sonra `app.py` içinde ana sayfa ve belirtilen
  kitap CRUD uçları uygulanmıştır; listeleme `q` ile aramayı, hatalar JSON
  yanıtlarını ve uçlar uygun HTTP durum kodlarını kullanır.
- **Karar:** Kabul edildi.
- **Kararın gerekçesi:** Mevcut `app.py` uygulaması istenen altı uç noktayı
  içerir, SQLite işlemlerini `db.py` üzerinden yürütür ve sorgu değerlerini
  parametrelerle bağlar. Sonraki pytest isteminde bu uçların temel başarılı
  ve hatalı senaryoları için testler oluşturulmuştur.

### 3. Girdi doğrulama ve hata yönetimi

- **Tarih:** 2026-12-13
- **Kullanılan AI aracı:** Copilot SDK in VS Code
- **İstemin amacı:** Kitap alanları için girdi kurallarını ve API'nin JSON
  hata yanıtlarını tanımlayıp uygulamak.
- **Özgün istem metni (tam):**

```text
Act as a professional Python Flask Backend Developer.

Review and improve the validation and error handling of my Kitap Yönetim API.

Requirements from my BPR281 assignment:

1. baslik:

- Required.
- Must not be empty.
- Maximum 200 characters.
2. yazar:

- Required.
- Must not be empty.
3. yayin_yili:

- Optional.
- Must be an integer if provided.
- Must be between 1450 and the current year.
4. Invalid JSON must return HTTP 400.
5. Missing required fields must return HTTP 400.
6. Invalid field values must return HTTP 400.
7. Non-existing book IDs must return HTTP 404.
8. Every error response must be JSON.
9. Error format should be:
{"hata": "Açıklayıcı hata mesajı"}
10. Unexpected errors must be handled safely without exposing sensitive technical information.
Additional requirements:

- Preserve all existing working endpoints.
- Do not break CRUD functionality.
- Use clear validation functions.
- Add meaningful comments.
- Explain the validation logic in Turkish.
Review app.py and db.py before making changes.

At the end, provide examples of valid and invalid requests and their expected HTTP status codes.
```

- **AI yanıtının özeti:** `app.py` içinde kitap alanı doğrulamaları, Türkçe JSON
  hata biçimi ve istemciye teknik ayrıntı göndermeyen beklenmeyen hata yönetimi
  eklendi. Yanıtta odaklı testlerin geçtiği; tam test çalıştırmasında ise
  mevcut Unicode test verisi nedeniyle bir testin başarısız olduğu bildirildi.
- **Karar:** Kabul edildi.
- **Kararın gerekçesi:** Mevcut doğrulama kodu başlık ve yazarı boş olmayan metin
  olarak denetler, başlık için 200 karakter sınırı uygular ve yayın yılını
  geçerli aralıkta bir tam sayı olarak kontrol eder. HTTP hataları JSON
  biçimindedir; beklenmeyen hatalarda teknik ayrıntı istemciye döndürülmez.

### 4. pytest test paketi

- **Tarih:** 2026-12-13
- **Kullanılan AI aracı:** Copilot SDK in VS Code
- **İstemin amacı:** Flask test istemcisi ve geçici SQLite veritabanları
  kullanarak API gereksinimlerini otomatik test etmek.
- **Özgün istem metni (tam):**

```text
Act as a professional Python QA Engineer specializing in pytest and Flask REST APIs.

Create a complete automated test suite for my BPR281 Kitap Yönetim API.

Create:
tests/test_api.py

IMPORTANT:
Tests must use a separate temporary SQLite test database.
Never use the real application database during testing.

Implement at least 10 tests covering these exact scenarios:

T1: GET /api/kitaplar when database is empty.
Expected: HTTP 200 and empty JSON array.

T2: POST a valid book.
Expected: HTTP 201 and book information with an ID.

T3: POST without baslik.
Expected: HTTP 400 and JSON error.

T4: GET /api/kitaplar/9999.
Expected: HTTP 404.

T5: PUT to update a book's yazar, then GET the book.
Expected: HTTP 200 and updated author.

T6: DELETE a book, then GET the same ID.
Expected: HTTP 204 followed by HTTP 404.

T7: Search using ?q= with mixed uppercase and lowercase letters.
Expected: Only matching books are returned.

T8: Verify database persistence after restarting the application or reopening the database connection.
Expected: Previously saved books remain available.

T9: Send malformed JSON using POST.
Expected: HTTP 400.

T10: GET /
Expected: HTTP 200 and API name plus endpoint list.

Requirements:

- Use pytest fixtures.
- Use Flask test_client.
- Isolate every test.
- Use assertions for status codes and JSON responses.
- Avoid unnecessary external dependencies.
- Make all tests reproducible.
Run the tests and fix any failures without weakening the requirements.

Explain every test in Turkish.

At the end, show the pytest command and expected successful output.
```

- **AI yanıtının özeti:** `tests/test_api.py` içinde T1–T10 senaryoları için
  testler yazıldı. Her test kendine ait `tmp_path` SQLite veritabanını ve
  Flask `test_client` istemcisini kullanacak şekilde yalıtıldı; çalıştırma
  sonucunda `10 passed` bildirildi.
- **Karar:** Kabul edildi.
- **Kararın gerekçesi:** Test dosyasında on senaryonun her biri için ayrı
  doğrulama bulunur. Test istemcisi geçici veritabanıyla çalıştığından gerçek
  `kitaplar.db` dosyası kullanılmaz; testlerin başarıyla çalıştığı da geliştirme
  yanıtında raporlanmıştır.

### 5. README dokümantasyonu

- **Tarih:** 2026-12-13
- **Kullanılan AI aracı:** Copilot SDK in VS Code
- **İstemin amacı:** API'nin kurulumu, kullanımı, uç noktaları ve doğrulama
  kurallarını Türkçe README içinde belgelemek.
- **Özgün istem metni (tam):**

```text
Act as a professional technical documentation writer.

Create a complete README.md in Turkish for my BPR281 Kitap Yönetim API project.

Include:

1. Project title and description.
2. Project purpose and target users.
3. Technologies used:
Python, Flask, SQLite, pytest.
4. Why Flask and SQLite were selected.
5. Complete project directory structure.
6. Installation instructions.
7. Virtual environment activation instructions for Windows.
8. Dependency installation:
pip install -r requirements.txt
9. Database initialization.
10. How to start the Flask server.
11. How to run pytest.
12. Complete endpoint documentation in a table.
13. HTTP methods and status codes.
14. Example JSON requests and responses.
15. Input validation rules.
16. GitHub repository URL placeholder.
Important:

- Documentation must match the actual implementation.
- Do not invent features.
- Write in clear professional Turkish.
- Make the instructions suitable for a beginner student.
```

- **AI yanıtının özeti:** Türkçe README oluşturuldu; proje yapısı, kurulum,
  Windows sanal ortamı, bağımlılıklar, veritabanı başlatma, sunucu/test
  komutları, uç noktalar, durum kodları, JSON örnekleri ve doğrulama kuralları
  belgelendi. Sonraki düzeltmede GitHub URL'si gerçek depo adresine çevrildi
  ve `screenshots/` açıklaması mevcut Postman ve pytest ekran görüntülerine
  göre güncellendi.
- **Karar:** Değiştirilerek kabul edildi.
- **Kararın gerekçesi:** README'nin bölümleri ve kullanım açıklamaları korundu;
  yer tutucu depo URL'si gerçek bağlantıyla değiştirildi ve eski, artık yanlış
  olabilecek boş ekran görüntüsü notu düzeltildi. Böylece dokümantasyon gerçek
  depo ve çalışma alanı içeriğiyle tutarlı hale getirildi.

## Kod Açıklamaları

### Açıklama 1: POST rotası kitap kaydını nasıl oluşturur?

**Dosya:** `app.py` — `create_book()` rotası

```python
@app.post("/api/kitaplar")
def create_book() -> tuple[Response, int]:
    fields = _validated_book_fields(
        _json_object(),
        require_title_and_author=True,
    )
    with database_connection(app.config["DATABASE_PATH"]) as connection:
        cursor = connection.execute(
            "INSERT INTO kitap (baslik, yazar, yayin_yili) "
            "VALUES (?, ?, ?)",
            (fields["baslik"], fields["yazar"], fields["yayin_yili"]),
        )
        book = connection.execute(
            "SELECT id, baslik, yazar, yayin_yili, olusturma "
            "FROM kitap WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()
    return jsonify(dict(book)), 201
```

Tarayıcı veya istemci POST isteğinin JSON gövdesini gönderir. `_json_object()`
gövdenin geçerli bir JSON nesnesi olduğunu kontrol eder. Ardından
`_validated_book_fields()` başlık ve yazarın zorunlu olup olmadığını ve
alanların kurallara uyup uymadığını denetler. Geçerli alanlar SQLite'a
parametreli `INSERT` sorgusuyla eklenir. Veritabanının oluşturduğu ID ile
kayıt tekrar okunur ve JSON olarak `201 Created` durum koduyla istemciye
döndürülür.

### Açıklama 2: Yayın yılı doğrulama koşulu

**Dosya:** `app.py` — `_validated_book_fields()` fonksiyonu

```python
if (
    not isinstance(year, int)
    or isinstance(year, bool)
    or not 1450 <= year <= date.today().year
):
    abort(
        400,
        description=(
            f"yayin_yili 1450 ile {date.today().year} arasında "
            "bir tam sayı olmalıdır."
        ),
    )
```

Bu koşul, gönderilen yayın yılının tam sayı olmasını ve 1450 ile sistemin
geçerli yılı arasında kalmasını sağlar. Python'da `bool`, `int` türünün alt
türü olduğu için `True` ve `False` ayrıca reddedilir. Koşul sağlanmazsa API,
`400 Bad Request` durum koduyla açıklayıcı JSON hata yanıtı üretir.
