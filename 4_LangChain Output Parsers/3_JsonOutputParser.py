from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

load_dotenv()

# Define the model
llm = HuggingFaceEndpoint(
    model="google/gemma-2-2b-it",
    repo_id="google/gemma-2-2b-it",
    task="text-generation",
)

model = ChatHuggingFace(llm=llm)

parser = JsonOutputParser()

template = PromptTemplate(
    template="Give me 5 facts about {topic} \n {format_instruction}",
    input_variables=["topic"],
    partial_variables={"format_instruction": parser.get_format_instructions()},
)

prompt = template.format()
# print(prompt)

result = model.invoke(input=prompt)
# print(result)

final_result = parser.parse(text=result.content)
# print(final_result)
# print(type(final_result))

chain = template | model | parser

result = chain.invoke(input={"topic": "black hole"})

print(result)
