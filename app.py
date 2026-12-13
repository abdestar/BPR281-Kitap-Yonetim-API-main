"""Flask REST API for the Kitap Yönetim project."""

from pathlib import Path
from typing import Any

from flask import Flask, Response, abort, jsonify, request
from werkzeug.exceptions import BadRequest, HTTPException

from db import DEFAULT_DATABASE_PATH, database_connection, init_db


BOOK_FIELDS = {"baslik", "yazar", "yayin_yili"}


def _json_object() -> dict[str, Any]:
    """Return a JSON object from the request or stop with a JSON-friendly error."""
    if not request.is_json:
        abort(400, description="İstek gövdesi JSON biçiminde olmalıdır.")

    try:
        data = request.get_json()
    except BadRequest as error:
        raise BadRequest(
            description="İstek gövdesi geçerli bir JSON olmalıdır."
        ) from error

    if not isinstance(data, dict):
        abort(400, description="JSON gövdesi bir nesne olmalıdır.")
    return data


def _validated_book_fields(
    data: dict[str, Any],
    *,
    require_title_and_author: bool,
) -> dict[str, Any]:
    """Validate supported book fields and return normalized values."""
    unsupported_fields = set(data) - BOOK_FIELDS
    if unsupported_fields:
        names = ", ".join(sorted(unsupported_fields))
        abort(400, description=f"Desteklenmeyen alanlar: {names}.")

    if require_title_and_author:
        missing_fields = {"baslik", "yazar"} - set(data)
        if missing_fields:
            names = ", ".join(sorted(missing_fields))
            abort(400, description=f"Gerekli alanlar eksik: {names}.")

    fields = {}
    for field in ("baslik", "yazar"):
        if field in data:
            value = data[field]
            if not isinstance(value, str) or not value.strip():
                abort(400, description=f"{field} boş olmayan bir metin olmalıdır.")
            fields[field] = value.strip()

    if "yayin_yili" in data:
        year = data["yayin_yili"]
        if year is not None and (
            not isinstance(year, int) or isinstance(year, bool)
        ):
            abort(400, description="yayin_yili bir tam sayı veya null olmalıdır.")
        fields["yayin_yili"] = year
    elif require_title_and_author:
        fields["yayin_yili"] = None

    if not fields:
        abort(400, description="Güncellenecek en az bir kitap alanı gönderilmelidir.")
    return fields


def create_app(database_path: str | Path | None = None) -> Flask:
    """Create the Flask app and initialize its configured SQLite database."""
    app = Flask(__name__)
    app.config["DATABASE_PATH"] = database_path or DEFAULT_DATABASE_PATH
    init_db(app.config["DATABASE_PATH"])

    @app.errorhandler(HTTPException)
    def handle_http_error(error: HTTPException) -> tuple[Response, int]:
        """Return HTTP errors as JSON instead of Flask's default HTML."""
        message = error.description
        if error.code == 404:
            message = "Kitap veya adres bulunamadı."
        elif error.code == 405:
            message = "Bu HTTP yöntemi bu adres için desteklenmiyor."
        elif error.code is not None and error.code >= 500:
            message = "Sunucu hatası."
        return jsonify({"error": message}), error.code or 500

    @app.get("/")
    def index() -> Response:
        return jsonify(
            {
                "name": "Kitap Yönetim API",
                "endpoints": [
                    {"method": "GET", "path": "/", "description": "API bilgisi"},
                    {
                        "method": "GET",
                        "path": "/api/kitaplar",
                        "description": "Kitapları listele veya q ile ara",
                    },
                    {
                        "method": "GET",
                        "path": "/api/kitaplar/<id>",
                        "description": "Bir kitabı getir",
                    },
                    {
                        "method": "POST",
                        "path": "/api/kitaplar",
                        "description": "Kitap oluştur",
                    },
                    {
                        "method": "PUT",
                        "path": "/api/kitaplar/<id>",
                        "description": "Kitabı güncelle",
                    },
                    {
                        "method": "DELETE",
                        "path": "/api/kitaplar/<id>",
                        "description": "Kitabı sil",
                    },
                ],
            }
        )

    @app.get("/api/kitaplar")
    def list_books() -> Response:
        search_term = request.args.get("q", "").strip().casefold()
        with database_connection(app.config["DATABASE_PATH"]) as connection:
            rows = connection.execute(
                "SELECT id, baslik, yazar, yayin_yili, olusturma "
                "FROM kitap ORDER BY id"
            ).fetchall()

        # casefold() handles Unicode case differences beyond SQLite's ASCII LIKE.
        books = [
            dict(row)
            for row in rows
            if not search_term
            or search_term in row["baslik"].casefold()
            or search_term in row["yazar"].casefold()
        ]
        return jsonify(books)

    @app.get("/api/kitaplar/<int:book_id>")
    def get_book(book_id: int) -> Response:
        with database_connection(app.config["DATABASE_PATH"]) as connection:
            book = connection.execute(
                "SELECT id, baslik, yazar, yayin_yili, olusturma "
                "FROM kitap WHERE id = ?",
                (book_id,),
            ).fetchone()

        if book is None:
            abort(404, description="Kitap bulunamadı.")
        return jsonify(dict(book))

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

    @app.put("/api/kitaplar/<int:book_id>")
    def update_book(book_id: int) -> Response:
        fields = _validated_book_fields(
            _json_object(),
            require_title_and_author=False,
        )
        # Field names come only from the fixed whitelist; values remain bound parameters.
        assignments = ", ".join(f"{field} = ?" for field in fields)
        values = [*fields.values(), book_id]

        with database_connection(app.config["DATABASE_PATH"]) as connection:
            cursor = connection.execute(
                f"UPDATE kitap SET {assignments} WHERE id = ?",
                values,
            )
            if cursor.rowcount == 0:
                abort(404, description="Kitap bulunamadı.")
            book = connection.execute(
                "SELECT id, baslik, yazar, yayin_yili, olusturma "
                "FROM kitap WHERE id = ?",
                (book_id,),
            ).fetchone()
        return jsonify(dict(book))

    @app.delete("/api/kitaplar/<int:book_id>")
    def delete_book(book_id: int) -> tuple[str, int]:
        with database_connection(app.config["DATABASE_PATH"]) as connection:
            cursor = connection.execute(
                "DELETE FROM kitap WHERE id = ?",
                (book_id,),
            )
            if cursor.rowcount == 0:
                abort(404, description="Kitap bulunamadı.")
        return "", 204

    return app


app = create_app()


if __name__ == "__main__":
    app.run()
