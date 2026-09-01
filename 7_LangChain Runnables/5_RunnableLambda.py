"""
File: 5_RunnableLambda.py
Module: 7_LangChain Runnables
Purpose: Demonstrates RunnableLambda for custom function integration
Description: Shows how to wrap custom Python functions as Runnables and
             combine them with LangChain components in parallel chains.
Key Concepts:
- RunnableLambda: Wrap custom functions as Runnables
- Parallel Execution: Use RunnableParallel with multiple operations
- Data Processing: Count words while generating jokes
- Function Composition: Mix LLM chains with custom logic
"""

# Import required classes from langchain
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import (
    RunnableSequence,
    RunnableLambda,
    RunnablePassthrough,
    RunnableParallel,
)

# Load environment variables
load_dotenv()


# Custom function: Count words in text
def word_count(text):
    # Split by whitespace and count resulting words
    return len(text.split())


# Prompt for generating jokes
prompt = PromptTemplate(
    template="Write a joke about {topic}", input_variables=["topic"]
)

# Initialize model and parser
model = ChatOpenAI()
parser = StrOutputParser()

# Chain for joke generation
joke_gen_chain = RunnableSequence(prompt, model, parser)

# Parallel chain combining:
# 1. Pass-through the generated joke unchanged
# 2. Apply custom word_count function via RunnableLambda
parallel_chain = RunnableParallel(
    {
        "joke": RunnablePassthrough(),  # Keep original joke
        "word_count": RunnableLambda(func=word_count),  # Count words
        # Alternative: use inline lambda
        # "word_count_alt": RunnableLambda(func=lambda x: len(x.split()))
    }
)

# Combine: Generate joke -> Process in parallel (pass-through + count words)
final_chain = RunnableSequence(joke_gen_chain, parallel_chain)

# Execute the chain
result = final_chain.invoke(input={"topic": "AI"})
print(result, "\n")

# Format final output with joke and word count
final_result = """{} \n word count - {}""".format(result["joke"], result["word_count"])

print(final_result)
print(result, "\n")

final_result = """{} \n word count - {}""".format(result["joke"], result["word_count"])

print(final_result)
