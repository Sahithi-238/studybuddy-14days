# Day 6: Chat history and trimming

## What I built
`studybuddy/chat.py`: a terminal chat loop, a `chat(history, user_text)` function,
and a rule that keeps the system message plus the last 4 messages.

## Results
| Run | Other exchanges before asking | Remembered name? | Remembered date? |
|---|---|---|---|
| Full history | 2 | Only after a hint | Only after a hint |
| Trimmed (last 4) | 2 | No | No |

## What I saw
- Full history: it first said it didn't have my details. When I asked it to
  look at my first message, it gave both correctly.
- Trimmed: after two other exchanges, my first message was no longer sent,
  so it could not know my exam date. My name appeared only in a code example.

## What I learned
The model does not remember earlier calls. It only sees what I send each time.
Sending the history also doesn't guarantee the model will use it.
