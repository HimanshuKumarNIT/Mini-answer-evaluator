# Purpose: Main CLI interface for answer evaluation (with comparison)

from rubric.retrieval import get_rubric
from llm.evaluator import evaluate_answer, evaluate_answer_no_rubric
from utils.parser import extract_json


def main():
    print("=== Mini Answer Evaluator ===\n")

    question = input("Enter Question:\n")
    answer = input("\nEnter Student Answer:\n")

    # Step 1: Get rubric
    rubric_name, rubric = get_rubric(question)
    print(f"\n[INFO] Using Rubric: {rubric_name}")

    # ✅ WITH RUBRIC
    raw_response_rubric = evaluate_answer(question, answer, rubric)
    result_rubric = extract_json(raw_response_rubric)

    # ✅ WITHOUT RUBRIC
    raw_response_no_rubric = evaluate_answer_no_rubric(question, answer)
    result_no_rubric = extract_json(raw_response_no_rubric)

    # Output
    print("\n=== WITH RUBRIC ===")
    print(result_rubric)

    print("\n=== WITHOUT RUBRIC ===")
    print(result_no_rubric)


if __name__ == "__main__":
    main()