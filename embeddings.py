# from sentence_transformers import SentenceTransformer
# model = SentenceTransformer("all-MiniLM-L6-V2")
# sentences= ["Hey Let's go", "Where you should start?", "Start from London"]
# embedding = model.encode(sentences);
# print(embedding.shape);

from langchain_huggingface import HuggingFaceEmbeddings
model_name = "sentence-transformers/all-MiniLM-L6-V2"
embedding = HuggingFaceEmbeddings(model_name = model_name) 
def get_embedding(text):
    vector = embedding.embed_query(text)
    return vector




