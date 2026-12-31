import time
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader
from studybuddy.chains import stuff_chain, summarise_chain

pdf = PyPDFLoader("data/Resume_Writing_Guide.pdf").load()
web = WebBaseLoader("https://en.wikipedia.org/wiki/R%C3%A9sum%C3%A9").load()
text = TextLoader("data/career_notes.txt", encoding="utf-8-sig").load()

for name, docs in [("PDF", pdf), ("Web", web), ("Text", text)]:
    print(f"\n{name}: {len(docs)} document(s)")
    for d in docs:
        print("  ", d.metadata)

report = "# Day 08: stuff vs map-reduce\n"
for title, chain, docs in [("Web, stuff", stuff_chain, web),
                           ("PDF, map-reduce", summarise_chain, pdf)]:
    start = time.perf_counter()
    summary = chain.invoke(docs)
    report += f"\n## {title} ({time.perf_counter() - start:.1f} s)\n\n{summary}\n"

report += "\n## Comparison\n- More complete:\n- Faster:\n- Why:\n"
Path("daily/day08.md").write_text(report, encoding="utf-8")
print("\nSaved daily/day08.md")
