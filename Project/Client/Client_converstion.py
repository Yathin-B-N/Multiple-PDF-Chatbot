from langchain_google_genai import ChatGoogleGenerativeAI

from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

from langchain_core.runnables import RunnableLambda

from langchain_core.output_parsers import StrOutputParser


class Client_converstion:

    def get_converstaion(self, vectorstore):

        llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0.3
        )


        retriever = vectorstore.as_retriever(
            search_kwargs={
                "k": 4
            }
        )


        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    """
                    You are a helpful assistant.

                    Answer using the context.

                    Context:
                    {context}

                    If the answer is not in the context,
                    say you don't know.
                    """
                ),

                MessagesPlaceholder(
                    variable_name="chat_history"
                ),

                (
                    "human",
                    "{input}"
                )
            ]
        )


        def create_prompt(data):

            question = data["input"]


            docs = retriever.invoke(
                question
            )


            context = "\n\n".join(
                doc.page_content
                for doc in docs
            )


            return {
                "context": context,
                "input": question,
                "chat_history": data["chat_history"]
            }



        chain = (
            RunnableLambda(create_prompt)
            | prompt
            | llm
            | StrOutputParser()
        )


        return chain