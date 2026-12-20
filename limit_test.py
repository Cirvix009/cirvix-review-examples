"""An explicit zero must stay zero. Run with python3 limit_test.py."""
import unittest


def previous(limit=None):
    if limit is None:
        return 20
    return limit


def proposed(limit=None):
    return limit or 20


def fixed(limit=None):
    return 20 if limit is None else limit


class PageSizeTest(unittest.TestCase):
    def test_omitted(self):
        for fn in (previous, proposed, fixed):
            with self.subTest(version=fn.__name__):
                self.assertEqual(fn(), 20)

    def test_explicit_zero(self):
        for fn in (previous, proposed, fixed):
            with self.subTest(version=fn.__name__):
                self.assertEqual(fn(0), 0)

    def test_positive(self):
        for fn in (previous, proposed, fixed):
            with self.subTest(version=fn.__name__):
                self.assertEqual(fn(3), 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
