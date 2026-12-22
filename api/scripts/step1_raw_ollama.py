import json
import httpx

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen3:8b"

payload = {
    "model": MODEL,
    "messages": [
        {"role": "system", "content": "You are a concise teacher. Answer in 2 sentences."},
        {"role": "user", "content": "What is a vector database?"}
    ],
    "stream": False, # one complete answer, not pieces
    "think": False, # skip Qwen3 thinking section
    "options": {"temperature": 0, "num_ctx": 8192} # num_ctx sets the context window size (in tokens) for the model
}

# resp = httpx.post(OLLAMA_URL, json=payload, timeout=120)
# resp.raise_for_status()
# data = resp.json()
# print("ANSWER", data["message"]["content"])
# ns = 1e9
# print("load time     :", round(data.get("load_duration", 0) / ns , 2), "s")
# print("prompt tokens :", data["prompt_eval_count"])
# print("output tokens :", data["eval_count"])
# print("decode speed  :", round(data["eval_count"] / (data["eval_duration"] / ns), 1), "tokens/s")
# print("total time    :", round(data["total_duration"] / ns , 2), "s")

payload["stream"] = True
print("\nSTREAMING")
with httpx.stream("POST", OLLAMA_URL, json=payload, timeout=120) as r:
    r.raise_for_status()
    for line in r.iter_lines():
        if not line:
            continue
        chunk = json.loads(line)
        print(chunk["message"]["content"], end="", flush=True)
        if chunk.get("done"):
            print(f"\n[done: {chunk['eval_count']} tokens]")

