from studybuddy.kb import get_retriever

QUESTIONS = [
    "Which strong words can I use to start my bullet points?",
    "How can I get ready before meeting a hiring manager?",
]

tests = {
    "similarity k=2": get_retriever(k=2),
    "similarity k=6": get_retriever(k=6),
    "MMR k=6": get_retriever(k=6, search_type="mmr"),
}

for question in QUESTIONS:
    print(f"\n=== {question} ===")
    for name, retriever in tests.items():
        print(f"--- {name} ---")
        for doc in retriever.invoke(question):
            page = doc.metadata.get("page")
            page = page + 1 if isinstance(page, int) else "n/a"
            text = " ".join(doc.page_content.split())[:80]
            print(f"{doc.metadata.get('source')} | page {page} | {text}")
