import faiss
import numpy as np

dimension = 384

index = faiss.IndexFlatL2(dimension)

def store_embedddings(vector) : 
    vectors = np.array(vector).astype('float32')
    index.add(vectors)


def serach_embeddings(query_vector, top_k=3):
    q_v = np.array(query_vector).astype('float32')
    distances, indices = index.search(q_v, top_k)
    return distances, indices