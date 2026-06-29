QUESTIONS = [
    {
        "question": "What is the capital of India?",
        "options": ["A. Mumbai", "B. New Delhi", "C. Kolkata", "D. Chennai"],
        "answer": "B",
    },
    {
        "question": "Which keyword defines a function in Python?",
        "options": ["A. func", "B. define", "C. def", "D. function"],
        "answer": "C",
    },
    {
        "question": "What data type is True?",
        "options": ["A. int", "B. str", "C. bool", "D. list"],
        "answer": "C",
    },
]


def main():
    score = 0
    print("Python Quiz Game")

    for index, item in enumerate(QUESTIONS, start=1):
        print(f"\nQuestion {index}: {item['question']}")
        for option in item["options"]:
            print(option)

        answer = input("Your answer: ").upper().strip()
        if answer == item["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong. Correct answer: {item['answer']}")

    print(f"\nFinal score: {score}/{len(QUESTIONS)}")


if __name__ == "__main__":
    main()
