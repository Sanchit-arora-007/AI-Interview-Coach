def generate_feedback(score, feedback_list):
    result = f"Score: {score}/10\n\n"

    if score >= 8:
        result += "Excellent answer! Very well structured.\n"
    elif score >= 5:
        result += "Good answer, but can be improved.\n"
    else:
        result += "Weak answer. Needs improvement.\n"

    result += "\nSuggestions:\n"

    if not feedback_list:
        result += "- Great job! Keep it up.\n"
    else:
        for f in feedback_list:
            result += f"- {f}\n"

    return result