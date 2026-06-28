import streamlit as st

from langchain_core.messages import (
    HumanMessage,
    AIMessage
)

from Project.Extract_rawdata.Extract_data import ExtractRawData
from Project.Chunking_and_Embedding.Chunking import Chunking
from Project.Chunking_and_Embedding.embedding import Embedding

from Project.Client.Client_converstion import Client_converstion

from htmltemplates import css



class UserInterface:


    def UI_main_window(self):

        st.set_page_config(
            page_title="Chat with PDF",
            page_icon="📚"
        )


        st.write(
            css,
            unsafe_allow_html=True
        )


        st.title("Chat with multiple PDF's 📚")


        # session state

        if "conversation" not in st.session_state:
            st.session_state.conversation = None


        if "chat_history" not in st.session_state:
            st.session_state.chat_history = []


        if "question" not in st.session_state:
            st.session_state.question = ""



        # -------------------------
        # Chat display
        # -------------------------

        for message in st.session_state.chat_history:


            if isinstance(message, HumanMessage):

                st.markdown(
                    f"""
                    <div class="user-msg">
                        {message.content}
                    </div>
                    """,
                    unsafe_allow_html=True
                )


            elif isinstance(message, AIMessage):

                st.markdown(
                    f"""
                    <div class="bot-msg">
                        {message.content}
                    </div>
                    """,
                    unsafe_allow_html=True
                )



        # space for bottom bar

        st.markdown(
            "<br><br><br><br><br>",
            unsafe_allow_html=True
        )



        # -------------------------
        # Bottom input
        # -------------------------

        st.markdown(
            """
            <style>

            .bottom-bar {

                position: fixed;
                bottom: 0;
                left: 0;
                right: 0;

                background:#0e1117;

                padding:12px;

                z-index:999;

            }

            </style>
            """,
            unsafe_allow_html=True
        )


        with st.container():


            col1, col2 = st.columns(
                [8,1]
            )


            with col1:

                user_question = st.text_input(
                    "",
                    placeholder="Ask something about your PDF...",
                    label_visibility="collapsed",
                    key="question"
                )


            with col2:

                send = st.button(
                    "➤"
                )



        # -------------------------
        # Send message
        # -------------------------

        if user_question and send:


            if st.session_state.conversation is None:

                st.warning(
                    "Please upload and process a PDF first"
                )


            else:


                answer = (
                    st.session_state.conversation.invoke(
                        {
                            "input": user_question,
                            "chat_history":
                                st.session_state.chat_history
                        }
                    )
                )


                # store user message

                st.session_state.chat_history.append(
                    HumanMessage(
                        content=user_question
                    )
                )


                # store bot message

                st.session_state.chat_history.append(
                    AIMessage(
                        content=answer
                    )
                )


                # clear textbox

                st.session_state.question = ""


                st.rerun()



        # -------------------------
        # Sidebar
        # -------------------------

        with st.sidebar:


            st.subheader(
                "Your Document"
            )


            pdf_docs = st.file_uploader(
                "Upload PDF files",
                accept_multiple_files=True
            )



            if st.button("Process"):


                if not pdf_docs:

                    st.warning(
                        "Upload PDF first"
                    )


                else:


                    with st.spinner(
                        "Processing..."
                    ):


                        extractor = ExtractRawData()


                        raw_text = (
                            extractor.get_pdf_text(
                                pdf_docs
                            )
                        )


                        chunker = Chunking()


                        chunks = (
                            chunker.get_text_chunks(
                                raw_text
                            )
                        )


                        embedding = Embedding()


                        vector_store = (
                            embedding.get_vectorstore(
                                chunks
                            )
                        )


                        client = Client_converstion()


                        st.session_state.conversation = (
                            client.get_converstaion(
                                vector_store
                            )
                        )


                        st.session_state.chat_history = []


                        st.success(
                            "PDF ready!"
                        )



            if st.button("Clear Chat"):

                st.session_state.chat_history = []

                st.session_state.question = ""

                st.rerun()