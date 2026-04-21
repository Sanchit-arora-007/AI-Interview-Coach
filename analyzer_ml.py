import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix

data = pd.read_csv("dataset/training_data.csv")

X_text = data["answer"]
y = data["label"]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(X_text)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = MultinomialNB()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)


def get_model_performance():
    return accuracy, cm


def analyze_answer_ml(answer):
    input_data = vectorizer.transform([answer])
    prediction = model.predict(input_data)[0]

    score = 0
    feedback = []

    words = answer.lower().split()

    # 🔹 ML prediction (less harsh now)
    if prediction == "good":
        score += 4
    else:
        score += 2
        feedback.append("Try to sound more confident")

    # 🔹 Length check (relaxed)
    if len(words) > 10:
        score += 2
    else:
        feedback.append("Answer is too short")

    # 🔹 General keywords
    general_keywords = ["team", "project", "experience", "skill"]

    # 🔹 Technical keywords (VERY IMPORTANT 🔥)
    tech_keywords = [
        "function", "recursion", "base", "stack",
        "call", "return", "loop", "condition"
    ]

    matches = sum(1 for word in general_keywords + tech_keywords if word in words)

    if matches > 0:
        score += min(matches, 3)
    else:
        feedback.append("Add technical keywords")

    # 🔹 Structure check (improved)
    if "." in answer or len(words) > 15:
        score += 1
    else:
        feedback.append("Explain in more detail")

    # 🔹 Ensure score limit
    score = min(score, 10)

    return score, feedback