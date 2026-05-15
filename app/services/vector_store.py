import chromadb
from sentence_transformers import SentenceTransformer
 
# Persistent ChromaDB
client = chromadb.PersistentClient(
    path="./chroma_db"
)
 
# Create collection
collection = client.get_or_create_collection(
    name="document_chatbot"
)
 
# Load embedding model
embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)
 
def store_embeddings(chunks):
 
    texts = []
 
    for chunk in chunks:
 
        if hasattr(chunk, "page_content"):
            texts.append(chunk.page_content)
 
        else:
            texts.append(chunk)
 
    embeddings = embedding_model.encode(texts)
 
    ids = [f"id_{i}" for i in range(len(texts))]
 
    collection.add(
        documents=texts,
        embeddings=embeddings.tolist(),
        ids=ids
    )
 
    return collection

def retrive_relevant_chunks(query):
    query_embedding=embedding_model.encode(query)
    results=collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=5
    )
    return results

 