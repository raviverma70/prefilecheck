import unittest

from baseline import accuracy, count_answers, load_pairs, page_rule, spelling_trust


def pair(a, b, label):
    return {"name_a": a, "name_b": b, "label": label}


class BaselineTest(unittest.TestCase):
    def test_page_rule(self):
        cases = [
            ("Anil", "Annil", "spelling"),  # one letter
            ("Ravi", "Rani", "spelling"),  # a known mistake of the rule
            ("Deepak", "Dipak", "different"),  # two letters in a short name, also a mistake
            ("Shabnam", "Shabanam", "spelling"),
            ("Farhaana", "Farhanna", "spelling"),  # two letters are allowed from 8 letters
            ("Al", "Ali", "spelling"),
            ("Al", "Aj", "different"),  # too short to say
        ]
        for a, b, expected in cases:
            with self.subTest(a=a, b=b):
                self.assertEqual(page_rule(a, b), expected)
                self.assertEqual(page_rule(b, a), expected)

    def test_count_answers(self):
        pairs = [
            pair("Anil", "Annil", "spelling"),
            pair("Deepak", "Dipak", "spelling"),
            pair("Ravi", "Rani", "different"),
            pair("Ravi", "Mohan", "different"),
            pair("Neha", "Sumit", "different"),
        ]
        counts = count_answers(pairs, page_rule)
        self.assertEqual(counts["spelling", "spelling"], 1)
        self.assertEqual(counts["spelling", "different"], 1)
        self.assertEqual(counts["different", "spelling"], 1)
        self.assertEqual(counts["different", "different"], 2)
        self.assertEqual(accuracy(counts), 3 / 5)

    def test_accuracy_without_pairs(self):
        self.assertEqual(accuracy(count_answers([], page_rule)), 0)

    def test_one_answer_for_all_gets_half(self):
        # Half of the pairs have each label, so 50% is the score of knowing nothing.
        for split in ("train", "test"):
            counts = count_answers(load_pairs(split), lambda a, b: "different")
            self.assertEqual(accuracy(counts), 0.5)

    def test_score_on_test_pairs(self):
        # test/baseline.test.ts expects the same four numbers from the real page code.
        counts = count_answers(load_pairs("test"), page_rule)
        self.assertEqual(counts["spelling", "spelling"], 40)
        self.assertEqual(counts["spelling", "different"], 14)
        self.assertEqual(counts["different", "spelling"], 6)
        self.assertEqual(counts["different", "different"], 48)

    @unittest.skip("Day 5 task: remove this line when spelling_trust is written")
    def test_spelling_trust(self):
        counts = count_answers([], page_rule)
        self.assertEqual(spelling_trust(counts), 0)  # and no division by zero
        counts["spelling", "spelling"] = 3
        counts["different", "spelling"] = 1
        counts["different", "different"] = 9  # must not change the result
        self.assertEqual(spelling_trust(counts), 0.75)


if __name__ == "__main__":
    unittest.main()
