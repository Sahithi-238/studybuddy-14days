from studybuddy.chains import make_flashcards, make_quiz

LETTERS = "ABCD"


def main():
    topic = input("Topic: ").strip()

    print("\n--- Flashcards ---")
    for n, card in enumerate(make_flashcards(topic).cards, 1):
        print(f"{n}. Q: {card.question}\n   A: {card.answer}")

    print("\n--- Quiz ---")
    questions = make_quiz(topic).questions
    score = 0
    for n, q in enumerate(questions, 1):
        # Explicit check the task asks for (Pydantic also enforces it)
        if not 0 <= q.correct_index <= 3:
            raise ValueError(f"Bad correct_index: {q.correct_index}")

        print(f"\nQ{n}. {q.question}")
        for letter, option in zip(LETTERS, q.options):
            print(f"  {letter}) {option}")

        choice = ""
        while choice not in list(LETTERS):
            choice = input("Your answer (A-D): ").strip().upper()

        if LETTERS.index(choice) == q.correct_index:
            score += 1
            print("Correct!")
        else:
            print(f"Wrong. Answer: {LETTERS[q.correct_index]}) {q.options[q.correct_index]}")

    print(f"\nScore: {score}/{len(questions)}")


if __name__ == "__main__":
    main()