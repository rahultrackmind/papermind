import time
from papermind.llm.gateway import chat_model

start = time.perf_counter()

try:
    reply = chat_model().invoke("Say Hello in five words.")
    meta = reply.response_metadata
    print("answered by:", meta.get("model_name") or meta.get("model"))
    print("answer     :", reply.content)
except Exception as err:
    print("FAILED:", type(err).__name__, err)
print(f"took {time.perf_counter() - start:.1f} s")