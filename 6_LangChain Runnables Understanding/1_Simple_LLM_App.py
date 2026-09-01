import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

# Initialize the LLM with gpt-4-mini model (correct model name)
llm = ChatOpenAI(model="gpt-4-mini", temperature=0.7)

# Create a Prompt Template
prompt = PromptTemplate.from_template(
    template="Suggest a catchy blog title about {topic}."
)

# Define the input
topic = input("Enter a topic: ")

# Create the prompt
formatted_prompt = prompt.invoke(input={"topic": topic})

# Call the LLM
response = llm.invoke(input=formatted_prompt)

# Print the output
print("Generated Blog Title:", response.content)
