# Day 11: RAG Chatbot With Sources (StudyBuddy v0.2)

## What I learned
- RAG is Retrieve, Augment, Generate: an open-book exam for the LLM
- Grounding the prompt tells the model to answer only from my notes
- Showing file and page lets the learner verify the answer
- The retriever returns chunks even for unrelated questions, so the prompt must allow "I don't know"

## What I built
- studybuddy/rag.py with rag_chain
- "Ask my notes" mode in the app, with sources in an expander

## Testing
- 5 answerable questions: all answered with file and page
- 2 unanswerable questions: both got "I don't know from these notes"

## What I fixed
- The model wrote a page range and a "[file p.1]" placeholder, so I made the prompt stricter
