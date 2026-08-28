from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic(
      model="claude-3-5-sonnet-20241022"
)

result = model.invoke(input="What is the capital of India")

<<<<<<< HEAD
print(result.content)
=======
print(result.content)
>>>>>>> 053c2cfab75f2c750de27ff8621393f1f28d4450
