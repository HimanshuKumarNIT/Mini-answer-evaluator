# Purpose: Handles LLM evaluation (with and without rubric)

import google.generativeai as genai
from config import GEMINI_API_KEY
from llm.prompt import build_prompt, build_prompt_no_rubric

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


# ✅ WITH RUBRIC (existing)
def evaluate_answer(question, answer, rubric):
    prompt = build_prompt(question, answer, rubric)

    response = model.generate_content(
        prompt,
        generation_config={
            "temperature": 0
        }
    )

    return response.text


# ✅ WITHOUT RUBRIC (new - for comparison)
def evaluate_answer_no_rubric(question, answer):
    prompt = build_prompt_no_rubric(question, answer)

    response = model.generate_content(
        prompt,
        generation_config={
            "temperature": 0
        }
    )

    return response.text