from langchain_text_splitters import CharacterTextSplitter

class Chunking:
    def get_text_chunks(self,raw_text):
        text_chunks = CharacterTextSplitter(separator="\n",chunk_size=1000,chunk_overlap=200,length_function=len)
        chunks = text_chunks.split_text(raw_text)
        return chunks



