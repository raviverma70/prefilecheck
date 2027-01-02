"""Train our first model, logistic regression, and compare it with the page rule.

Install once: python -m pip install -r ml/requirements.txt
Run from the project folder: python ml/train.py
"""

from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from baseline import LABELS, accuracy, count_answers, load_pairs, page_rule
from features import FEATURES, pair_features, same_sound


def numbers(a: str, b: str) -> list[float]:
    """The features of one pair as a plain list, always in the order of FEATURES."""
    return list(pair_features(a, b).values())


def train_model(pairs: list[dict[str, str]]):
    """Learn one weight per feature from labelled pairs."""
    rows = [numbers(pair["name_a"], pair["name_b"]) for pair in pairs]
    labels = [pair["label"] for pair in pairs]
    # Features have different sizes: longest is about 6, shared_letters is at most 1.
    # StandardScaler brings them to one scale, so that the weights can be compared.
    # Both steps are in one pipeline, so the scale is also learned from train only.
    model = make_pipeline(StandardScaler(), LogisticRegression())
    model.fit(rows, labels)
    return model


def model_rule(model):
    """Wrap the model as rule(a, b) -> label, so count_answers can score it like the page rule."""
    return lambda a, b: str(model.predict([numbers(a, b)])[0])


def spelling_weights(model) -> dict[str, float]:
    """Weight of each feature. Above 0 pushes the answer to "spelling", below 0 to "different"."""
    # scikit-learn sorts the labels by alphabet and its weights point to the last one, "spelling".
    weights = model[-1].coef_[0]
    return {title: float(weight) for title, weight in zip(FEATURES, weights)}


def sound_rule(a: str, b: str) -> str:
    """One feature and no learning. If the model can't beat this, its other features add little."""
    return "spelling" if same_sound(a, b) else "different"


def main() -> None:
    train, test = load_pairs("train"), load_pairs("test")
    model = train_model(train)  # the test pairs are never shown to the model here

    print(f"Trained on {len(train)} made-up pairs, scored on {len(test)} others")
    rules = [("Page rule", page_rule), ("Same sound only", sound_rule), ("Logistic regression", model_rule(model))]
    for title, rule in rules:
        counts = count_answers(test, rule)
        right = sum(counts[label, label] for label in LABELS)
        print(f"\n{title}: {right} of {len(test)} right, {accuracy(counts):.1%}")
        print(f"{'label':12}{'says: spelling':>16}{'says: different':>17}")
        for label in LABELS:
            print(f"{label:12}{counts[label, 'spelling']:16}{counts[label, 'different']:17}")

    print("\nWeights (above 0 means spelling, below 0 means different)")
    for title, weight in spelling_weights(model).items():
        print(f"{title:18}{weight:6.2f}")


if __name__ == "__main__":
    main()
