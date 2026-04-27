#main.py
from score import calculate_score, save_score, load_scores
from utils import shuffle_questions, get_random_questions, debug_module
from questions import get_questions_by_level
import random

def main():
    print("Welcome to the Quiz Game!")
    username = input("Please enter your name: ")
    
    # Choose difficulty level
    level = input("Choose difficulty level (Easy, Medium, Hard): ")
    questions = get_questions_by_level(level)
    
    if not questions:
        print("Invalid level selected. Exiting the game.")
        return
    
    # Shuffle and select random questions
    shuffled_questions = shuffle_questions(questions)
    selected_questions = get_random_questions(shuffled_questions, num_questions=5)
    
    correct_answers = 0
    
    for q in selected_questions:
        print("\n" + q["question"])
        for option in q["options"]:
            print(option)
        
        answer = input("Your answer (A, B, C, D): ").upper()
        if answer == q["answer"]:
            correct_answers += 1
    
    score = calculate_score(correct_answers, len(selected_questions))
    print(f"\n{username}, your score is: {score}%")
    
    save_score(username, score)
    print("Your score has been saved. Thank you for playing!")
if __name__ == "__main__":
    main()
    