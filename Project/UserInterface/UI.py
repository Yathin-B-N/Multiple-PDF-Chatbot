import streamlit as st
from openai import vector_stores

from Project.Extract_rawdata.Extract_data import ExtractRawData
from Project.Chunking_and_Embedding.Chunking import Chunking
from Project.Chunking_and_Embedding.embedding import Embedding

class UserInterface:
    def UI_main_window(self):
        st.set_page_config(page_title="Chat with multiple PDF's" , page_icon=":books:")

        st.header("Chat with multiple PDF's :books:")

        st.text_input("Ask a Question about you document")
        raw_text,text  = "",""
        with st.sidebar:
            st.subheader("Your document")
            pdf_docs = st.file_uploader("Upload your PDF and click on Process",accept_multiple_files=True)
            if st.button("Process"):
                if pdf_docs == None:
                    st.warning("Please upload at least one PDF")
                else:
                    with st.spinner("Processing..."):
                        ex = ExtractRawData()
                        raw_text = ex.get_pdf_text(pdf_docs)
                        ch = Chunking()
                        text = ch.get_text_chunks(raw_text)
                        emd = Embedding()
                        vector_store = emd.get_vectorstore(text)
                        if vector_store != None:
                            st.success("Processing complete")

        st.text_area("The pdf text", value=text, height=200)





