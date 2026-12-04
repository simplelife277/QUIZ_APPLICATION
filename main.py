
# DAY 8 - PYTHON QUIZ APPLICATION

def welcome():
    print("=" * 40)
    print("       PYTHON QUIZ APPLICATION")
    print("=" * 40)


questions = [
    {
        "question": "Which language are we learning?",
        "options": ["Java", "Python", "C++", "JavaScript"],
        "answer": "B"
    },
    {
        "question": "Which keyword creates a function in Python?",
        "options": ["for", "if", "def", "while"],
        "answer": "C"
    },
    {
        "question": "Which data type stores multiple items?",
        "options": ["int", "list", "float", "bool"],
        "answer": "B"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "/*", "$"],
        "answer": "B"
    },
    {
        "question": "Which function displays output?",
        "options": ["input()", "print()", "show()", "display()"],
        "answer": "B"
    },
    {
        "question": "Which operator is used for multiplication?",
        "options": ["+", "-", "*", "/"],
        "answer": "C"
    },
    {
        "question": "Which loop repeats while a condition is true?",
        "options": ["for", "if", "while", "def"],
        "answer": "C"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["int", "str", "float", "bool"],
        "answer": "D"
    },
    {
        "question": "How do you get input from the user?",
        "options": ["print()", "input()", "get()", "read()"],
        "answer": "B"
    },
    {
        "question": "Which keyword is used to check a condition?",
        "options": ["if", "for", "def", "return"],
        "answer": "A"
    }
]


def play_quiz(questions):

    score = 0

    for i, q in enumerate(questions, start=1):

        print(f"\nQ{i}. {q['question']}")

        for index, option in enumerate(q["options"]):
            print(f"{chr(65 + index)}. {option}")

        user_answer = input("Enter your answer (A/B/C/D): ").upper()

        if user_answer == q["answer"]:
            print("Correct Answer!")
            score += 1
        else:
            print("Wrong Answer!")

    return score


def show_result(score, total):

    print("\n" + "=" * 40)
    print("             QUIZ RESULT")
    print("=" * 40)

    print(f"Your Score: {score}/{total}")

    percentage = (score / total) * 100
    print(f"Percentage: {percentage:.2f}%")

    print("=" * 40)
    print("Thank you for playing!")


welcome()

final_score = play_quiz(questions)

show_result(final_score, len(questions))
