from __future__ import annotations

import json
import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterator
from urllib.parse import urlsplit

from dotenv import load_dotenv
from flask import Flask, jsonify, request


PROJECT_DIR = Path(__file__).resolve().parent
load_dotenv(PROJECT_DIR / ".env")

app = Flask(__name__)
app.config["DATABASE_PATH"] = os.environ.get(
    "DATABASE_PATH", str(PROJECT_DIR / "data" / "pagepocket.sqlite3")
)
app.config["ALLOWED_EXTENSION_ORIGIN"] = os.environ.get(
    "ALLOWED_EXTENSION_ORIGIN", ""
).strip()

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS bookmarks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    url TEXT NOT NULL UNIQUE,
    created_at TEXT NOT NULL
)
"""


@contextmanager
def database() -> Iterator[sqlite3.Connection]:
    """Open the configured database and ensure the bookmark table exists."""
    database_path = Path(app.config["DATABASE_PATH"])
    if not database_path.is_absolute():
        database_path = PROJECT_DIR / database_path
    database_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    connection.execute(CREATE_TABLE_SQL)
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()


def bookmark_to_dict(row: sqlite3.Row) -> dict[str, int | str]:
    return {
        "id": int(row["id"]),
        "title": str(row["title"]),
        "url": str(row["url"]),
        "created_at": str(row["created_at"]),
    }


@app.before_request
def restrict_api_origin():
    if not request.path.startswith("/api/"):
        return None

    origin = request.headers.get("Origin")
    allowed_origin = app.config["ALLOWED_EXTENSION_ORIGIN"]
    if origin:
        if not allowed_origin or origin != allowed_origin:
            return jsonify(error="This browser origin is not allowed."), 403
        return None

    if request.remote_addr not in {"127.0.0.1", "::1"}:
        return jsonify(error="API requests must come from this computer."), 403
    return None


@app.after_request
def add_extension_cors_headers(response):
    origin = request.headers.get("Origin")
    allowed_origin = app.config["ALLOWED_EXTENSION_ORIGIN"]
    if request.path.startswith("/api/") and origin and origin == allowed_origin:
        response.headers["Access-Control-Allow-Origin"] = allowed_origin
        response.headers["Access-Control-Allow-Methods"] = "GET, POST, DELETE, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type"
        response.headers["Access-Control-Max-Age"] = "600"
        response.headers["Vary"] = "Origin"
    return response


@app.get("/api/health")
def health():
    return jsonify(status="ok", service="PagePocket local API")


@app.route("/api/bookmarks", methods=["GET", "POST", "OPTIONS"])
def bookmarks():
    if request.method == "OPTIONS":
        return "", 204

    if request.method == "GET":
        query = request.args.get("q", "").strip()[:100]
        with database() as connection:
            if query:
                rows = connection.execute(
                    """
                    SELECT id, title, url, created_at
                    FROM bookmarks
                    WHERE instr(lower(title), lower(?)) > 0
                       OR instr(lower(url), lower(?)) > 0
                    ORDER BY created_at DESC, id DESC
                    """,
                    (query, query),
                ).fetchall()
            else:
                rows = connection.execute(
                    """
                    SELECT id, title, url, created_at
                    FROM bookmarks
                    ORDER BY created_at DESC, id DESC
                    """
                ).fetchall()
        return jsonify(bookmarks=[bookmark_to_dict(row) for row in rows])

    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify(error="Send a JSON object with title and url fields."), 400

    raw_url = payload.get("url")
    raw_title = payload.get("title", "")
    if not isinstance(raw_url, str) or not isinstance(raw_title, str):
        return jsonify(error="The title and url must be text values."), 400

    url = raw_url.strip()
    title = raw_title.strip()
    if len(url) > 2048 or not url:
        return jsonify(error="Enter a URL with no more than 2048 characters."), 400

    try:
        parsed_url = urlsplit(url)
        hostname = parsed_url.hostname
    except ValueError:
        return jsonify(error="Enter a valid HTTP or HTTPS page URL."), 400

    if (
        parsed_url.scheme not in {"http", "https"}
        or not parsed_url.netloc
        or not hostname
        or parsed_url.username
        or parsed_url.password
    ):
        return jsonify(error="Only valid HTTP and HTTPS page URLs can be saved."), 400

    title = (title or url)[:300]
    saved_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    with database() as connection:
        existing = connection.execute(
            "SELECT id FROM bookmarks WHERE url = ?", (url,)
        ).fetchone()
        if existing:
            connection.execute(
                "UPDATE bookmarks SET title = ? WHERE id = ?",
                (title, int(existing["id"])),
            )
            created = False
            bookmark_id = int(existing["id"])
        else:
            cursor = connection.execute(
                """
                INSERT INTO bookmarks (title, url, created_at)
                VALUES (?, ?, ?)
                """,
                (title, url, saved_at),
            )
            created = True
            bookmark_id = int(cursor.lastrowid)

        row = connection.execute(
            "SELECT id, title, url, created_at FROM bookmarks WHERE id = ?",
            (bookmark_id,),
        ).fetchone()

    return jsonify(bookmark=bookmark_to_dict(row), created=created), (
        201 if created else 200
    )


@app.route("/api/bookmarks/<int:bookmark_id>", methods=["DELETE", "OPTIONS"])
def delete_bookmark(bookmark_id: int):
    if request.method == "OPTIONS":
        return "", 204

    with database() as connection:
        cursor = connection.execute(
            "DELETE FROM bookmarks WHERE id = ?", (bookmark_id,)
        )
        if cursor.rowcount == 0:
            return jsonify(error="Bookmark was not found."), 404
    return "", 204


@app.get("/api/export")
def export_bookmarks():
    with database() as connection:
        rows = connection.execute(
            """
            SELECT id, title, url, created_at
            FROM bookmarks
            ORDER BY created_at DESC, id DESC
            """
        ).fetchall()

    export_data = {
        "exported_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "bookmarks": [bookmark_to_dict(row) for row in rows],
    }
    return app.response_class(
        response=json.dumps(export_data, indent=2),
        status=200,
        mimetype="application/json",
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=False)
