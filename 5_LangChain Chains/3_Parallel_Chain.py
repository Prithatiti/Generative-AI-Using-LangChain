"""
File: 3_Parallel_Chain.py
Module: 5_LangChain Chains
Purpose: Demonstrates parallel execution of multiple chains
Description: Shows how to run multiple prompt-model chains simultaneously,
             then merge their results in a sequential step.
Key Concepts:
- RunnableParallel: Execute multiple Runnables concurrently
- Parallel Execution: Improve efficiency by running independent chains together
- Merge Results: Combine parallel outputs for further processing
- Workflow: Notes + Quiz generation in parallel, then merge
"""

from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

# Load environment variables
load_dotenv()

# Initialize two different models
model1 = ChatOpenAI()  # For notes generation
model2 = ChatAnthropic(model="claude-3-7-sonnet-20250219")  # For quiz generation

# Prompt for generating notes
prompt1 = PromptTemplate(
    template="Generate short and simple notes from the following text \n {text}",
    input_variables=["text"],
)

# Prompt for generating quiz questions and answers
prompt2 = PromptTemplate(
    template="Generate 5 short question answers from the following text \n {text}",
    input_variables=["text"],
)

# Prompt for merging notes and quiz
prompt3 = PromptTemplate(
    template="Merge the provided notes and quiz into a single document \n notes -> {notes} and quiz -> {quiz}",
    input_variables=["notes", "quiz"],
)

# Output parser
parser = StrOutputParser()

# Create parallel chain - runs both chains simultaneously
# Chain 1: Generate notes with model1
# Chain 2: Generate quiz with model2
parallel_chain = RunnableParallel(
    {"notes": prompt1 | model1 | parser, "quiz": prompt2 | model2 | parser}
)

# Sequential merge chain - combines parallel outputs
merge_chain = prompt3 | model1 | parser

# Final chain: parallel execution -> merge results
chain = parallel_chain | merge_chain

# Sample text to process
text = """
      Support vector machines (SVMs) are a set of supervised learning methods used for classification, regression and outliers detection.

      The advantages of support vector machines are:

      Effective in high dimensional spaces.

      Still effective in cases where number of dimensions is greater than the number of samples.

      Uses a subset of training points in the decision function (called support vectors), so it is also memory efficient.

      Versatile: different Kernel functions can be specified for the decision function. Common kernels are provided, but it is also possible to specify custom kernels.

      The disadvantages of support vector machines include:

      If the number of features is much greater than the number of samples, avoid over-fitting in choosing Kernel functions and regularization term is crucial.

      SVMs do not directly provide probability estimates, these are calculated using an expensive five-fold cross-validation (see Scores and probabilities, below).

      The support vector machines in scikit-learn support both dense (numpy.ndarray and convertible to that by numpy.asarray) and sparse (any scipy.sparse) sample vectors as input. However, to use an SVM to make predictions for sparse data, it must have been fit on such data. For optimal performance, use C-ordered numpy.ndarray (dense) or scipy.sparse.csr_matrix (sparse) with dtype=float64.
"""

# Execute the full chain
result = chain.invoke(input={"text": text})

# Print final merged result
print(result)

# Print ASCII representation of the chain structure
chain.get_graph().print_ascii()

text = """
      Support vector machines (SVMs) are a set of supervised learning methods used for classification, regression and outliers detection.

      The advantages of support vector machines are:

      Effective in high dimensional spaces.

      Still effective in cases where number of dimensions is greater than the number of samples.

      Uses a subset of training points in the decision function (called support vectors), so it is also memory efficient.

      Versatile: different Kernel functions can be specified for the decision function. Common kernels are provided, but it is also possible to specify custom kernels.

      The disadvantages of support vector machines include:

      If the number of features is much greater than the number of samples, avoid over-fitting in choosing Kernel functions and regularization term is crucial.

      SVMs do not directly provide probability estimates, these are calculated using an expensive five-fold cross-validation (see Scores and probabilities, below).

      The support vector machines in scikit-learn support both dense (numpy.ndarray and convertible to that by numpy.asarray) and sparse (any scipy.sparse) sample vectors as input. However, to use an SVM to make predictions for sparse data, it must have been fit on such data. For optimal performance, use C-ordered numpy.ndarray (dense) or scipy.sparse.csr_matrix (sparse) with dtype=float64.
"""

result = chain.invoke(input={"text": text})

print(result)

chain.get_graph().print_ascii()
