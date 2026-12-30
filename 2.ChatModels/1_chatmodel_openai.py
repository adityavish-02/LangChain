# This is traditional method and almost all llms models have been depreciated now.

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

# model= ChatOpenAI(model="gpt-6-luna")

# Temperature controls the randomness and creativity of an LLM's output.
# Lower values (0.0–0.3) produce more predictable and consistent responses.
# Higher values (0.7–1.5) produce more creative, diverse, and random responses.

model= ChatOpenAI(model= "gpt-6-luna", reasoning_effort="none", temperature=0)

result= model.invoke("give a joke")

print(result.content)
