# pylint: disable-all

import unittest

from fastapi.testclient import TestClient

from api.fast import app


class TestApi(unittest.TestCase):
    def test_root_says_hello(self):
        response = TestClient(app).get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("greeting", response.json())
