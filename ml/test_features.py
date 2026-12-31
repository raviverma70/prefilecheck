import unittest

from features import (
    FEATURES, averages, edit_distance, length_gap, longest, pair_features,
    same_first_letter, same_sound, shared_letters, soundex,
)
from make_pairs import make_pairs


class FeaturesTest(unittest.TestCase):
    def test_edit_distance(self):
        cases = [
            ("Ravi", "Ravi", 0),
            ("Ravi", "Rani", 1),  # change one letter
            ("Anil", "Annil", 1),  # add one letter
            ("Deepak", "Dipak", 2),  # change one, remove one
            ("", "Ravi", 4),
        ]
        for a, b, expected in cases:
            with self.subTest(a=a, b=b):
                self.assertEqual(edit_distance(a, b), expected)

    def test_shared_letters(self):
        self.assertEqual(shared_letters("Ravi", "Ravi"), 1)
        self.assertEqual(shared_letters("Ravi", "Rani"), 0.75)  # r, a, i: 2 * 3 / 8
        self.assertEqual(shared_letters("Anil", "Annil"), 8 / 9)  # the second n has no partner
        self.assertEqual(shared_letters("Ravi", "Moon"), 0)
        self.assertEqual(shared_letters("", ""), 0)  # and no division by zero

    def test_soundex_known_codes(self):
        # The first five are standard examples of the method.
        codes = {
            "Robert": "R163", "Rupert": "R163", "Ashcraft": "A261", "Tymczak": "T522", "Pfister": "P236",
            "Deepak": "D120", "Ravi": "R100", "Rani": "R500", "": "",
        }
        for name, code in codes.items():
            with self.subTest(name=name):
                self.assertEqual(soundex(name), code)

    def test_same_sound(self):
        self.assertEqual(same_sound("Irfan", "Irphan"), 1)
        self.assertEqual(same_sound("Ravi", "Rani"), 0)
        self.assertEqual(same_sound("", ""), 0)
        # Soundex is not perfect. It was made for English, so it gets these two wrong.
        self.assertEqual(same_sound("Ravi", "Rawi"), 0)
        self.assertEqual(same_sound("Kiran", "Karan"), 1)

    def test_lengths(self):
        self.assertEqual((longest("Anil", "Annil"), length_gap("Anil", "Annil")), (5, 1))
        self.assertEqual((longest("Ravi", "Rani"), length_gap("Ravi", "Rani")), (4, 0))

    def test_order_capitals_and_spaces_do_not_matter(self):
        for pair in make_pairs():
            a, b = pair["name_a"], pair["name_b"]
            with self.subTest(a=a, b=b):
                self.assertEqual(pair_features(a, b), pair_features(b, a))
                self.assertEqual(pair_features(a, b), pair_features(f" {a.upper()} ", b))

    def test_averages_use_only_the_asked_label(self):
        pairs = [
            {"name_a": "Ravi", "name_b": "Rani", "label": "different"},
            {"name_a": "Ravi", "name_b": "Mohan", "label": "different"},
            {"name_a": "Anil", "name_b": "Annil", "label": "spelling"},
        ]
        self.assertEqual(averages(pairs, "different")["longest"], 4.5)
        self.assertEqual(averages(pairs, "spelling")["longest"], 5)

    @unittest.skip("Day 4 task: remove this line when same_first_letter is written")
    def test_same_first_letter(self):
        self.assertEqual(same_first_letter("Ravi", " rani"), 1)
        self.assertEqual(same_first_letter("Zoya", "Joya"), 0)
        self.assertEqual(same_first_letter("", ""), 0)
        self.assertIn("same_first_letter", FEATURES)


if __name__ == "__main__":
    unittest.main()
