import unittest

from scripts.validate_pipeline import validate_csv


class TestPipelineValidation(unittest.TestCase):
    def test_normal_data_passes(self):
        ok, msg = validate_csv("data/raw/practice-data.csv")
        self.assertTrue(ok, msg)

    def test_missing_field_fails(self):
        ok, msg = validate_csv("data/synthetic/missing_field.csv")
        self.assertFalse(ok, msg)
        self.assertIn("status", msg)

    def test_negative_duration_fails(self):
        ok, msg = validate_csv("data/synthetic/bad_constraint.csv")
        self.assertFalse(ok, msg)
        self.assertIn("duration_seconds", msg)


if __name__ == "__main__":
    unittest.main()
