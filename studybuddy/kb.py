"""Knowledge base helpers for StudyBuddy."""
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

CHUNK_SIZE = 1000  # characters
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def split_docs(docs, chunk_size=CHUNK_SIZE, chunk_overlap=None):
    """Split LangChain Documents into overlapping chunks."""
    if chunk_overlap is None:
        chunk_overlap = chunk_size * 15 // 100
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", "? ", "! ", " ", ""],
        keep_separator="end",
        add_start_index=True,
    )
    return splitter.split_documents(docs)


def get_embeddings():
    """Free local embedding model that returns unit-length vectors."""
    return HuggingFaceEmbeddings(
        model_name=EMBED_MODEL,
        encode_kwargs={"normalize_embeddings": True},
    )
