import unittest
from demo import analyze


class AnalyzeTest(unittest.TestCase):
    def test_weak_match(self):
        original = analyze({"body":"café"})
        self.assertEqual(analyze({"body":"café","if_none_match":["W/" + original["etag"]]})["status"],304)

    def test_stale_tag_get_and_head(self):
        payload = {"body":"new","if_none_match":['"stale"']}
        self.assertEqual(analyze(payload)["body"], "new")
        self.assertIsNone(analyze(dict(payload, method="HEAD"))["body"])

    def test_wildcard(self):
        self.assertEqual(analyze({"body":"","if_none_match":["*"]})["status"], 304)
