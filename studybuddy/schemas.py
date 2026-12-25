from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str = Field(description="Front of the card")
    answer: str = Field(description="Back of the card, short and factual")


class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard] = Field(min_length=5, max_length=5)


class QuizQuestion(BaseModel):
    question: str
    options: list[str] = Field(min_length=4, max_length=4)
    correct_index: int = Field(ge=0, le=3, description="0-based index of the correct option")


class Quiz(BaseModel):
    topic: str
    questions: list[QuizQuestion] = Field(min_length=3, max_length=3)