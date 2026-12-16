from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model ='openrouter/free', base_url='https://openrouter.ai/api/v1', temperature=1.2, max_completion_tokens=80)
result = model.invoke("Write a funny joke on relative talks for their family youngster?")
print(result.content)