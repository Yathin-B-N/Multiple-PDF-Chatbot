from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain.embeddings import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from openai import embeddings


class Embedding:
    def get_vectorstore(self,text_chunks):
        # embedding = GoogleGenerativeAIEmbeddings( model="models/embedding-004")
        embedding = OpenAIEmbeddings()
        vectorstore = FAISS.from_texts(texts=text_chunks,embedding=embedding)
        return vectorstore