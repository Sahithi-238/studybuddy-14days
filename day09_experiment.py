"""Day 9: compare chunk sizes and check cosine similarity."""
from itertools import combinations
from pathlib import Path

from langchain_core.documents import Document

from studybuddy.kb import get_embeddings, split_docs

# Change these to match YOUR topic. T = topic, U = unrelated.
SENTENCES = {
    "T1": "Overfitting happens when a model memorises the training data.",
    "T2": "Regularisation helps a model generalise to unseen examples.",
    "T3": "Cross-validation estimates how well a model performs on new data.",
    "U1": "Simmer the dal until the lentils turn soft.",
    "U2": "Add cumin seeds to hot ghee for the tadka.",
    "U3": "Knead the dough and let it rest before making rotis.",
}


def load_docs(folder="data"):
    docs = []
    for path in sorted(Path(folder).rglob("*")):
        suffix = path.suffix.lower()
        if suffix in {".txt", ".md"}:
            text = path.read_text(encoding="utf-8", errors="ignore")
        elif suffix == ".pdf":
            from pypdf import PdfReader
            text = "\n".join(p.extract_text() or "" for p in PdfReader(path).pages)
        else:
            continue
        docs.append(Document(page_content=text, metadata={"source": str(path)}))
    return docs


def is_boundary(before, after):
    """True if the gap between two pieces of text is not inside a sentence."""
    left, right = before.rstrip(), after.lstrip()
    if not left or not right:
        return True
    gap = before[len(left):] + after[:len(after) - len(right)]
    ends = left.rstrip("\"')]\u201d\u2019").endswith((".", "?", "!"))
    return "\n\n" in gap or (bool(gap) and ends)


def count_cut(docs, chunks):
    originals = {d.metadata["source"]: d.page_content for d in docs}
    cut = 0
    for chunk in chunks:
        text = originals[chunk.metadata["source"]]
        start = chunk.metadata["start_index"]
        end = start + len(chunk.page_content)
        if not (is_boundary(text[:start], text[start:]) and is_boundary(text[:end], text[end:])):
            cut += 1
    return cut


def chunk_report(docs):
    print("| Chunk size | Chunks | Cut mid-sentence |\n|---|---|---|")
    for size in (300, 1000, 2000):
        chunks = split_docs(docs, chunk_size=size)
        print(f"| {size} | {len(chunks)} | {count_cut(docs, chunks)} |")


def similarity_report():
    names = list(SENTENCES)
    vectors = dict(zip(names, get_embeddings().embed_documents(list(SENTENCES.values()))))
    # vectors are normalised, so the dot product is the cosine similarity
    scores = {(a, b): sum(x * y for x, y in zip(vectors[a], vectors[b]))
              for a, b in combinations(names, 2)}

    print("\n| Pair | Type | Cosine |\n|---|---|---|")
    for (a, b), s in sorted(scores.items(), key=lambda kv: -kv[1]):
        kind = "related" if a[0] == b[0] else "unrelated"
        print(f"| {a}-{b} | {kind} | {s:.3f} |")

    related = {p: s for p, s in scores.items() if p[0][0] == p[1][0]}
    cross = {p: s for p, s in scores.items() if p not in related}
    low = min(related, key=related.get)
    high = max(cross, key=cross.get)
    print(f"\nWeakest related pair: {low} {related[low]:.3f}")
    print(f"Strongest unrelated pair: {high} {cross[high]:.3f}")
    print("All related pairs beat all unrelated pairs:", related[low] > cross[high])


if __name__ == "__main__":
    docs = load_docs()
    if not docs:
        raise SystemExit("No .txt, .md or .pdf files found in data/")
    chunk_report(docs)
    similarity_report()
