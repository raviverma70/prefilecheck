import unittest

from baseline import accuracy, count_answers, load_pairs, page_rule
from features import FEATURES
from train import model_rule, numbers, sound_rule, spelling_weights, train_model


class TrainTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Train once and share the model between the tests.
        cls.model = train_model(load_pairs("train"))
        cls.rule = staticmethod(model_rule(cls.model))

    def test_numbers_follow_the_order_of_features(self):
        self.assertEqual(numbers("Ravi", "Rani"), [feature("Ravi", "Rani") for feature in FEATURES.values()])

    def test_known_pairs(self):
        self.assertEqual(self.rule("Deepak", "Dipak"), "spelling")  # the page rule gets these two wrong
        self.assertEqual(self.rule("Ravi", "Rani"), "different")
        self.assertEqual(self.rule("Neha", "Sumit"), "different")

    def test_order_of_names_does_not_matter(self):
        for pair in load_pairs("test"):
            a, b = pair["name_a"], pair["name_b"]
            with self.subTest(a=a, b=b):
                self.assertEqual(self.rule(a, b), self.rule(b, a))

    def test_training_again_gives_the_same_weights(self):
        again = spelling_weights(train_model(load_pairs("train")))
        for title, weight in spelling_weights(self.model).items():
            self.assertAlmostEqual(again[title], weight)

    def test_weights_point_the_right_way(self):
        weights = spelling_weights(self.model)
        self.assertEqual(list(weights), list(FEATURES))
        self.assertGreater(weights["same_sound"], 0)  # same sound: more likely one name
        self.assertLess(weights["edit_distance"], 0)  # more changes: more likely two names

    def test_model_beats_the_page_rule(self):
        # No exact score here, because a new feature in features.py changes it.
        test = load_pairs("test")
        self.assertGreater(accuracy(count_answers(test, self.rule)), accuracy(count_answers(test, page_rule)))

    def test_sound_rule(self):
        self.assertEqual(sound_rule("Deepak", "Dipak"), "spelling")
        self.assertEqual(sound_rule("Ravi", "Rani"), "different")


if __name__ == "__main__":
    unittest.main()
