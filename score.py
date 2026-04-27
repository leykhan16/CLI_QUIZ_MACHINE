# score.py
def calculate_score(correct_answers, total_questions):
    if total_questions == 0:
        return 0
    score = (correct_answers / total_questions) * 100
    return round(score, 2)

def save_score(username, score, filename="scores.txt"):
    with open(filename, "a") as file:
        file.write(f"{username}: {score}%\n")
        
def load_scores(filename="scores.txt"):
    scores = {}
    try:
        with open(filename, "r") as file:
            for line in file:
                if ": " in line:
                    username, score = line.strip().split(": ")
                    scores[username] = float(score.replace("%", ""))
    except FileNotFoundError:
        pass
    return scores