import pandas as pd
import random

df = pd.read_csv("dataset/questions.csv")

def get_question(domain):
    filtered = df[df["domain"] == domain]

    if filtered.empty:
        return "No questions available"

    return random.choice(filtered["question"].tolist())

def get_domains():
    return df["domain"].unique().tolist()
