# Mini Answer Evaluator (Rubric + LLM)

## Overview

This project implements a **mini answer evaluation system** that simulates how teachers grade student responses.
It combines:

* **Rule-based rubric selection**
* **LLM-based evaluation**

The system ensures that grading is **structured, consistent, and explainable**, rather than relying on generic AI responses.

---

## Objective

To evaluate a student's answer using:

* A relevant **rubric**
* An **LLM (Gemini)**

And return:

* Marks awarded
* Maximum marks
* Feedback
* Justification

---

## Approach

### 1. Rubric-Based Evaluation

* Questions are analyzed using **simple keyword matching**
* Based on question type, a suitable rubric is selected:

  * **Conceptual** (definitions, explanations)
  * **Problem-solving** (calculations, steps)
  * **Descriptive** (long-form answers)
  * **Fallback** (for unknown cases)

Each rubric contains:

* Clearly defined **criteria**
* **Marks distribution per criterion**

---

### 2. LLM Evaluation (Gemini)

The system sends:

* Question
* Student answer
* Retrieved rubric

to the LLM.

The LLM is guided using a **strict prompt** to:

* Evaluate based only on rubric
* Deduct marks logically
* Return **structured JSON output**

---

### 3. Structured Output

The output is always returned in the following format:

```json
{
  "marks_awarded": 3,
  "max_marks": 5,
  "feedback": "Explanation is correct but missing details.",
  "justification": "Partial concept understanding; missing key components."
}
```

---

### 4. Bonus: Comparison (With vs Without Rubric)

The system also evaluates the same answer in two ways:

#### With Rubric

* Structured evaluation
* Consistent scoring
* Clear reasoning

#### Without Rubric

* Generic evaluation
* Less structured feedback
* More variability

This demonstrates the importance of **rubric-guided evaluation**.

---

## Key Features

* Rubric-driven evaluation logic
* Controlled LLM prompting
* Structured JSON output
* Fallback handling for unknown questions
* CLI-based interface
* Comparison between guided and unguided evaluation

---

## Tech Stack

* Python
* Google Gemini API
* Simple CLI interface

---

## How to Run

1. Clone the repository
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```
3. Add your API key in `.env`:

   ```
   GEMINI_API_KEY=your_api_key_here
   ```
4. Run the application:

   ```bash
   python app.py
   ```

---

## Sample Output

```
=== WITH RUBRIC ===
{
  "marks_awarded": 3,
  "max_marks": 5,
  "feedback": "...",
  "justification": "..."
}

=== WITHOUT RUBRIC ===
{
  "marks_awarded": 3,
  "max_marks": 5,
  "feedback": "...",
  "justification": "..."
}
```

---

## Limitations

* Relies on LLM output consistency
* Keyword-based rubric selection (can be improved)
* JSON output may require parsing/cleanup
* Comparison difference depends on prompt design

---

## Future Improvements

* Advanced rubric retrieval (semantic matching)
* More domain-specific rubrics
* Web-based UI
* Improved evaluation consistency
* Enhanced comparison analysis

---

## Key Insight

> Using a rubric significantly improves the **consistency, structure, and explainability** of LLM-based evaluation compared to unguided responses.

---

## Conclusion

This project demonstrates how combining **rule-based systems with LLMs** can produce more reliable and interpretable AI outputs, especially in evaluation tasks.
