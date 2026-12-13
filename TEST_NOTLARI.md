# Test Notları

## Test çalıştırması

- **Tarih:** 2026-12-13
- **Komut:** `venv\Scripts\python.exe -m pytest -v tests\test_api.py`
- **Test aracı:** pytest 9.2.0
- **Python:** 3.13.13
- **Gerçek sonuç:** `10 passed in 0.43s`

Komut proje kök dizininde çalıştırılmıştır. Aşağıdaki “Gerçek Sonuç” ve
“Durum” sütunları bu pytest çalıştırmasının ayrıntılı çıktısına dayanır.

## T1–T10 senaryoları

| Test No | Test Girdisi | Beklenen Sonuç | Gerçek Sonuç | Durum |
| --- | --- | --- | --- | --- |
| **T1** | Boş geçici test veritabanında `GET /api/kitaplar` | HTTP `200`; boş JSON dizisi (`[]`) | HTTP `200`; JSON yanıtı `[]` | **PASSED** |
| **T2** | `POST /api/kitaplar` ile geçerli `baslik`, `yazar` ve `yayin_yili` alanları | HTTP `201`; oluşturulan kitap bilgileri ve bir ID | HTTP `201`; JSON kitap nesnesi, ID ve gönderilen alanlar doğrulandı | **PASSED** |
| **T3** | `POST /api/kitaplar` JSON gövdesinde `baslik` olmadan, yalnızca `yazar` gönderilmesi | HTTP `400`; JSON hata yanıtı | HTTP `400`; `hata` alanı içeren JSON yanıtı | **PASSED** |
| **T4** | `GET /api/kitaplar/9999`; test veritabanında bu ID bulunmuyor | HTTP `404` | HTTP `404`; JSON hata yanıtı | **PASSED** |
| **T5** | Önce kitap oluşturma, sonra `PUT /api/kitaplar/<id>` ile `yazar` değerini güncelleme ve ardından aynı kayda GET | Güncelleme HTTP `200`; GET yanıtında güncel yazar | PUT ve GET HTTP `200`; her iki yanıtta da `Yeni Yazar` doğrulandı | **PASSED** |
| **T6** | Kitap oluşturma, `DELETE /api/kitaplar/<id>` ve ardından aynı ID için GET | DELETE HTTP `204`; sonraki GET HTTP `404` | DELETE HTTP `204` ve boş gövde; sonraki GET HTTP `404` | **PASSED** |
| **T7** | Eşleşen ve eşleşmeyen iki kitap oluşturup `GET /api/kitaplar?q=zAmAnLaR` isteği gönderme | HTTP `200`; yalnızca arama terimiyle eşleşen kitaplar | HTTP `200`; yalnızca eşleşen kitabın ID'si döndü | **PASSED** |
| **T8** | Kitap oluşturma, aynı geçici SQLite dosyasıyla uygulamayı yeniden oluşturma ve kayıt için GET | Önceden kaydedilmiş kitap yeniden başlatma sonrasında erişilebilir olmalı | Yeniden oluşturulan uygulamadan HTTP `200`; kitap başlığı ve yazarı korundu | **PASSED** |
| **T9** | `POST /api/kitaplar` ile kapatılmamış/bozuk JSON gövdesi gönderme | HTTP `400` | HTTP `400`; `hata` alanı içeren JSON yanıtı | **PASSED** |
| **T10** | `GET /` | HTTP `200`; API adı ve uç nokta listesi | HTTP `200`; `Kitap Yönetim API` adı ve uç nokta listesi doğrulandı | **PASSED** |

## Özet

| Toplam | Başarılı | Başarısız |
| ---: | ---: | ---: |
| 10 | 10 | 0 |

Bu sonuç yalnızca yukarıdaki komutla bu tarihte çalıştırılan T1–T10 testleri
için geçerlidir. Testler `tests/test_api.py` içinde her test için ayrı geçici
SQLite veritabanı kullanır; gerçek uygulama veritabanı test veritabanı olarak
kullanılmaz.
