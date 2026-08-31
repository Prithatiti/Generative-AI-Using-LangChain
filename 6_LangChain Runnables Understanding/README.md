# 6_LangChain Runnables

This directory contains examples of LangChain `Runnable` interfaces and patterns.

## Overview

The notebook `6_Dummy LangChain Runnable.ipynb` demonstrates the core `Runnable` abstract class and several implementations:

### Key Components

1. **`Runnable`** (abstract base class)
   - Defines the `invoke(input_data)` method interface
   - All runnables must implement this method

2. **`DummyLLM`** - Simulates a language model
   - Returns random responses from a predefined list
   - Both `invoke()` and `predict()` methods

3. **`DummyPromptTemplate`** - Formats prompts with variables
   - Takes a template string and input variables
   - Uses Python's `str.format()` for substitution

4. **`DummyStrOutputParser`** - Extracts response from output dict
   - Parses the `"response"` key from the output dictionary

5. **`RunnableConnector`** - Chains multiple runnables together
   - Connects a list of runnables in sequence
   - Passes output of one as input to the next

### Usage Example

```python
template = DummyPromptTemplate(
    template="Write a {length} poem about {topic}",
    input_variables=["length", "topic"]
)

llm = DummyLLM()
parser = DummyStrOutputParser()

chain = RunnableConnector(runnable_list=[template, llm, parser])
result = chain.invoke(input_data={"length": "long", "topic": "india"})
```

## Files

- `6_Dummy LangChain Runnable.ipynb` - The main notebook with code examples
- `README.md` - This overview file