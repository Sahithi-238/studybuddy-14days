"""Same question, three system messages, then one persona at two temperatures."""
from studybuddy.llm import get_llm

QUESTION = "Explain what an LLM is in 3 short lines."

PERSONAS = {
    "Patient teacher": "You are a patient teacher for absolute beginners.",
    "Strict examiner": "You are a strict examiner. Be terse, demand precision, "
                       "and end with a tough follow-up question.",
    "Cricket friend": "You are a friendly buddy who explains everything "
                      "with cricket examples.",
}


def ask(system: str, temperature: float) -> str:
    llm = get_llm(temperature=temperature)
    return llm.invoke([("system", system), ("human", QUESTION)]).content


for name, system in PERSONAS.items():
    print(f"\n=== {name} ===\n{ask(system, 0.3)}")

# Two runs per temperature, so you can see how much the answers vary
for temperature in (0, 1):
    for run in (1, 2):
        print(f"\n=== Cricket friend, temperature {temperature}, run {run} ===")
        print(ask(PERSONAS["Cricket friend"], temperature))