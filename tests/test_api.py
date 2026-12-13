"""SQLite veritabanı başlangıç testleri."""

from db import database_connection, init_db


def test_init_db_uses_separate_persistent_database(tmp_path):
    database_path = tmp_path / "test_kitaplar.db"

    init_db(database_path)
    init_db(database_path)

    with database_connection(database_path) as connection:
        connection.execute(
            "INSERT INTO kitap (baslik, yazar) VALUES (?, ?)",
            ("Deneme Kitabı", "Deneme Yazarı"),
        )

    with database_connection(database_path) as connection:
        kitap = connection.execute(
            "SELECT baslik, yazar, yayin_yili, olusturma FROM kitap"
        ).fetchone()

    assert kitap["baslik"] == "Deneme Kitabı"
    assert kitap["yazar"] == "Deneme Yazarı"
    assert kitap["yayin_yili"] is None
    assert kitap["olusturma"]
