"""SQLite veritabanı ve REST API testleri."""

import pytest

from app import create_app
from db import database_connection, init_db


@pytest.fixture
def client(tmp_path):
    app = create_app(tmp_path / "test_api.db")
    app.config["TESTING"] = True
    return app.test_client()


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


def test_index_returns_api_name_and_endpoint_list(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.is_json
    assert response.json["name"] == "Kitap Yönetim API"
    assert {"method": "GET", "path": "/api/kitaplar"} in [
        {"method": item["method"], "path": item["path"]}
        for item in response.json["endpoints"]
    ]


def test_create_list_search_and_get_book(client):
    created = client.post(
        "/api/kitaplar",
        json={
            "baslik": "İstanbul Hatırası",
            "yazar": "Ahmet Ümit",
            "yayin_yili": 2010,
        },
    )

    assert created.status_code == 201
    assert created.is_json
    book_id = created.json["id"]

    all_books = client.get("/api/kitaplar?q=")
    assert all_books.status_code == 200
    assert len(all_books.json) == 1

    search_result = client.get("/api/kitaplar?q=İSTANBUL")
    assert len(search_result.json) == 1
    assert search_result.json[0]["id"] == book_id

    author_search = client.get("/api/kitaplar?q=ÜMİT")
    assert len(author_search.json) == 1

    fetched = client.get(f"/api/kitaplar/{book_id}")
    assert fetched.status_code == 200
    assert fetched.json["baslik"] == "İstanbul Hatırası"


def test_create_and_json_errors_are_returned_as_json(client):
    missing_fields = client.post("/api/kitaplar", json={"baslik": "Eksik"})
    assert missing_fields.status_code == 400
    assert missing_fields.is_json
    assert "error" in missing_fields.json

    malformed_json = client.post(
        "/api/kitaplar",
        data="{",
        content_type="application/json",
    )
    assert malformed_json.status_code == 400
    assert malformed_json.is_json

    missing_book = client.get("/api/kitaplar/999")
    assert missing_book.status_code == 404
    assert missing_book.is_json

    missing_route = client.get("/this-route-does-not-exist")
    assert missing_route.status_code == 404
    assert missing_route.is_json


def test_put_updates_fields_and_returns_json_for_missing_book(client):
    created = client.post(
        "/api/kitaplar",
        json={"baslik": "Eski Başlık", "yazar": "Yazar", "yayin_yili": 2000},
    )
    book_id = created.json["id"]

    updated = client.put(
        f"/api/kitaplar/{book_id}",
        json={"baslik": "Yeni Başlık"},
    )

    assert updated.status_code == 200
    assert updated.json["baslik"] == "Yeni Başlık"
    assert updated.json["yazar"] == "Yazar"
    assert updated.json["yayin_yili"] == 2000

    missing = client.put("/api/kitaplar/999", json={"baslik": "Yok"})
    assert missing.status_code == 404
    assert missing.is_json


def test_delete_returns_204_and_missing_book_returns_json_404(client):
    created = client.post(
        "/api/kitaplar",
        json={"baslik": "Silinecek", "yazar": "Yazar"},
    )
    book_id = created.json["id"]

    deleted = client.delete(f"/api/kitaplar/{book_id}")
    assert deleted.status_code == 204
    assert deleted.get_data() == b""

    missing = client.delete(f"/api/kitaplar/{book_id}")
    assert missing.status_code == 404
    assert missing.is_json
