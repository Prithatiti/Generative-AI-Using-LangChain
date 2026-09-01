"""
File: 2_RunnableParallel.py
Module: 7_LangChain Runnables
Purpose: Demonstrates parallel execution of multiple chains
Description: Shows how to run multiple independent chains simultaneously,
             processing the same input through different workflows.
Key Concepts:
- RunnableParallel: Execute multiple Runnables concurrently
- Concurrent Processing: Run independent chains in parallel
- Dictionary Output: Results organized by key names
- Efficiency: Reduce total execution time by parallel processing
"""

# Import required classes from langchain
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence, RunnableParallel

# Load environment variables
load_dotenv()

# Prompt for generating tweets
prompt1 = PromptTemplate(
    template="Generate a tweet about {topic}", input_variables=["topic"]
)

# Prompt for generating LinkedIn posts
prompt2 = PromptTemplate(
    template="Generate a Linkedin post about {topic}", input_variables=["topic"]
)

# Initialize model and parser
model = ChatOpenAI()
parser = StrOutputParser()

# Create parallel chain that runs both prompts simultaneously
# Returns dictionary with "tweet" and "linkedin" keys
parallel_chain = RunnableParallel(
    {
        "tweet": RunnableSequence(prompt1, model, parser),  # Generate tweet
        "linkedin": RunnableSequence(prompt2, model, parser),  # Generate LinkedIn post
    }
)

# Invoke parallel chain with same input for both branches
result = parallel_chain.invoke(input={"topic": "AI"})

# Print full result dictionary
print(result, "\n")

# Access individual results by key
print(result["tweet"])
print(result["linkedin"])
