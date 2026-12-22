import time
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage

model = ChatOllama(model="qwen3:8b", temperature=0, reasoning=False, num_ctx=8192)

messages = [
    SystemMessage("You are concise teacher. Answer in 2 sentences."),
    HumanMessage("What is a vector database?"),
]

reply = model.invoke(messages)
print("type   :", type(reply).__name__)
print("content:", reply.content)
print("usage  :", reply.usage_metadata)

start = time.perf_counter()
first = None
for chunk in model.stream("Explain embeddings in 3 sentences."):
    if first is None and chunk.content:
        first = time.perf_counter() - start
    print(chunk.content, end="", flush=True)
print(f"\nTTFT: {first:.2f} s | total: {time.perf_counter() - start:.2f}")