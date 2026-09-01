"""
File: 5_ChatModel_HF_Local.py
Module: 1_LangChain Models / 2. ChatModels
Purpose: Demonstrates how to run HuggingFace models locally without API
Description: This script shows how to use HuggingFacePipeline for local model inference
             enabling offline usage and complete control over model execution.

Key Concepts:
- HuggingFacePipeline: Runs models locally on your machine
- ChatHuggingFace: Chat wrapper for local models
- temperature: Controls response creativity (lower = more deterministic)
- max_new_tokens: Limits response length to prevent long outputs
- Local inference: No API calls, runs on your GPU/CPU

Note: First run will download the model (~2-4GB depending on model)
"""

# Import required classes from langchain
from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

# Initialize HuggingFacePipeline for local model inference
# - model_id: Model identifier (downloads from HuggingFace Hub)
# - task: Type of task (text-generation)
# - pipeline_kwargs: Configuration for the generation (temperature, max tokens)
llm = HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation",
    pipeline_kwargs={"temperature": 0.5, "max_new_tokens": 100},
)

# Wrap the pipeline with ChatHuggingFace for chat interface
model = ChatHuggingFace(llm=llm)

# Invoke the model with a question
result = model.invoke(input="What is the capital of India")

# Print the response content
print(result.content)
