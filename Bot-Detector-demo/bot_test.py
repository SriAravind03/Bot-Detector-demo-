import unittest
from app import app


class FormDemo(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_display(self):
        self.assertIn(b'tabindex="-1"', self.client.get("/").data)

    def test_normal(self):
        response = self.client.post("/submit", data={"username":"Alex & Jo"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Alex &amp; Jo", response.data)

    def test_flagged(self):
        response = self.client.post("/submit",data={"username":"Demo","middle_name":"filled"})
        self.assertEqual(response.status_code, 403)
        self.assertIn(b"Submission flagged", response.data)

    def test_input_limits(self):
        for name in ("  ", "a"*65):
            self.assertEqual(self.client.post("/submit",data={"username":name}).status_code,400)
        self.assertEqual(self.client.post("/submit",data={"username":"a"*20000}).status_code,413)


if __name__ == "__main__":
    unittest.main()
