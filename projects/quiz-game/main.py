questions = [
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. def", "C. make", "D. fun"],
        "answer": "B",
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["A. int", "B. str", "C. bool", "D. list"],
        "answer": "C",
    },
    {
        "question": "Which symbol starts a single-line comment in Python?",
        "options": ["A. #", "B. //", "C. <!--", "D. **"],
        "answer": "A",
    },
    {
        "question": "Which function displays text on the screen?",
        "options": ["A. input()", "B. print()", "C. show()", "D. write()"],
        "answer": "B",
    },
    {
        "question": "Which collection uses key-value pairs?",
        "options": ["A. list", "B. tuple", "C. dictionary", "D. string"],
        "answer": "C",
    },
]


def main():
    score = 0
    print("=== Python Quiz ===")

    for number, item in enumerate(questions, start=1):
        print("\nQuestion", number)
        print(item["question"])
        for option in item["options"]:
            print(option)

        answer = input("Your answer (A/B/C/D): ").strip().upper()
        if answer == item["answer"]:
            print("Correct!")
            score += 1
        else:
            print("Not quite. Correct answer:", item["answer"])

    print("\nFinal score:", score, "/", len(questions))


if __name__ == "__main__":
    main()
