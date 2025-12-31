from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS

def build_index(chunks):
    embeddings = OpenAIEmbeddings()
    return FAISS.from_texts(chunks, embeddings)
