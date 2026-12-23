import os
import time
from pathlib import Path

from llm import get_llm

MODELS = [
    ("Groq large", "groq", "openai/gpt-oss-120b"),
    ("Groq small", "groq", "openai/gpt-oss-20b"),
    ("Ollama local", "ollama", os.getenv("OLLAMA_MODEL", "llama3.2")),
]

PROMPTS = [
    "Explain recursion to a first-year student in under 100 words.",
    "A train travels 180 km in 2.5 hours. How far does it go in 4 hours at the same speed? Show the steps.",
    "Write 3 multiple-choice questions on photosynthesis, with an answer key.",
]

out = Path("daily/day03.md")
if out.exists():
    raise SystemExit(f"{out} already exists. Rename it first so your scores aren't overwritten.")

rows, answers = [], []
for label, provider, model in MODELS:
    llm = get_llm(provider=provider, model=model)
    if provider == "ollama":
        llm.invoke("Hi")  # load the model first, so load time isn't counted
    for i, prompt in enumerate(PROMPTS, 1):
        start = time.perf_counter()
        reply = llm.invoke(prompt).content
        secs = time.perf_counter() - start
        print(f"{label} | prompt {i} | {secs:.2f}s")
        rows.append(f"| {label} (`{model}`) | P{i} | {secs:.2f} |  |")
        answers.append(f"### {label}, P{i}\n\n{reply}\n")

out.parent.mkdir(exist_ok=True)
out.write_text(
    "# Day 3: Model comparison\n\n## Prompts\n\n"
    + "".join(f"- P{i}: {p}\n" for i, p in enumerate(PROMPTS, 1))
    + "\n## Results\n\n| Model | Prompt | Time (s) | Quality (1-5) |\n|---|---|---|---|\n"
    + "\n".join(rows)
    + "\n\n## My pick for StudyBuddy\n\n_Model and reason:_\n\n## Answers\n\n"
    + "\n".join(answers),
    encoding="utf-8",
)
print(f"Saved {out}")
