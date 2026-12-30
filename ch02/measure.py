import json
import sys
import urllib.request

model, prompt_file = sys.argv[1], sys.argv[2]
num_ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 8192
body = {
    "model": model,
    "prompt": open(prompt_file).read(),
    "stream": False,
    "think": False,
    "options": {"num_predict": 128, "num_ctx": num_ctx},
}

request = urllib.request.Request(
    "http://localhost:11434/api/generate",
    data=json.dumps(body).encode(),
    headers={"Content-Type": "application/json"})
with urllib.request.urlopen(request) as response:
    r = json.load(response)

# Ollama reports durations in nanoseconds.
cached = r.get("prompt_eval_cached_count", 0)
new = r["prompt_eval_count"] - cached
prompt_s = r["prompt_eval_duration"] / 1e9
decode_s = r["eval_duration"] / 1e9
print(f"model load: {r['load_duration'] / 1e6:.0f} ms")
print(f"prompt: {r['prompt_eval_count']} tokens,"
      f" {cached} from the cache")
print(f"prefill: {new} new tokens in {prompt_s * 1000:.0f} ms"
      f" ({new / prompt_s:.0f} tok/s)")
print(f"decode: {r['eval_count']} tokens"
      f" at {r['eval_count'] / decode_s:.1f} tok/s")
