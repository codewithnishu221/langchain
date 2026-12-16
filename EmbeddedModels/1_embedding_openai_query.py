#this class is only for sample becaue we donot have openai api key that is not free
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model='text-emebedding-3-large', dimensions=32)

result = embedding.embed_query("Delhi is the captial of India")

print(str(result))
