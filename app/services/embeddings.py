from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

def generate_embeddings(chunks):
    texts=[]
    for chunk in chunks:
        if hasattr(chunk, 'page_content'):
            texts.append(chunk.page_content)
        else:
            texts.append(chunk)
            
    embeddings=embedding_model.encode(texts)
    return embeddings