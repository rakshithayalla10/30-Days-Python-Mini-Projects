
# Day 5 - Python Quiz Application

questions = [
    {
        "question": "Which language are we learning?",
        "options": ["A. Java", "B. Python", "C. C++", "D. HTML"],
        "answer": "B"
    },
    {
        "question": "Which keyword is used to define a function?",
        "options": ["A. function", "B. define", "C. def", "D. fun"],
        "answer": "C"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["A. int", "B. str", "C. list", "D. bool"],
        "answer": "D"
    },
    {
        "question": "Which symbol is used for comments?",
        "options": ["A. //", "B. #", "C. <!--", "D. **"],
        "answer": "B"
    },
    {
        "question": "Which function displays output?",
        "options": ["A. input()", "B. print()", "C. output()", "D. show()"],
        "answer": "B"
    }
]


def run_quiz():
    score = 0

    print("\n================================")
    print("      PYTHON QUIZ APPLICATION")
    print("================================")

    for item in questions:
        print("\n" + item["question"])

        for option in item["options"]:
            print(option)

        while True:
            answer = input("Enter your answer (A/B/C/D): ").strip().upper()

            if answer in ["A", "B", "C", "D"]:
                break
            else:
                print("Invalid input! Enter A, B, C, or D.")

        if answer == item["answer"]:
            print("Correct answer!")
            score += 1
        else:
            print("Wrong answer!")
            print("Correct answer:", item["answer"])

    total = len(questions)
    percentage = (score / total) * 100

    print("\n================================")
    print("           QUIZ RESULT")
    print("================================")
    print("Total Questions:", total)
    print("Correct Answers:", score)
    print("Wrong Answers:", total - score)
    print("Your Score:", score, "/", total)
    print("Percentage:", percentage, "%")

    if percentage >= 80:
        print("Excellent performance!")
    elif percentage >= 50:
        print("Good effort! Keep practicing.")
    else:
        print("Keep learning and try again!")

    print("================================")


if __name__ == "__main__":
    run_quiz()
