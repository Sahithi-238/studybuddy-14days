from studybuddy.rag import rag_chain, source_label

questions = [
    # 5 your notes should answer
    "What sections should a resume include?",
    "How should I write bullet points on a resume?",
    "What is career and self-development according to NACE?",
    "How can I prepare for a technical interview?",
    "How can a computer science student find internships?",
    # 2 your notes should NOT answer
    "What is a transformer?",
    "How do I make biryani?",
]

for i, q in enumerate(questions, 1):
    result = rag_chain.invoke(q)
    print(f"\n--- Q{i}: {q}")
    print(result["answer"])
    print("Retrieved:", [source_label(d) for d in result["docs"]])
