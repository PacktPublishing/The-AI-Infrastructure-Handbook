import json
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

model, clients = sys.argv[1], int(sys.argv[2])
num_ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 4096
options = {"num_predict": 256, "temperature": 0, "num_ctx": num_ctx}
body = json.dumps({
    "model": model, "stream": False, "think": False,
    "prompt": "Write a short story about a lighthouse keeper.",
    "options": options,
}).encode()

def one_request(_):
    request = urllib.request.Request(
        "http://localhost:11434/api/generate", data=body,
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(request) as response:
        r = json.load(response)
    return r["eval_count"], r["eval_duration"] / 1e9


start = time.time()
with ThreadPoolExecutor(max_workers=clients) as pool:
    results = list(pool.map(one_request, range(clients)))
elapsed = time.time() - start

total = sum(count for count, _ in results)
rates = [count / seconds for count, seconds in results]
print(f"{clients:2d} clients: {total / elapsed:6.1f} tok/s in total,"
      f" {min(rates):.1f} to {max(rates):.1f} tok/s each,"
      f" {elapsed:.1f} s")
