from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embedding = HuggingFaceEmbeddings(model_name = 'sentence-transformers/all-MiniLM-L6-v2')
document = ["Virat Kohli is Indian Cricketer and famous for his aggressive batting and unmatched chasing ability.", "Jasprit Bumrah is known for his lethal yorkers and unorthodox bowling action.", "Rohit Sharma is admired for his effortless timing and ability to hit massive sixes.","MS Dhoni is celebrated for his calm captaincy and lightning-fast wicketkeeping." ]
query = 'tell me about Bumrah'

doc_embeddings = embedding.embed_documents(document)
query_embedding = embedding.embed_query(query)
scores = cosine_similarity([query_embedding], doc_embeddings)[0]
index, score = sorted(list(enumerate(scores)), key=lambda x:x[1])[-1]
print(document[index])
print("Similarity score is:", score)