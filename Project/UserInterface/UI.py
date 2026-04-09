import streamlit as st

class UserInterface:
    def UI_main_window(self):
        st.set_page_config(page_title="Chat with multiple PDF's" , page_icon=":books:")

        st.header("CHat with multiple PDF's :books:")

        st.text_input("Ask a Question about you document")
        with st.sidebar:
            st.subheader("Your document")
            st.file_uploader("Upload your PDF and click on Process")
            st.button("Process")
