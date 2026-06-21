from sentence_transformers import SentenceTransformer
import faiss
import numpy as np


model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')

def embedding(chunks):
    embeddings = model.encode(chunks)
    embeddings = np.array(embeddings).astype('float32')
    dimension = model.get_embedding_dimension()
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)
    metadata = {i: chunk for i, chunk in enumerate(chunks)}
    return index, metadata

def search_query(query, index, metadata, k=3):
    query_embedded = model.encode([query])
    query_embedded = np.array(query_embedded).astype('float32')
    distances, indices = index.search(query_embedded, k)
    results = []
    for idx in indices[0]:
        if idx in metadata :
            results.append({
                "id":int(idx),
                "text":metadata[idx]
            }) 
    return results