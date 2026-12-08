import csv
import math
import re
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline


class loadCSV(BaseEstimator, TransformerMixin):
    def __init__(self, text_column="review"):
        self.text_column = text_column

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        if isinstance(X, str):
            rows = []
            with open(X, mode="r", encoding="utf-8", newline="") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    rows.append(row.get(self.text_column, ""))
            return rows
        return X


class removeNAN(BaseEstimator, TransformerMixin):
    def fit(self, X, y=None):
        return self

    def transform(self, X):
        out = []
        for item in X:
            if item is None or (isinstance(item, float) and math.isnan(item)):
                out.append("")
            else:
                out.append(str(item))
        return out


class removeLinks(BaseEstimator, TransformerMixin):
    def fit(self, X, y=None):
        return self

    def transform(self, X):
        return [re.sub(r"(https?://\S+|www\.\S+)", "", t) for t in X]


class removeNumbers(BaseEstimator, TransformerMixin):
    def fit(self, X, y=None):
        return self

    def transform(self, X):
        return [re.sub(r"\d+", "", t) for t in X]


class cleanSymbols(BaseEstimator, TransformerMixin):
    def fit(self, X, y=None):
        return self

    def transform(self, X):
        return [re.sub(r"[^\w\s]", " ", t) for t in X]


class cleanSpaces(BaseEstimator, TransformerMixin):
    def fit(self, X, y=None):
        return self

    def transform(self, X):
        return [re.sub(r"\s+", " ", t).strip() for t in X]


def load_labels(csv_path, label_column="sentiment"):
    labels = []
    with open(csv_path, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            labels.append(row[label_column])
    return labels


csv_file = "reviews.csv"
labels = load_labels(csv_file, label_column="sentiment")

router = make_pipeline(
    loadCSV(text_column="review"),
    removeNAN(),
    removeLinks(),
    removeNumbers(),
    cleanSymbols(),
    cleanSpaces(),
    TfidfVectorizer(),
    LogisticRegression(max_iter=1000)
)

router.fit(csv_file, labels)

test_reviews = [
    "Amazing product, works great!",
    "Broke after one day, very disappointed",
    "Good display, but battery could be better"
]

predictions = router.predict(test_reviews)

for review, sentiment in zip(test_reviews, predictions):
    print("Review:", review)
    print("Sentiment:", sentiment)
    print("-" * 40)