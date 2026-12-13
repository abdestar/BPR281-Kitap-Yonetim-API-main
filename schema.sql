-- Kitap kayıtları için tablo.
CREATE TABLE IF NOT EXISTS kitap (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    baslik TEXT NOT NULL,
    yazar TEXT NOT NULL,
    yayin_yili INTEGER,
    olusturma TEXT DEFAULT CURRENT_TIMESTAMP
);
