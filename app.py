import streamlit as st

from studybuddy.chains import make_flashcards, study_chain
from studybuddy.chat import chat

st.set_page_config(page_title="StudyBuddy", page_icon="📚")

st.markdown("""<style>
.block-container {max-width: 760px; padding-top: 3rem;}
h1 {text-align: center; font-weight: 500;}
[data-testid="stChatMessage"] {border-radius: 18px; padding: 1rem;}
[data-testid="stChatInput"] > div {border-radius: 24px; background: white;
    box-shadow: 0 4px 18px rgba(0,0,0,0.08);}
.stButton button {border-radius: 12px; width: 100%;}
[data-testid="stExpander"], [data-testid="stAlert"] > div {border-radius: 14px;}
.stAppDeployButton {display: none;}
</style>""", unsafe_allow_html=True)

st.title("📚 StudyBuddy")

# Streamlit reruns the script on every click, so keep data in session_state
st.session_state.setdefault("history", [])    # sent to the model (trimmed by chat)
st.session_state.setdefault("messages", [])   # everything shown on screen
st.session_state.setdefault("study", None)
st.session_state.setdefault("cards", [])

st.sidebar.title("\U0001F4DA StudyBuddy")
st.sidebar.caption("Your notes, explained with sources.")
st.sidebar.divider()
icons = {"Study tools": "\U0001F6E0\uFE0F", "Ask my notes": "\U0001F50D"}
mode = st.sidebar.radio("Choose a mode", list(icons), format_func=lambda m: f"{icons[m]}  {m}")
st.sidebar.divider()

if mode == "Ask my notes":
    from studybuddy.rag import rag_chain, source_label

    st.subheader("Ask my notes")
    if question := st.chat_input("Ask a question about your notes"):
        st.session_state.notes = None
        try:
            with st.spinner("Searching your notes..."):
                st.session_state.notes = rag_chain.invoke(question)
        except Exception as e:
            st.error(f"Could not answer: {e}")

    if result := st.session_state.get("notes"):
        st.chat_message("user").markdown(result["question"])
        with st.chat_message("assistant"):
            answer = result["answer"].split("Sources:")[0].strip()
            st.markdown(answer)
            if not answer.startswith("I don't know"):
                labels = list(dict.fromkeys(source_label(d) for d in result["docs"]))
                cited = [l for l in labels if l in result["answer"]] or labels
                for label in cited:
                    name, page = label.rsplit(" p.", 1)
                    st.info(f"\U0001F4C4 **Page {page}**  \u00b7  {name}")
                with st.expander("See the text from my notes"):
                    for doc in result["docs"]:
                        if source_label(doc) in cited:
                            st.caption(source_label(doc))
                            st.text(doc.page_content)
    st.stop()

with st.sidebar:
    st.header("Study tools")
    topic = st.text_input("Topic", placeholder="e.g. SQL joins").strip()
    level = st.selectbox("Level", ["school", "college", "professional"], index=1)
    explain_clicked = st.button("Explain")
    cards_clicked = st.button("Flashcards")

if (explain_clicked or cards_clicked) and not topic:
    st.sidebar.warning("Type a topic first.")
elif explain_clicked:
    try:
        with st.spinner("Explaining..."):
            st.session_state.study = study_chain.invoke({"topic": topic, "level": level})
    except Exception as e:
        st.error(f"Could not explain: {e}")
elif cards_clicked:
    try:
        with st.spinner("Making flashcards..."):
            st.session_state.cards = make_flashcards(topic).cards
    except Exception as e:
        st.error(f"Could not make flashcards: {e}")

if st.session_state.study:
    study = st.session_state.study
    st.subheader(f"Explanation: {study['topic']}")
    st.markdown(study["explanation"])
    st.markdown("**Revision points**")
    st.markdown(study["revision_points"])

if st.session_state.cards:
    st.subheader("Flashcards")
    for i, card in enumerate(st.session_state.cards, 1):
        with st.expander(f"{i}. {card.question}"):
            st.write(card.answer)
if not (st.session_state.study or st.session_state.cards or st.session_state.messages):
    st.info(
        "👋 Hi, I'm StudyBuddy!\n\n"
        "- Enter a topic in the sidebar and click **Explain** or **Flashcards**.\n"
        "- Or ask me a question in the chat box below."
    )
st.subheader("Chat")
for message in st.session_state.messages:
    st.chat_message(message["role"]).markdown(message["content"])

if prompt := st.chat_input("Ask StudyBuddy"):
    st.chat_message("user").markdown(prompt)
    try:
        with st.spinner("Thinking..."):
            reply, st.session_state.history = chat(st.session_state.history, prompt)
        st.chat_message("assistant").markdown(reply)
        st.session_state.messages += [
            {"role": "user", "content": prompt},
            {"role": "assistant", "content": reply},
        ]
    except Exception as e:
        st.error(f"Chat failed: {e}")


# Day 8: summarise notes
from studybuddy.chains import summarise_chain
from studybuddy.loaders import load_all

with st.sidebar:
    summarise_clicked = st.button("Summarise my notes")

if summarise_clicked:
    try:
        with st.spinner("Summarising... this can take a few minutes"):
            st.session_state.summary = summarise_chain.invoke(load_all("data"))
    except Exception as e:
        st.error(f"Could not summarise: {e}")

if st.session_state.get("summary"):
    st.subheader("Summary of my notes")
    st.markdown(st.session_state.summary)
