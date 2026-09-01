"""
File: 3_RunnablePassthrough.py
Module: 7_LangChain Runnables
Purpose: Demonstrates RunnablePassthrough for passing data unchanged
Description: Shows how to pass data through unchanged while processing it in parallel
             branches for different operations.
Key Concepts:
- RunnablePassthrough: Pass input unchanged to output
- Parallel Processing: Process data in multiple chains simultaneously
- Data Routing: Keep original data while deriving additional data
- Workflow: Generate joke -> parallel branch (pass-through + explanation)
"""

# Import required classes from langchain
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import (
    RunnableSequence,
    RunnableParallel,
    RunnablePassthrough,
)

# Load environment variables
load_dotenv()

# Prompt for generating a joke
prompt1 = PromptTemplate(
    template="Write a joke about {topic}", input_variables=["topic"]
)

# Initialize model and parser
model = ChatOpenAI()
parser = StrOutputParser()

# Prompt for explaining the joke
prompt2 = PromptTemplate(
    template="Explain the following joke - {text}", input_variables=["text"]
)

# Chain for generating jokes
joke_gen_chain = RunnableSequence(prompt1, model, parser)

# Parallel chain that processes joke in two ways:
# 1. "joke": RunnablePassthrough() - passes joke unchanged
# 2. "explanation": Sequence that explains the joke
parallel_chain = RunnableParallel(
    {
        "joke": RunnablePassthrough(),  # Keep original joke as-is
        "explanation": RunnableSequence(prompt2, model, parser),  # Explain it
    }
)

# Final chain: Generate joke -> Process in parallel (pass-through + explain)
final_chain = RunnableSequence(joke_gen_chain, parallel_chain)

# Invoke the full workflow
print(final_chain.invoke(input={"topic": "cricket"}))
