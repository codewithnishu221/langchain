#same as video tutorials
from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name = 'sentence-transformers/all-MiniLM-L6-v2')

test = "Delhi is the captial of India"
vector = embedding.embed_query(test)
print(str(vector))