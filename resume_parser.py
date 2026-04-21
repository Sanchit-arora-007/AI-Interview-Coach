import re

def extract_text_from_resume(file_path):
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read().lower()


def generate_resume_questions(text):
    questions = []

    if "python" in text:
        questions.append("You mentioned Python. Explain a project you built using it.")

    if "machine learning" in text:
        questions.append("Explain a machine learning project from your resume.")

    if "project" in text:
        questions.append("Describe one of your key projects.")

    if "team" in text:
        questions.append("Tell me about a team experience.")

    if "internship" in text:
        questions.append("What did you learn from your internship?")

    if not questions:
        questions.append("Explain something important from your resume.")

    return questions