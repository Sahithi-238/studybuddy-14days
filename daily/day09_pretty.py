from itertools import combinations
from rich.console import Console
from rich.table import Table
from day09_experiment import SENTENCES, load_docs, count_cut
from studybuddy.kb import split_docs, get_embeddings

console = Console()
docs = load_docs()

t = Table("Chunk Size", "Overlap", "Total Chunks", "Cut Mid-sentence", title="Chunking Results")
for size in (300, 1000, 2000):
    chunks = split_docs(docs, chunk_size=size)
    t.add_row(str(size), str(size * 15 // 100), str(len(chunks)), str(count_cut(docs, chunks)))
console.print(t)

names = list(SENTENCES)
vectors = dict(zip(names, get_embeddings().embed_documents(list(SENTENCES.values()))))

s = Table("Sentence 1", "Sentence 2", "Similarity", "Group", title="Cosine Similarity")
for a, b in combinations(names, 2):
    score = sum(x * y for x, y in zip(vectors[a], vectors[b]))
    group = "[green]Related[/]" if a[0] == b[0] else "[red]Unrelated[/]"
    s.add_row(SENTENCES[a], SENTENCES[b], f"{score:.3f}", group)
console.print(s)
