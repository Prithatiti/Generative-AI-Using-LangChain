from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
# import os

# os.environ["HF_HOME"] = "D:/huggingface_cache"

llm = HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation",
    pipeline_kwargs=dict(
      temperature=0.5,
      max_new_tokens=100
      ),
)
model = ChatHuggingFace(llm=llm)

result = model.invoke(input="What is the capital of India")

<<<<<<< HEAD
print(result.content)
=======
print(result.content)
>>>>>>> 053c2cfab75f2c750de27ff8621393f1f28d4450
