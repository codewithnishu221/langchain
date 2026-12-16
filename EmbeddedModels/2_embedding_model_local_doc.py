from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(model_name = "BAAI/bge-small-en-v1.5")
documents = ["Delhi is the capital of India",
             "Kolkata is the capital of West Bengal",
             "Paris is the capital of France"]
result = embeddings.embed_documents(documents)
print(str(result))