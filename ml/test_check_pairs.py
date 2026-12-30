import unittest

from check_pairs import (
    CHECKS, find_duplicates, find_self_pairs, find_shared_names, find_wrong_labels, sound_key,
)
from make_pairs import LOOKALIKES, NAMES, make_pairs
from split_names import name_families, split_names


def pair(a, b, label="spelling", split="train"):
    return {"name_a": a, "name_b": b, "label": label, "split": split}


class CheckPairsTest(unittest.TestCase):
    def test_our_pairs_pass_every_check(self):
        for title, check in CHECKS:
            with self.subTest(check=title):
                self.assertEqual(check(make_pairs()), [])

    # The tests below plant a mistake, to prove that each check can find one.
    def test_finds_duplicates_in_either_order(self):
        self.assertEqual(len(find_duplicates([pair("Pooja", "Puja"), pair("Puja", "Pooja")])), 1)
        self.assertEqual(find_duplicates([pair("Pooja", "Puja"), pair("Geeta", "Gita")]), [])

    def test_finds_wrong_labels(self):
        wrong = [
            pair("Ravi", "Rani"),
            pair("Zoya", "Joya"),  # was in the Day 2 file
            pair("Ravi", "Raavi"),  # was in the Day 2 file
            pair("Pooja", "Puja", "different"),
        ]
        self.assertEqual(len(find_wrong_labels(wrong)), len(wrong))
        right = [pair("Pooja", "Puja"), pair("Ravi", "Rani", "different"), pair("Nisha", "Nisa", "different")]
        self.assertEqual(find_wrong_labels(right), [])

    def test_finds_a_name_shared_by_train_and_test(self):
        self.assertEqual(len(find_shared_names([pair("Ravi", "Ravee"), pair("Ravi", "Rawi", split="test")])), 2)
        # Dipak and Deepak are one name, even when written in two ways.
        self.assertTrue(find_shared_names([pair("Deepak", "Deepaak"), pair("Dipak", "Rani", "different", "test")]))

    def test_sound_key(self):
        self.assertEqual(sound_key("Deepak"), sound_key("Dipak"))
        self.assertEqual(sound_key("Irphan"), sound_key("Irfan"))
        self.assertNotEqual(sound_key("Ravi"), sound_key("Rani"))

    @unittest.skip("Day 3 task: remove this line when find_self_pairs is written")
    def test_finds_self_pairs(self):
        self.assertEqual(len(find_self_pairs([pair("Ravi", "Ravi"), pair("Ravi", "RAVI ")])), 2)
        self.assertEqual(find_self_pairs(make_pairs()), [])


class SplitNamesTest(unittest.TestCase):
    def test_families_join_through_a_shared_name(self):
        families = name_families(["Amit", "Ajit", "Sumit", "Zoya"], [("Amit", "Ajit"), ("Amit", "Sumit")])
        self.assertEqual([set(f) for f in families], [{"Amit", "Ajit", "Sumit"}, {"Zoya"}])

    def test_every_name_gets_one_side_and_lookalikes_stay_together(self):
        side = split_names(NAMES, LOOKALIKES)
        self.assertEqual(set(side), set(NAMES))
        for a, b in LOOKALIKES:
            self.assertEqual(side[a], side[b])

    def test_test_side_is_close_to_its_share(self):
        share = list(split_names(NAMES, LOOKALIKES).values()).count("test") / len(NAMES)
        self.assertGreater(share, 0.2)
        self.assertLessEqual(share, 0.3)


if __name__ == "__main__":
    unittest.main()
