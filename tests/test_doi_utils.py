import unittest

from backend.utils.doi_utils import extract_dois_from_text, is_valid_doi_format


class TestDoiUtils(unittest.TestCase):
    def test_extract_dois_empty_returns_empty_list(self):
        self.assertEqual(extract_dois_from_text(""), [])

    def test_extract_dois_handles_prefixes_and_deduplicates(self):
        text = (
            "See doi:10.1234/abc.def and https://doi.org/10.1234/abc.def "
            "and https://dx.doi.org/10.5678/xyz-123."
        )
        self.assertEqual(
            extract_dois_from_text(text),
            ["10.1234/abc.def", "10.5678/xyz-123"],
        )

    def test_extract_dois_strips_trailing_punctuation(self):
        text = "Cited in (10.1000/182), [10.1001/jama.2020.1234]; and <10.5555/12345678>."
        self.assertEqual(
            extract_dois_from_text(text),
            ["10.1000/182", "10.1001/jama.2020.1234", "10.5555/12345678"],
        )

    def test_is_valid_doi_format(self):
        self.assertTrue(is_valid_doi_format("10.1000/182"))
        self.assertTrue(is_valid_doi_format("10.123456789/foo-bar_1"))
        self.assertFalse(is_valid_doi_format("10.123/short-prefix"))
        self.assertFalse(is_valid_doi_format("https://doi.org/10.1000/182"))
        self.assertFalse(is_valid_doi_format(""))


if __name__ == "__main__":
    unittest.main()
