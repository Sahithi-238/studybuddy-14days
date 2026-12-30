"""Knowledge base helpers for StudyBuddy."""
from langchain_chroma import Chroma
from studybuddy.loaders import load_all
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

def build_index(data_dir="data"):
    """Open the Chroma store and index the documents only if it is empty."""
    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory="./chroma_db",
    )
    if not store.get(limit=1)["ids"]:
        chunks = split_docs(load_all(data_dir))
        store.add_documents(chunks)
        print(f"Indexed {len(chunks)} chunks")
    return store


def get_retriever(k=4, search_type="similarity"):
    """search_type is 'similarity' or 'mmr'."""
    return build_index().as_retriever(
        search_type=search_type, search_kwargs={"k": k}
    )
