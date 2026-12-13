# Yapay Zekâ Kullanım Notları

## Kayıtların doğruluk notu

Bu dosyada yalnızca erişilebilen konuşma geçmişinde bulunan istemler ve yanıt
özetleri gerçek kayıt olarak yazılmıştır. Bu geçmişte dört kullanıcı istemi
doğrulanabilmiştir; README istemi iki kez gönderilmiştir. Önceki proje planlama,
SQLite bağlantısı/tasarımı ve CRUD uygulama istemlerinin özgün metinleri bu
geçmişte bulunmadığından, aşağıda bunlar gerçek istem gibi sunulmamış, açık
yer tutucularla gösterilmiştir. Bu nedenle belge, şu an için en az beş
doğrulanmış geliştirme istemi şartını karşılamamaktadır.

Özgün model adı ve kullanıcıların yanıtlar hakkındaki açık kabul/değişiklik
kararları konuşma kaydında yoktur. Bu bilgiler tahmin edilmemiştir.

## Doğrulanmış istem kayıtları

### 1. Girdi doğrulama ve hata yönetimi

- **Tarih:** 2026-12-13
- **Kullanılan AI aracı:** Copilot SDK in VS Code; model adı kayıtlı değil.
- **İstemin amacı:** Kitap alanlarının doğrulanması ve API hata yanıtlarının
  gereksinimlere uygun hale getirilmesi.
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
  eklendi. Yanıtta odaklı testlerin geçtiği ve tam test çalıştırmasında mevcut
  Unicode test verisi nedeniyle bir testin başarısız olduğu belirtildi.
- **Karar:** `[Kullanıcı tarafından açıkça kaydedilmedi.]`
- **Kararın gerekçesi:** Kod değişiklikleri uygulandı; ancak konuşma geçmişinde
  yanıtın kabul edildiğini, değiştirildiğini veya reddedildiğini belirten açık
  bir kullanıcı kararı bulunmuyor.

### 2. pytest test paketi

- **Tarih:** 2026-12-13
- **Kullanılan AI aracı:** Copilot SDK in VS Code; model adı kayıtlı değil.
- **İstemin amacı:** Geçici SQLite veritabanı ve Flask test istemcisiyle
  gereksinimlerdeki on API senaryosunu otomatik test etmek.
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

- **AI yanıtının özeti:** `tests/test_api.py` içinde T1–T10 için ayrı
  açıklamalı testler ve test başına `tmp_path` veritabanı oluşturuldu.
  `pytest` sonucu `10 passed` olarak raporlandı.
- **Karar:** `[Kullanıcı tarafından açıkça kaydedilmedi.]`
- **Kararın gerekçesi:** İstenen test dosyası oluşturulup çalıştırıldı; ancak
  test yanıtının kabul edildiği/değiştirildiği/reddedildiği açıkça
  belirtilmedi.

### 3. README dokümantasyonu — ilk gönderim

- **Tarih:** 2026-12-13
- **Kullanılan AI aracı:** Copilot SDK in VS Code; model adı kayıtlı değil.
- **İstemin amacı:** API'nin kullanımı ve kurulumunu Türkçe olarak
  belgelendirmek.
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

- **AI yanıtının özeti:** Bu ilk gönderimin ardından konuşma kaydında ayrı bir
  yanıt bulunmuyor. Aynı README istemi daha sonra tekrar gönderilmiş ve
  ardından yanıt verilmiştir.
- **Karar:** `[İlk gönderime ilişkin karar kaydı yok.]`
- **Kararın gerekçesi:** Ayrı bir ilk yanıt ve kullanıcı kararı
  kaydedilmediğinden bunlar ikinci gönderimin yanıtından çıkarılmamıştır.

### 4. README dokümantasyonu — tekrar gönderim

- **Tarih:** 2026-12-13
- **Kullanılan AI aracı:** Copilot SDK in VS Code; model adı kayıtlı değil.
- **İstemin amacı:** Aynı README kapsamını yeniden talep etmek.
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
  belgelendi. Yanıtta yalnızca dokümantasyon değiştiği için testlerin
  çalıştırılmadığı belirtildi.
- **Karar:** `[Kullanıcı tarafından açıkça kaydedilmedi.]`
- **Kararın gerekçesi:** README dosyası oluşturuldu; ancak kullanıcının nihai
  kabul/değişiklik/reddetme kararı konuşma geçmişinde yer almıyor.

## Eksik geçmiş için yer tutucular

Aşağıdaki başlıklar istenen proje konu alanlarıdır; mevcut konuşma geçmişinde
bu başlıklarla ilişkili özgün prompt veya yanıt kaydı bulunmadığı için
**kullanılmış gerçek prompt olarak sayılmamalıdır**. Akademik teslimden önce
özgün konuşma kayıtları bulunursa yer tutucular gerçek bilgilerle
değiştirilmelidir.

### 5. İlk proje planlaması ve yapısı — kayıt eksik

- **Tarih:** `[Kayıt bulunamadı.]`
- **Kullanılan AI aracı:** `[Kayıt bulunamadı.]`
- **Amaç:** Proje planlaması ve başlangıç dosya/klasör yapısı olduğu
  varsayılan konu başlığı; özgün istek kaydı mevcut değil.
- **Özgün prompt metni:** `[Konuşma geçmişinde bulunamadı; metin uydurulmamıştır.]`
- **AI yanıtının özeti:** `[Yanıt kaydı bulunamadı.]`
- **Karar:** `[Belirlenemiyor.]`
- **Karar gerekçesi:** Prompt, yanıt ve kullanıcı kararı için doğrulanabilir
  kayıt bulunmuyor.

### 6. SQLite veritabanı tasarımı ve bağlantısı — kayıt eksik

- **Tarih:** `[Kayıt bulunamadı.]`
- **Kullanılan AI aracı:** `[Kayıt bulunamadı.]`
- **Amaç:** SQLite şeması ve bağlantı yönetimi olduğu varsayılan konu
  başlığı; özgün istek kaydı mevcut değil.
- **Özgün prompt metni:** `[Konuşma geçmişinde bulunamadı; metin uydurulmamıştır.]`
- **AI yanıtının özeti:** `[Yanıt kaydı bulunamadı.]`
- **Karar:** `[Belirlenemiyor.]`
- **Karar gerekçesi:** Projede `db.py` ve `schema.sql` dosyalarının bulunması,
  bunlara ilişkin özgün promptu veya karar sürecini kanıtlamaz.

### 7. Flask REST API ve CRUD — kayıt eksik

- **Tarih:** `[Kayıt bulunamadı.]`
- **Kullanılan AI aracı:** `[Kayıt bulunamadı.]`
- **Amaç:** Flask uç noktaları ve CRUD işlemleri olduğu varsayılan konu
  başlığı; özgün istek kaydı mevcut değil.
- **Özgün prompt metni:** `[Konuşma geçmişinde bulunamadı; metin uydurulmamıştır.]`
- **AI yanıtının özeti:** `[Yanıt kaydı bulunamadı.]`
- **Karar:** `[Belirlenemiyor.]`
- **Karar gerekçesi:** `app.py` içinde CRUD rotalarının bulunması, bu
  geliştirmeler için kullanılmış özgün promptu veya kullanıcı kararını
  doğrulamaz.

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
