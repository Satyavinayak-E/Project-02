import threading
import unittest
from http.server import HTTPServer
from urllib.request import urlopen

from app.app import AppHandler, APP_VERSION


class TestApplication(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), AppHandler)
        cls.port = cls.server.server_address[1]

        cls.thread = threading.Thread(
            target=cls.server.serve_forever,
            daemon=True
        )
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def test_health_endpoint(self):
        with urlopen(
            f"http://127.0.0.1:{self.port}/health"
        ) as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(response.read(), b"OK")

    def test_homepage_contains_app_name_and_version(self):
        with urlopen(
            f"http://127.0.0.1:{self.port}/"
        ) as response:
            page = response.read().decode()

        self.assertIn("DevOps Lab Application", page)
        self.assertIn(APP_VERSION, page)


if __name__ == "__main__":
    unittest.main()
