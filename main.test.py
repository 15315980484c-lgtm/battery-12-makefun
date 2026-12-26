import pathlib
import unittest

import main


class BatteryExcuseTest(unittest.TestCase):
    def test_length_in_target_range(self):
        self.assertGreaterEqual(len(main.LINE), 105)
        self.assertLessEqual(len(main.LINE), 130)
        self.assertLessEqual(len(main.LINE), 140)

    def test_single_line_battery_voice(self):
        self.assertNotIn("\n", main.LINE)
        self.assertIn("12%", main.LINE)
        self.assertTrue(main.LINE.startswith("I "))

    def test_specific_twist_present(self):
        self.assertIn("resigned", main.LINE)
        self.assertIn("How to Save Phone Battery", main.LINE)

    def test_output_path_is_absolute_output_entry(self):
        self.assertEqual(str(main.OUTPUT_PATH), "/output/entry.txt")
        source = pathlib.Path(main.__file__).read_text(encoding="utf-8")
        self.assertIn('Path("/output/entry.txt")', source)
        self.assertNotIn("__file__", source)


if __name__ == "__main__":
    unittest.main()
