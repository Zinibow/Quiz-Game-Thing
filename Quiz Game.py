import random


questions = [
    {
        "q": "what linux command shows hidden files too?",
        "options": ["ls -l", "ls -a", "pwd", "cd .."],
        "ans": "ls -a",
    },
    {
        "q": "which http status code means not found?",
        "options": ["200", "301", "404", "500"],
        "ans": "404",
    },
    {
        "q": "what port is https usually on?",
        "options": ["21", "22", "80", "443"],
        "ans": "443",
    },
    {
        "q": "which structure is LIFO?",
        "options": ["queue", "stack", "list", "set"],
        "ans": "stack",
    },
]


def show_intro():
    print("\n=== CLI Quiz Game ===")
    print("type the number of your answer and hit enter")
    print("let's see how you do\n")


def run_quiz():
    show_intro()
    score = 0

    for i, item in enumerate(questions, start=1):
        print(f"\nQ{i}: {item['q']}")
        for idx, opt in enumerate(item["options"], start=1):
            print(f"  {idx}) {opt}")

        pick = int(input("your pick: "))
        chosen = item["options"][pick - 1]

        if chosen == item["ans"]:
            score += 1
            print("nice, got it")
        else:
            print(f"nah, it was {item['ans']}")

    print(f"\nfinal score: {score}/{len(questions)}")


if __name__ == "__main__":
    run_quiz()