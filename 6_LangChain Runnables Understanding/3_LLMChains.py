from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate


# Load the LLM with gpt-4-mini model (correct model name)
llm = ChatOpenAI(model="gpt-4-mini", temperature=0.7)


# Create a Prompt Template
prompt = PromptTemplate(
    input_variables=["topic"], template="Suggest a catchy blog title about {topic}."
)


# Create a chain using LCEL
chain = prompt | llm


# Run the chain with a specific topic
topic = input("Enter a topic: ")

response = chain.invoke(input={"topic": topic})


# Print the output
print("Generated Blog Title:", response.content)
