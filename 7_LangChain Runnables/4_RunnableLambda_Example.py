from langchain_core.runnables import RunnableLambda

def word_counter(text):
      return len(text.split())

runnable_word_counter = RunnableLambda(func=word_counter)

print(runnable_word_counter.invoke(input="Hello, I am Pritha Majumder"))