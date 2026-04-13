import os

from dotenv import load_dotenv
# from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.embeddings import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
# from langchain_community.embeddings import LiteLLEmbeddings
load_dotenv()


class Embedding:
    def get_vectorstore(self,text_chunks):
        # embedding = GoogleGenerativeAIEmbeddings( model="models/embedding-004")
        embedding = OpenAIEmbeddings()
        # embeddings = LiteLLEmbeddings(model=os.getenv("EMBEDDING_MODEL"))
        vectorstore = FAISS.from_texts(texts=text_chunks,embedding=embedding)
        return vectorstore