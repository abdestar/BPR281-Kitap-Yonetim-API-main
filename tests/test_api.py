"""Kitap Yönetim API uç noktaları için yalıtılmış pytest testleri."""

from importlib import import_module
from pathlib import Path
from tempfile import TemporaryDirectory

import db
import pytest


# app modülü yüklenirken varsayılan uygulama da oluşturulur. Bu yan etki gerçek
# kitaplar.db dosyasına erişmesin diye modül yüklenmeden önce geçici yol atanır.
_import_database = TemporaryDirectory(prefix="kitap-api-tests-")
db.DEFAULT_DATABASE_PATH = Path(_import_database.name) / "module_app.sqlite3"
create_app = import_module("app").create_app


@pytest.fixture
def database_path(tmp_path):
    """Her testin kendine ait, geçici SQLite dosyasını sağlar."""
    return tmp_path / "test_kitaplar.sqlite3"


@pytest.fixture
def client(database_path):
    """Test istemcisini yalnızca o teste ayrılmış veritabanıyla hazırlar."""
    app = create_app(database_path)
    assert Path(app.config["DATABASE_PATH"]).resolve() == database_path.resolve()
    app.config["TESTING"] = True
    return app.test_client()


def _create_book(client, baslik="Deneme Kitabı", yazar="Deneme Yazarı"):
    """Diğer testlerin kullanacağı geçerli bir kitabı API üzerinden oluşturur."""
    return client.post(
        "/api/kitaplar",
        json={"baslik": baslik, "yazar": yazar, "yayin_yili": 2020},
    )


def test_t1_empty_book_list_returns_empty_json_array(client):
    """T1: Boş veritabanında kitap listesi 200 ve boş JSON dizisi döndürür."""
    response = client.get("/api/kitaplar")

    assert response.status_code == 200
    assert response.is_json
    assert response.json == []


def test_t2_valid_book_creation_returns_created_book_with_id(client):
    """T2: Geçerli kitap kaydı 201 ve kimlik içeren kitap nesnesi döndürür."""
    response = client.post(
        "/api/kitaplar",
        json={
            "baslik": "Kürk Mantolu Madonna",
            "yazar": "Sabahattin Ali",
            "yayin_yili": 1943,
        },
    )

    assert response.status_code == 201
    assert response.is_json
    assert isinstance(response.json["id"], int)
    assert response.json["baslik"] == "Kürk Mantolu Madonna"
    assert response.json["yazar"] == "Sabahattin Ali"
    assert response.json["yayin_yili"] == 1943


def test_t3_post_without_title_returns_json_400(client):
    """T3: baslik alanı eksik POST isteği açıklamalı JSON ile 400 döndürür."""
    response = client.post("/api/kitaplar", json={"yazar": "Deneme Yazarı"})

    assert response.status_code == 400
    assert response.is_json
    assert set(response.json) == {"hata"}
    assert response.json["hata"]


def test_t4_get_nonexistent_book_returns_404(client):
    """T4: Veritabanında bulunmayan 9999 kimliği için API 404 döndürür."""
    response = client.get("/api/kitaplar/9999")

    assert response.status_code == 404
    assert response.is_json
    assert set(response.json) == {"hata"}


def test_t5_put_updates_author_and_get_returns_updated_book(client):
    """T5: PUT ile yazar güncellenir ve sonraki GET yeni yazarı gösterir."""
    created = _create_book(client)
    assert created.status_code == 201
    book_id = created.json["id"]

    updated = client.put(
        f"/api/kitaplar/{book_id}",
        json={"yazar": "Yeni Yazar"},
    )
    fetched = client.get(f"/api/kitaplar/{book_id}")

    assert updated.status_code == 200
    assert updated.is_json
    assert updated.json["yazar"] == "Yeni Yazar"
    assert fetched.status_code == 200
    assert fetched.json["yazar"] == "Yeni Yazar"


def test_t6_delete_returns_204_and_subsequent_get_returns_404(client):
    """T6: Kitap silme 204, aynı kimlik için sonraki GET ise 404 döndürür."""
    created = _create_book(client)
    assert created.status_code == 201
    book_id = created.json["id"]

    deleted = client.delete(f"/api/kitaplar/{book_id}")
    fetched = client.get(f"/api/kitaplar/{book_id}")

    assert deleted.status_code == 204
    assert deleted.get_data() == b""
    assert fetched.status_code == 404
    assert fetched.is_json


def test_t7_case_insensitive_search_returns_only_matching_books(client):
    """T7: Büyük/küçük harf karışık arama yalnızca eşleşen kitabı döndürür."""
    matching = _create_book(client, baslik="Zamanlar", yazar="Yazar A")
    unrelated = _create_book(client, baslik="Uzak Yol", yazar="Yazar B")
    assert matching.status_code == 201
    assert unrelated.status_code == 201

    response = client.get("/api/kitaplar?q=zAmAnLaR")

    assert response.status_code == 200
    assert response.is_json
    assert [book["id"] for book in response.json] == [matching.json["id"]]


def test_t8_book_persists_after_application_is_recreated(client, database_path):
    """T8: Uygulama aynı test veritabanıyla yeniden açılınca kayıt korunur."""
    created = _create_book(client, baslik="Kalıcı Kitap", yazar="Kalıcı Yazar")
    assert created.status_code == 201

    restarted_app = create_app(database_path)
    restarted_app.config["TESTING"] = True
    restarted_client = restarted_app.test_client()
    response = restarted_client.get(f"/api/kitaplar/{created.json['id']}")

    assert response.status_code == 200
    assert response.is_json
    assert response.json["baslik"] == "Kalıcı Kitap"
    assert response.json["yazar"] == "Kalıcı Yazar"


def test_t9_malformed_json_returns_400(client):
    """T9: Sözdizimi bozuk JSON gövdesi 400 ve JSON hata nesnesi döndürür."""
    response = client.post(
        "/api/kitaplar",
        data='{"baslik": "Eksik JSON", "yazar": "Yazar"',
        content_type="application/json",
    )

    assert response.status_code == 400
    assert response.is_json
    assert set(response.json) == {"hata"}
    assert response.json["hata"]


def test_t10_root_returns_api_name_and_endpoint_list(client):
    """T10: Ana sayfa 200 ile API adını ve uç nokta listesini döndürür."""
    response = client.get("/")

    assert response.status_code == 200
    assert response.is_json
    assert response.json["name"] == "Kitap Yönetim API"
    endpoints = response.json["endpoints"]
    assert isinstance(endpoints, list)
    assert endpoints
    assert {"method": "GET", "path": "/api/kitaplar"} in [
        {"method": endpoint["method"], "path": endpoint["path"]}
        for endpoint in endpoints
    ]
