# Purpose: Builds structured prompt for evaluation

def build_prompt(question, answer, rubric):
    return f"""
You are a strict evaluator.

Evaluate the student's answer using ONLY the given rubric.

Question:
{question}

Student Answer:
{answer}

Rubric:
Max Marks: {rubric['max_marks']}
Criteria:
{rubric['criteria']}

Instructions:
- Evaluate based strictly on each rubric criterion
- Do NOT assume missing information
- Deduct marks for missing or incorrect parts
- Be strict and realistic (like a teacher)
- Ensure marks_awarded <= max_marks
- Ensure total marks match sum of awarded criteria marks

Output ONLY valid JSON in this format:
{{
  "marks_awarded": <number>,
  "max_marks": {rubric['max_marks']},
  "feedback": "<short feedback>",
  "justification": "<clear reasoning based on rubric>"
}}
"""

# Purpose: Builds prompt WITHOUT rubric (for comparison)

def build_prompt_no_rubric(question, answer):
    return f"""
You are an evaluator.

Evaluate the student's answer to the question.

Question:
{question}

Student Answer:
{answer}

Instructions:
- You are an evaluator.
- Evaluate the student's answer.
- Give marks out of 5 and short feedback.
- Do not analyze in detail.
- Do not break into multiple points.
- Return JSON only.
 
Output ONLY valid JSON in this format:
{{
  "marks_awarded": <number>,
  "max_marks": 5,
  "feedback": "<short feedback>",
  "justification": "<reasoning>"
}}
"""