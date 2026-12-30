import csv
import unittest

from make_pairs import LOOKALIKES, NAMES, OUTPUT, SPELLING_RULES, count_rules, make_pairs, spellings


class MakePairsTest(unittest.TestCase):
    def test_known_spellings(self):
        cases = [
            ("Deepak", "Dipak", "ee-to-i"),
            ("Salim", "Saleem", "i-to-ee"),
            ("Pooja", "Puja", "oo-to-u"),
            ("Arun", "Aroon", "u-to-oo"),
            ("Rajesh", "Raajesh", "a-to-aa"),
            ("Javed", "Jawed", "v-to-w"),
            ("Shabana", "Sabana", "sh-to-s"),
            ("Irfan", "Irphan", "f-to-ph"),
            ("Firoz", "Firoj", "z-to-j"),
            ("Anil", "Annil", "double-letter"),
        ]
        for name, new, rule in cases:
            with self.subTest(name=name, rule=rule):
                self.assertIn((new, rule), spellings(name))
        # Every rule must have an example above.
        self.assertEqual({c[2] for c in cases}, {r[0] for r in SPELLING_RULES})

    def test_a_different_name_is_never_called_a_spelling(self):
        self.assertNotIn("Nisa", [new for new, _ in spellings("Nisha")])
        for name in NAMES:
            for new, _ in spellings(name):
                self.assertNotIn(new, NAMES)

    def test_two_names_never_share_a_spelling(self):
        # If they did, the "different" label for those two names would be doubtful.
        owner = {}
        for name in NAMES:
            for new, _ in spellings(name):
                self.assertEqual(owner.setdefault(new, name), name)

    def test_lookalikes_use_names_from_the_list(self):
        for pair in LOOKALIKES:
            self.assertLessEqual(set(pair), set(NAMES))

    def test_labels_are_balanced(self):
        for split in ("train", "test"):
            with self.subTest(split=split):
                labels = [pair["label"] for pair in make_pairs() if pair["split"] == split]
                self.assertEqual(set(labels), {"spelling", "different"})
                self.assertEqual(labels.count("spelling"), labels.count("different"))

    def test_saved_file_matches_the_code(self):
        # Fails when someone edits the rules and forgets to run the script again.
        with OUTPUT.open(newline="", encoding="utf-8") as file:
            self.assertEqual(list(csv.DictReader(file)), make_pairs())

    @unittest.skip("Day 2 task: remove this line when count_rules is written")
    def test_count_rules(self):
        self.assertEqual(count_rules([]), {})
        pairs = [{"rule": "v-to-w"}, {"rule": "random"}, {"rule": "v-to-w"}]
        self.assertEqual(count_rules(pairs), {"v-to-w": 2, "random": 1})
        self.assertEqual(sum(count_rules(make_pairs()).values()), len(make_pairs()))


if __name__ == "__main__":
    unittest.main()
