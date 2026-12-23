import time
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate
from langchain_core.output_parsers import StrOutputParser
from papermind.config import get_settings
from papermind import chat_model
s = get_settings()

model = chat_model()

prompt = ChatPromptTemplate.from_messages([
    # ("system", "You explain {topic} to a {audience}. Use one analogy. Max 3 sentences."),
    # ("human", "{question}"),
    (SystemMessagePromptTemplate.from_template("You explain {topic} to a {audience}. Use one analogy. Max 3 sentences.")),
    (HumanMessagePromptTemplate.from_template("{question}")),
])
str_parser = StrOutputParser()

print("variables", prompt.input_variables)
filled = prompt.invoke({"topic": "databases", "audience": "frontend engineer",
                        "question": "What is an index?"})
for m in filled.to_messages():
    print(f"[{m.type}] {m.content}")


chain = prompt | model | str_parser
print("\n chain type:", type(chain).__name__)
inputs = {"topic": "databases", "audience": "Engineers", "question": "What is index?"}
result = chain.invoke(inputs)
startStream = time.perf_counter()
for piece in chain.stream(inputs):
    print(piece, end="", flush=True)
print(f"\nStream {time.perf_counter() - startStream:.1f} s")
print()

# Batch 

questions = [{"topic": "AI", "audience": "beginner", "question": q} for q in ["What is a token?", "What is an embedding?", "What is RAG?"]]
batchFilledList = prompt.batch(questions)
for batchList in batchFilledList:
    for batch in batchList.to_messages():
        print(f"[{batch.type}] {batch.content}")

start = time.perf_counter()
answers = chain.batch(questions)
print(f"\n{len(answers)} answers in {time.perf_counter() - start:.1f} s")
for_frontend = prompt.partial(audience="frontend engineer")
print("\nnow needs:", for_frontend.input_variables)