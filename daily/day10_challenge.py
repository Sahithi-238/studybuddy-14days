from studybuddy.kb import get_retriever

QUESTIONS = [
    "How should I structure my reply when asked about a past experience?",
    "Where do I mention clubs and volunteer work on a CV?",
    "Which strong words can I use to start my bullet points?",
    "What should I list to show my technical abilities?",
    "How can I get ready before meeting a hiring manager?",
]

retriever = get_retriever(k=4)

for question in QUESTIONS:
    print(f"\n=== {question} ===")
    for doc in retriever.invoke(question):
        page = doc.metadata.get("page")
        page = page + 1 if isinstance(page, int) else "n/a"
        text = " ".join(doc.page_content.split())[:200]
        print(f"{doc.metadata.get('source')} | page {page} | {text}")

