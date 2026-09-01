"""
File: prompt_template.py
Module: 2_LangChain Prompts
Purpose: Demonstrates basic PromptTemplate usage with input variables
Description: This script shows how to create templates with placeholders
             for dynamic text substitution in LLM prompts.

Key Concepts:
- PromptTemplate: Template with placeholders for variables
- input_variables: List of variable names to be filled in
- invoke: Method to substitute variables and create final prompt
- Prompt Reusability: Templates allow using same prompt with different inputs

"""

# Import PromptTemplate from langchain
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize the chat model
model = ChatOpenAI()

# Create a detailed prompt template with a variable placeholder
# The {name} will be replaced with actual value during invoke()
template2 = PromptTemplate(
    template="Greet this person in 5 languages. The name of the person is {name}",
    input_variables=["name"],
)

# Fill in the placeholder with actual name value
prompt = template2.invoke({"name": "nitish"})

# Invoke the model with the filled prompt
result = model.invoke(prompt)

# Print the response content
print(result.content)
