import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()
class Embedding:
    def get_vectorstore(self, text_chunks):
        embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-2")

        vectorstore = FAISS.from_texts(
                texts=text_chunks,
                embedding=embeddings
            )

        return vectorstore

    




# import google.generativeai as genai
# import os
# class Embedding:# Configure your API key
#     def get_vectorstore(self,text):
#         genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

#         # List all models
#         for m in genai.list_models():
#             # Check if the model supports embedding content
#             if 'embedContent' in m.supported_generation_methods:
#                 print(m.name)