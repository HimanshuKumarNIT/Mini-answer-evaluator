# Purpose: Select rubric using question type (primary logic)

from rubric.rubric_data import RUBRICS


def get_rubric(question: str):
    q = question.lower()

    # Problem-solving detection
    if any(word in q for word in ["solve", "calculate", "find", "evaluate"]):
        return "problem_solving", RUBRICS["problem_solving"]

    # Conceptual detection
    elif any(word in q for word in ["what", "define", "explain", "why"]):
        return "conceptual", RUBRICS["conceptual"]

    # Descriptive detection
    elif any(word in q for word in ["describe", "discuss", "essay", "write"]):
        return "descriptive", RUBRICS["descriptive"]

    # Fallback
    return "fallback", RUBRICS["fallback"]