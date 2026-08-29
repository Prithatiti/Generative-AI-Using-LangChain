from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(
      model="gpt-4o-2024-08-06",
      temperature=1.5,
      max_completion_tokens=1000,
)

result = model.invoke(input="What is Pluto?")

print(result.content)