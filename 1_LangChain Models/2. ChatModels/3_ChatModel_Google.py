from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-1.5-pro")

result = model.invoke(input="What is the capital of India")

<<<<<<< HEAD
print(result.content)
=======
print(result.content)
>>>>>>> 053c2cfab75f2c750de27ff8621393f1f28d4450
