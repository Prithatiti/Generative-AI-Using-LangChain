from langchain_core.prompts import ChatPromptTemplate

chat_template = ChatPromptTemplate(
    [
        ("system", "You are a helpful {domain} expert"),
        ("human", "Explain in simple terms, what is {topic}"),
    ]
)

prompt = chat_template.invoke(
      {
            "domain": "cricket", 
            "topic": "Dusra"
      }
)

<<<<<<< HEAD
print(prompt)
=======
print(prompt)
>>>>>>> 053c2cfab75f2c750de27ff8621393f1f28d4450
