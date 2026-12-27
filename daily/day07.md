# Day 7: StudyBuddy v0.1

## What I built
- `app.py`: a Streamlit app for StudyBuddy
- Chat using my persona and history
- Sidebar with a topic box, level dropdown, Explain and Flashcards

## What broke
The first `app.py` used names that didn't match my project.
I fixed the imports and passed both `topic` and `level` to `study_chain`.

## What I learned
- Streamlit reruns the script on every interaction
- `st.session_state` keeps data between reruns

## Run
`streamlit run app.py`