"""StudyBuddy chains (Day 4 and Day 5)."""
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, Quiz

model = get_llm(temperature=0)
parser = StrOutputParser()

explain_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are StudyBuddy, a patient and accurate tutor. "
     "The learner's level is {level}. Write ONE explanation for that "
     "level only, with no sections for other levels.\n"
     "Style guide (follow only the line for {level}):\n"
     "- school: simple words and one everyday example\n"
     "- college: correct terms, how it works, and one worked example\n"
     "- professional: concise, with trade-offs and real-world pitfalls\n"
     "Stay under 200 words. Check every definition and calculation "
     "before answering. Keep examples small and easy to verify."),
    ("human", "Topic: {topic}"),
])

revise_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are StudyBuddy. Turn the explanation into exactly three short "
     "revision points for a {level} learner. Use only facts from the "
     "explanation. Return a numbered list and nothing else."),
    ("human", "{explanation}"),
])

# Input: {"topic": ..., "level": ...}  Output: str
explain_chain = explain_prompt | model | parser

# Output: dict with topic, level, explanation, revision_points
study_chain = (
    RunnablePassthrough.assign(explanation=explain_chain)
    .assign(revision_points=revise_prompt | model | parser)
)

# Day 5: structured output
flashcard_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are StudyBuddy, an accurate tutor. Use only facts you are sure of."),
    ("human", "Make exactly 5 flashcards. Topic: {topic}"),
])

quiz_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are StudyBuddy, an accurate tutor. Use only facts you are sure of."),
    ("human",
     "Make exactly 3 multiple-choice questions, each with 4 different options "
     "and one correct answer. correct_index starts at 0. Topic: {topic}"),
])


def make_flashcards(topic: str) -> FlashcardSet:
    chain = flashcard_prompt | model.with_structured_output(FlashcardSet, method="json_schema")
    return chain.invoke({"topic": topic})


def make_quiz(topic: str) -> Quiz:
    chain = quiz_prompt | model.with_structured_output(Quiz, method="json_schema")
    return chain.invoke({"topic": topic})


if __name__ == "__main__":
    topics = ["SQL joins", "Database normalization", "p-value"]
    inputs = [{"topic": t, "level": "college"} for t in topics]

    for result in study_chain.batch(inputs, config={"max_concurrency": 2}):
        print(f"\n=== {result['topic']} ({result['level']}) ===")
        print(result["explanation"])
        print("\nRevision points:")
        print(result["revision_points"])