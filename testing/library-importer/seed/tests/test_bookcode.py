import unittest

from project.bookcode import valid_isbn10


class AdmissionTests(unittest.TestCase):
    def test_known_numeric_code(self):
        self.assertIs(valid_isbn10("0-306-40615-2"), True)

    def test_incomplete(self):
        self.assertIs(valid_isbn10("123"), False)
