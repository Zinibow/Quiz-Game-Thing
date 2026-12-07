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
    print("questions are shuffled every round")
    print("type the number of your answer and hit enter\n")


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


def ask_replay():
    while True:
        ans = input("\nplay again? (y/n): ").strip().lower()
        if ans in ("y", "yes"):
            return True
        if ans in ("n", "no"):
            return False
        print("just type y or n")


def run_quiz():
    show_intro()

    deck = questions.copy()
    random.shuffle(deck)

    score = 0
    total = len(deck)

    for i, item in enumerate(deck, start=1):
        print(f"\nQ{i}/{total}: {item['q']}")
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

    pct = (score / total) * 100
    print(f"\nfinal score: {score}/{total} ({pct:.0f}%)")

    if score == total:
        print("all of them, clean run")
    elif score >= total / 2:
        print("not bad")
    else:
        print("rough one, try again")


def main():
    while True:
        run_quiz()
        if not ask_replay():
            print("alright, later")
            break


if __name__ == "__main__":
    main()