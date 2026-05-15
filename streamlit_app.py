import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
from app.services.file_loader import extract_text_from_pdf, extract_text_from_docx, extract_text_from_txt
import os
from app.services.chunking import get_text_chunks
from app.services.embeddings import generate_embeddings
from app.services.vector_store import store_embeddings
 
# Load env variables
load_dotenv()
 
# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
 
# Load Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")
 
# Streamlit UI
st.title("Gemini Conversational Chatbot")
uploaded_file=st.file_uploader("upload a file", type=["pdf", "docx", "txt"])

document_text = ""
 
if uploaded_file:
    


 
    file_name = uploaded_file.name
 
    if file_name.endswith(".pdf"):
        document_text = extract_text_from_pdf(uploaded_file)
 
    elif file_name.endswith(".docx"):
        document_text = extract_text_from_docx(uploaded_file)
 
    elif file_name.endswith(".txt"):
        document_text = extract_text_from_txt(uploaded_file)
 
    st.success("File uploaded successfully!")
 
    st.subheader("Extracted Text Preview")
 
    st.text_area(
        "Document Content",
        document_text[:3000],
        height=300
    )

    chunks=get_text_chunks(document_text)
    st.subheader("Generated Chunks")
    for i ,chunk in enumerate(chunks):
        st.write(f"chunk {i+1}: {chunk}")
        st.info(chunk)

    embeddings=generate_embeddings(chunks)
    st.subheader("Generated Embeddings")
    st.write(f"Total chunks: {len(chunks)}")
    st.write(f"Embedding dimensionality: {embeddings.shape}")

    collection=store_embeddings(chunks)
    st.subheader("Vector Store")
    st.write(f"Collection size: {collection.count()}")
 
# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []
 
# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
 
# User input
user_input = st.chat_input("Ask something...")
 
if user_input:
 
    # Show user message
    st.chat_message("user").markdown(user_input)
 
    # Store user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )
 
    # Generate response
    response = model.generate_content(user_input)
 
    bot_response = response.text
 
    # Show bot response
    with st.chat_message("assistant"):
        st.markdown(bot_response)
 
    # Store bot response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": bot_response
        }
    )
 