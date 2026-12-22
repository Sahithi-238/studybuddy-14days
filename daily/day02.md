# Day 2: First LLM call

## What I did
- Created a virtual environment and installed LangChain, langchain-groq and python-dotenv
- Added `get_llm()` in `studybuddy/llm.py`
- Asked one question with three system messages

## What I learned
- The system message changes the role and tone of the reply
- API keys stay in `.env`, which is never committed
- Model names get retired, so I used `openai/gpt-oss-120b`

## Observations
| Persona | What stood out |
|---|---|
| Patient teacher | Simple words, no jargon |
| Strict examiner | Technical and terse, ended with a question on bias |
| Cricket friend | Compared the LLM to a batsman and a coach |

**Temperature 0 (two runs):** Similar idea, but not identical: one used a star batsman, the other a cricket encyclopedia.

**Temperature 1 (two runs):** Batsman in one, coach in the other. Not much more varied than temperature 0 in this small test.