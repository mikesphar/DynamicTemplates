import unittest

from version import version


class BuildVersionTest(unittest.TestCase):
    def test_builds(self):
        for ref, expected in {
            "heads/main": "2.6.0-dev.52",
            "heads/test": "2.6.0-dev.52",
            "pull/4/merge": "2.6.0-pr.4.52",
            "tags/v2.6.0-rc.1": "2.6.0-rc.1",
            "tags/v2.6.0": "2.6.0",
        }.items():
            with self.subTest(ref=ref):
                self.assertEqual(version("2.6.0", "refs/" + ref, "52"), expected)

    def test_invalid_versions(self):
        for base in ("2.06.0", "v2.6.0", "2.6", "2.6.0\nother"):
            with self.assertRaises(ValueError):
                version(base, "refs/heads/main", "52")
        for tag in ("v2.7.0", "v2.6.0-rc.0", "v2.6.0-rc.01", "v2.6.0-dev"):
            with self.assertRaises(ValueError):
                version("2.6.0", "refs/tags/" + tag, "52")


if __name__ == "__main__":
    unittest.main()
