# Day 09: Chunking and embeddings

| Chunk size | Chunks | Cut mid-sentence |
|---|---|---|
| 300 | 207 | 176 |
| 1000 | 66 | 54 |
| 2000 | 36 | 25 |

## My choice: 1000 characters (150 overlap)
300 gives small pieces that are likely to lose context. 2000 cuts fewer sentences,
but can exceed the 256-token limit of all-MiniLM-L6-v2. 1000 is my compromise.
Many cuts remain, probably due to PDF line breaks, so cleaning the text is a next step.

## Similarity check
All related pairs (0.247 to 0.361) scored higher than all unrelated pairs (0.014 to 0.110).

Surprising pair: T2-T3 scored only 0.285, although both are about performing well on new data.
