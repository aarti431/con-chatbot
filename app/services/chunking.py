from langchain.text_splitter import RecursiveCharacterTextSplitter   
def get_text_chunks(text):
    text_Spliter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=100)
    chunks=text_Spliter.create_documents([text])
    return chunks