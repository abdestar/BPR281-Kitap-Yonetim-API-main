"""SQLite veritabanı bağlantısını ve başlangıç şemasını yönetir."""

from contextlib import contextmanager
from pathlib import Path
import sqlite3
from typing import Generator


PROJECT_DIR = Path(__file__).resolve().parent
DEFAULT_DATABASE_PATH = PROJECT_DIR / "kitaplar.db"
SCHEMA_PATH = PROJECT_DIR / "schema.sql"


def get_db_connection(
    db_path: str | Path = DEFAULT_DATABASE_PATH,
) -> sqlite3.Connection:
    """Belirtilen kalıcı SQLite dosyasına bağlantı açar.

    Dönen bağlantıyı kullanan kod kapatmalıdır. Bağlantının güvenli şekilde
    kapanması için çoğu durumda ``database_connection`` tercih edilmelidir.
    """
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    return connection


@contextmanager
def database_connection(
    db_path: str | Path = DEFAULT_DATABASE_PATH,
) -> Generator[sqlite3.Connection, None, None]:
    """Bağlantıyı açar, işlemi tamamlar ve bağlantıyı her durumda kapatır."""
    connection = get_db_connection(db_path)
    try:
        with connection:
            yield connection
    finally:
        connection.close()


def init_db(db_path: str | Path = DEFAULT_DATABASE_PATH) -> None:
    """schema.sql dosyasını belirtilen veritabanında çalıştırır."""
    schema_sql = SCHEMA_PATH.read_text(encoding="utf-8")
    with database_connection(db_path) as connection:
        # Şema dosyası sabit SQL içerir; kullanıcı girdisi SQL'e eklenmez.
        connection.executescript(schema_sql)
