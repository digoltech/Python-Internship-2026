import json
import tempfile
import unittest
from pathlib import Path

from app import app


ALLOWED_ORIGIN = "chrome-extension://sample-extension-id"


class PagePocketApiTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.database_path = Path(self.temporary_directory.name) / "test.sqlite3"
        app.config.update(
            TESTING=True,
            DATABASE_PATH=str(self.database_path),
            ALLOWED_EXTENSION_ORIGIN=ALLOWED_ORIGIN,
        )
        self.client = app.test_client()

    def tearDown(self):
        self.temporary_directory.cleanup()

    def extension_headers(self):
        return {"Origin": ALLOWED_ORIGIN}

    def test_health_endpoint(self):
        response = self.client.get("/api/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "ok")

    def test_rejects_non_http_url(self):
        response = self.client.post(
            "/api/bookmarks",
            json={"title": "Browser page", "url": "chrome://settings"},
            headers=self.extension_headers(),
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("HTTP and HTTPS", response.get_json()["error"])

    def test_rejects_credentials_in_url(self):
        response = self.client.post(
            "/api/bookmarks",
            json={
                "title": "Private URL",
                "url": "https://user:password@example.com/private",
            },
            headers=self.extension_headers(),
        )

        self.assertEqual(response.status_code, 400)

    def test_allows_preflight_for_configured_extension(self):
        response = self.client.options(
            "/api/bookmarks",
            headers={
                "Origin": ALLOWED_ORIGIN,
                "Access-Control-Request-Method": "POST",
                "Access-Control-Request-Headers": "content-type",
            },
        )

        self.assertEqual(response.status_code, 204)
        self.assertEqual(
            response.headers["Access-Control-Allow-Origin"],
            ALLOWED_ORIGIN,
        )

    def test_saves_and_updates_duplicate_url(self):
        first = self.client.post(
            "/api/bookmarks",
            json={"title": "First title", "url": "https://example.com/page"},
            headers=self.extension_headers(),
        )
        second = self.client.post(
            "/api/bookmarks",
            json={"title": "Updated title", "url": "https://example.com/page"},
            headers=self.extension_headers(),
        )

        self.assertEqual(first.status_code, 201)
        self.assertTrue(first.get_json()["created"])
        self.assertEqual(second.status_code, 200)
        self.assertFalse(second.get_json()["created"])
        self.assertEqual(
            second.get_json()["bookmark"]["title"],
            "Updated title",
        )

    def test_search_and_export(self):
        self.client.post(
            "/api/bookmarks",
            json={"title": "Python Guide", "url": "https://example.com/python"},
            headers=self.extension_headers(),
        )

        search = self.client.get("/api/bookmarks?q=python")
        export = self.client.get("/api/export")

        self.assertEqual(len(search.get_json()["bookmarks"]), 1)
        self.assertEqual(search.get_json()["bookmarks"][0]["title"], "Python Guide")
        self.assertEqual(export.mimetype, "application/json")
        self.assertEqual(len(json.loads(export.data)["bookmarks"]), 1)

    def test_delete_bookmark(self):
        saved = self.client.post(
            "/api/bookmarks",
            json={"title": "Example", "url": "https://example.com"},
            headers=self.extension_headers(),
        ).get_json()["bookmark"]

        response = self.client.delete(
            f"/api/bookmarks/{saved['id']}",
            headers=self.extension_headers(),
        )
        missing = self.client.delete(
            f"/api/bookmarks/{saved['id']}",
            headers=self.extension_headers(),
        )

        self.assertEqual(response.status_code, 204)
        self.assertEqual(missing.status_code, 404)

    def test_rejects_unapproved_origin(self):
        response = self.client.get(
            "/api/bookmarks",
            headers={"Origin": "https://unapproved.example"},
        )

        self.assertEqual(response.status_code, 403)


if __name__ == "__main__":
    unittest.main()
