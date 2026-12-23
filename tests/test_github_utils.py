import unittest

from backend.utils.github_utils import parse_github_url


class TestGithubUtils(unittest.TestCase):
    def test_valid_github_urls(self):
        cases = [
            ("https://github.com/numfocus/MOSS", ("numfocus", "MOSS")),
            ("https://github.com/pallets/flask/", ("pallets", "flask")),
            ("https://github.com/pallets/flask.git", ("pallets", "flask")),
            ("http://github.com/pallets/flask", ("pallets", "flask")),
            ("HTTPS://GITHUB.COM/USER/REPO.GIT", ("USER", "REPO")),
        ]
        for url, expected in cases:
            with self.subTest(url=url):
                self.assertEqual(parse_github_url(url), expected)

    def test_invalid_github_urls_return_none(self):
        invalid = [
            "https://github.com/django/django/tree/main",
            "https://gitlab.com/user/repo",
            "https://github.com/just_owner",
            "https://github.com//repo",
            "invalid-url",
            "",
            None,
        ]
        for url in invalid:
            with self.subTest(url=url):
                self.assertIsNone(parse_github_url(url))


if __name__ == "__main__":
    unittest.main()
