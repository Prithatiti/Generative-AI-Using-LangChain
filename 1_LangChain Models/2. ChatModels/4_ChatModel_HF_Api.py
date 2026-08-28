from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation"
)

model = ChatHuggingFace(llm=llm)

result = model.invoke(input="What is the capital of India")

<<<<<<< HEAD
print(result.content)
=======
print(result.content)
>>>>>>> 053c2cfab75f2c750de27ff8621393f1f28d4450
