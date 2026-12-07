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
    print("bad inputs won't crash it, it just asks again\n")


def get_choice(num_options):
    while True:
        raw = input(f"pick 1-{num_options}: ").strip()

        if raw == "":
            print("empty input, try again")
            continue

        if not raw.isdigit():
            print("needs to be a number")
            continue

        choice = int(raw)
        if choice < 1 or choice > num_options:
            print(f"pick between 1 and {num_options}")
            continue

        return choice


def run_quiz():
    show_intro()
    score = 0

    for i, item in enumerate(questions, start=1):
        print(f"\nQ{i}: {item['q']}")
        opts = item["options"]
        for idx, opt in enumerate(opts, start=1):
            print(f"  {idx}) {opt}")

        pick = get_choice(len(opts))
        chosen = opts[pick - 1]

        if chosen == item["ans"]:
            score += 1
            print("nice, got it")
        else:
            print(f"nah, it was {item['ans']}")

    print(f"\nfinal score: {score}/{len(questions)}")


if __name__ == "__main__":
    run_quiz()