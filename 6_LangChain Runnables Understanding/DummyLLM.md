# DummyLLM

A simple language model simulation that returns random responses.

## Class Definition

```python
class DummyLLM(Runnable):
    def __init__(self):
        print("LLM created")

    def invoke(self, prompt):
        response_list = [
            "Delhi is the capital of India",
            "IPL is a cricket league",
            "AI stands for Artificial Intelligence",
        ]
        return {"response": random.choice(seq=response_list)}

    def predict(self, prompt):
        response_list = [
            "Delhi is the capital of India",
            "IPL is a cricket league",
            "AI stands for Artificial Intelligence",
        ]
        return {"response": random.choice(seq=response_list)}
```

## Usage

```python
llm = DummyLLM()
result = llm.invoke(input_data="Tell me about India")
# Output: {"response": "AI stands for Artificial Intelligence"}
```

## Key Points

- Returns a dictionary with `"response"` key
- Uses `random.choice()` for variety
- Can be swapped with real LLM implementations