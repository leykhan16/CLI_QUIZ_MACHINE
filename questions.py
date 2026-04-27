# questions for the quiz from level Easy to level Hard
questions = {
    "Easy": [
        {
            "question": "What is the capital of France?",
            "options": ["A) Berlin", "B) Madrid", "C) Paris", "D) Rome"],
            "answer": "C"
        },
        {
            "question": "What is 2 + 2?",
            "options": ["A) 3", "B) 4", "C) 5", "D) 6"],
            "answer": "B"
        },
        {
            "question": "What color is the sky on a clear day?",
            "options": ["A) Blue", "B) Green", "C) Red", "D) Yellow"],
            "answer": "A"
        }
    ],
    "Medium": [
        {
            "question": "Who wrote 'To Kill a Mockingbird'?",
            "options": ["A) Harper Lee", "B) J.K. Rowling", "C) Ernest Hemingway", "D) F. Scott Fitzgerald"],
            "answer": "A"
        },
        {
            "question": "What is the largest planet in our solar system?",
            "options": ["A) Earth", "B) Mars", "C) Jupiter", "D) Saturn"],
            "answer": "C"
        },
        {
            "question": "What is the chemical symbol for gold?",
            "options": ["A) Au", "B) Ag", "C) Fe", "D) Hg"],
            "answer": "A"
        }
    ],
    "Hard": [
        {
            "question": "What is the derivative of sin(x)?",
            "options": ["A) cos(x)", "B) -cos(x)", "C) -sin(x)", "D) sin(x)"],
            "answer": "A"
        },
        {
            "question": "Who is known as the father of modern physics?",
            "options": ["A) Isaac Newton", "B) Albert Einstein", "C) Galileo Galilei", "D) Niels Bohr"],
            "answer": "B"
        },
        {
            "question": "What is the capital of Mongolia?",
            "options": ["A) Ulaanbaatar", "B) Astana", "C) Tashkent", "D) Bishkek"],
            "answer": "A"
        }
    ]
}
# filter questions by level
def get_questions_by_level(level):
    return questions.get(level, [])
