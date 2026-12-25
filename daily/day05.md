# Day 5: Structured Output

## What I built
- Pydantic models: Flashcard, FlashcardSet, QuizQuestion, Quiz
- make_flashcards(topic) and make_quiz(topic) in chains.py
- A terminal quiz that keeps score (run_quiz.py)

## What I learned
A schema checks the shape of the output, not whether the facts are true.

## What the model got wrong or unclear
Q3 asked which join combines rows based on a related column.
INNER JOIN is the best option, but LEFT JOIN and WHERE-based joins
can also do this, so the question was loosely worded.