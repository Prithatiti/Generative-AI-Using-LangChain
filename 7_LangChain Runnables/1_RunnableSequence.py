from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence

load_dotenv()

prompt1 = PromptTemplate(
    template="Write a joke about {topic}",
    input_variables=["topic"]
)

model = ChatOpenAI()

parser = StrOutputParser()

# chain = RunnableSequence(prompt1, model, parser)
# print(chain.invoke(input={"topic": "AI"}))

prompt2 = PromptTemplate(
    template="Explain the following joke - {text}",
    input_variables=["text"]
)

final_chain = RunnableSequence(prompt1, model, parser, prompt2, model, parser)

print(final_chain.invoke(input={"topic": "AI"}))