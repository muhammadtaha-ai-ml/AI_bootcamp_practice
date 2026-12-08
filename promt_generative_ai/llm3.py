import re
import math
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline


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


class cleanSpaces(BaseEstimator, TransformerMixin):
    def fit(self, X, y=None):
        return self

    def transform(self, X):
        return [re.sub(r"\s+", " ", t).strip() for t in X]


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


# Training emails
emails = [
    "My order arrived damaged",
    "Refund still not received",
    "Where is my parcel?",
    "Package is late by a week",
    "I was charged twice",
    "Wrong amount on my card",
    "Item broken in the box",
    "Delivery has not come yet"
]

# Email categories
labels = [
    "refund", "refund",
    "delivery", "delivery",
    "billing", "billing",
    "refund", "delivery"
]

removeNAN()

# Train the machine learning model
router = make_pipeline(
    removeNAN(),
    removeLinks(),
    removeNumbers(),
    cleanSymbols(),
    cleanSpaces(),
    TfidfVectorizer(),
    LogisticRegression(max_iter=1000)
)

router.fit(emails, labels)

# Test emails
test_emails = [
    "Where is my package? Delivery is late",
    "I was charged twice for one book",
    "The item arrived broken"
]

# Predict categories
predictions = router.predict(test_emails)

# Display results
for email, category in zip(test_emails, predictions):
    print("Email:", email)
    print("Category:", category)
    print("-" * 40)