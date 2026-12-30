# This is traditional method and almost all llms models have been depreciated now.

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model= ChatOpenAI(model="gpt-6-luna")

result= model.invoke("What is the capital of India?")

print(result.content)
