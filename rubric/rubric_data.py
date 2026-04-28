# Purpose: Stores rubric definitions (scoring-aware)

RUBRICS = {
    "conceptual": {
        "max_marks": 5,
        "criteria": [
            {"point": "Concept understanding", "marks": 2},
            {"point": "Correct explanation", "marks": 1},
            {"point": "Use of formula/example (if applicable)", "marks": 1},
            {"point": "Clarity of explanation", "marks": 1}
        ]
    },

    "problem_solving": {
        "max_marks": 5,
        "criteria": [
            {"point": "Correct approach", "marks": 2},
            {"point": "Step-by-step solution", "marks": 1},
            {"point": "Calculation accuracy", "marks": 1},
            {"point": "Final answer correctness", "marks": 1}
        ]
    },

    "descriptive": {
        "max_marks": 5,
        "criteria": [
            {"point": "Relevance to question", "marks": 1},
            {"point": "Coverage of key points", "marks": 2},
            {"point": "Clarity and structure", "marks": 1},
            {"point": "Language quality", "marks": 1}
        ]
    },

    "fallback": {
        "max_marks": 5,
        "criteria": [
            {"point": "Relevance", "marks": 1},
            {"point": "Coverage", "marks": 1},
            {"point": "Clarity", "marks": 1},
            {"point": "Logical flow", "marks": 1},
            {"point": "Language", "marks": 1}
        ]
    }
}