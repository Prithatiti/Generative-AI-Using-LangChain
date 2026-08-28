from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-4", temperature=1.5)
# model = ChatOpenAI(model="gpt-4", temperature=0)

result = model.invoke(input="Write a 5 line poem on cricket")

<<<<<<< HEAD
print(result.content)
=======
print(result.content)
>>>>>>> 053c2cfab75f2c750de27ff8621393f1f28d4450
