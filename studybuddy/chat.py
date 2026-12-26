"""StudyBuddy chat: the model has no memory, so we send the history every time."""
import sys

from studybuddy.llm import get_llm

SYSTEM_PROMPT = (
    "You are StudyBuddy, a friendly study partner. "
    "Encourage the learner and explain things simply. "
    "Whenever you explain something, end with one short question that "
    "checks the learner's understanding. "
    "If you don't know something about the learner, say so. Never guess."
)

KEEP_LAST = 4  # past messages kept, besides the system message


def trim(history, keep=KEEP_LAST):
    """Return the system message plus the last `keep` messages (None = keep all)."""
    system, rest = history[:1], history[1:]
    if keep is not None:
        rest = rest[-keep:] if keep > 0 else []
    return system + rest


def ask_model(messages):
    """Send messages to StudyBuddy's chat model and return the reply text."""
    return get_llm().invoke(messages).content


def chat(history, user_text, keep=KEEP_LAST):
    """Return (reply, updated_history). The input list is not modified."""
    history = history or [{"role": "system", "content": SYSTEM_PROMPT}]
    user_message = {"role": "user", "content": user_text}
    reply = ask_model(trim(history, keep) + [user_message])
    updated = history + [user_message, {"role": "assistant", "content": reply}]
    return reply, trim(updated, keep)


def main():
    keep = None if "--full" in sys.argv else KEEP_LAST
    mode = "full history" if keep is None else f"last {keep} messages"
    print(f"StudyBuddy ({mode}). Type 'quit' to exit.")
    history = []
    while True:
        user_text = input("\nYou: ").strip()
        if user_text.lower() in {"quit", "exit"}:
            break
        if not user_text:
            continue
        reply, history = chat(history, user_text, keep)
        print(f"\nStudyBuddy: {reply}")
        print(f"[messages stored, excluding system: {len(history) - 1}]")


if __name__ == "__main__":
    main()
