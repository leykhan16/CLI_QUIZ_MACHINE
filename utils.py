# utilis.py
import random
def shuffle_questions(questions, seed=None):
    if seed is not None:
        random.seed(seed)
    random.shuffle(questions)
    return questions

def get_random_questions(questions, num_questions=5, seed=None):
    if seed is not None:
        random.seed(seed)
    return random.sample(questions, min(num_questions, len(questions)))

def debug_module(module):
    print(f"Debugging module: {module.__name__}")
    print("Functions:")
    for func in dir(module):
        if callable(getattr(module, func)) and not func.startswith("__"):
            print(f" - {func}")