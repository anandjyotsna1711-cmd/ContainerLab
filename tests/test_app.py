import os
import tempfile
import unittest
from unittest.mock import patch

import app.app as app_module


class ContainerLabTests(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = os.path.join(self.temp_dir.name, "test.db")

        self.db_patch = patch.object(app_module, "DATABASE", self.db_path)
        self.db_patch.start()

        self.makedirs_patch = patch("app.app.os.makedirs")
        self.makedirs_patch.start()

        app_module.initialize_database()

        self.redis_patch = patch.object(
            app_module.cache, "incr", return_value=1
        )
        self.redis_patch.start()

        self.client = app_module.app.test_client()

    def tearDown(self):
        self.redis_patch.stop()
        self.makedirs_patch.stop()
        self.db_patch.stop()
        self.temp_dir.cleanup()

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_add_note(self):
        response = self.client.post(
            "/add",
            data={"content": "CI pipeline test note"},
            follow_redirects=True
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"CI pipeline test note", response.data)

    def test_delete_note(self):
        self.client.post("/add", data={"content": "Temporary note"})

        conn = app_module.get_db()
        note = conn.execute("SELECT id FROM notes").fetchone()
        conn.close()

        response = self.client.post(
            f"/delete/{note['id']}",
            follow_redirects=True
        )

        self.assertEqual(response.status_code, 200)
        self.assertNotIn(b"Temporary note", response.data)


if __name__ == "__main__":
    unittest.main()
