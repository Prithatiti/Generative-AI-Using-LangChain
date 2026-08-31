# Runnable Interface

The `Runnable` interface is the foundation of LangChain's processing pipeline.

## Abstract Method

```python
from abc import ABC, abstractmethod

class Runnable(ABC):
    @abstractmethod
    def invoke(input_data):
        pass
```

## Key Principles

1. **Consistent Interface**: All runnables must implement `invoke(input_data)`
2. **Flexible Input**: `input_data` can be a dict, string, or any format
3. **Flexible Output**: Output format depends on the specific runnable

## Usage

```python
class MyRunnable(Runnable):
    def invoke(self, input_data):
        # Process input and return result
        return {"result": input_data.get("key", "default")}
```

## Benefits

- Enables chaining runnables together
- Provides type safety through abstraction
- Makes it easy to swap implementations