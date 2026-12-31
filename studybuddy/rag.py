from pathlib import Path

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import get_retriever

rag_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "Answer only from the context below. Do not add your own knowledge, "
     "advice or examples. Keep the answer under 150 words. "
     "If the answer is not in the context, reply exactly: I don't know from these notes. "
     "Otherwise, end with 'Sources:' and list each page you used separately, "
     "with the real file name, exactly as written in the square brackets above that passage. Never write page ranges.\n\n"
     "Context:\n{context}"),
    ("human", "{question}"),
])

def source_label(doc):
    name = Path(str(doc.metadata.get("source", "unknown"))).name
    page = doc.metadata.get("page")
    # PDF loaders usually count pages from 0, so add 1
    page = page + 1 if isinstance(page, int) else "-"
    return f"{name} p.{page}"

def format_docs(docs):
    return "\n\n".join(f"[{source_label(d)}]\n{d.page_content}" for d in docs)

def clean(answer):
    if answer.strip().startswith(("I don't know", "I don’t know")):
        return "I don't know from these notes."
    return answer

answer_chain = rag_prompt | get_llm() | StrOutputParser() | clean

rag_chain = (
    {"docs": get_retriever(), "question": RunnablePassthrough()}
    | RunnablePassthrough.assign(context=lambda x: format_docs(x["docs"]))
    | RunnablePassthrough.assign(answer=answer_chain)
)

if __name__ == "__main__":
    result = rag_chain.invoke("What is a transformer?")
    print(result["answer"])
    print("\nRetrieved:", [source_label(d) for d in result["docs"]])
