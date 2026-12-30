import json
import sys

config = json.load(open(sys.argv[1]))
config = config.get("text_config", config)  # multimodal models
context = int(sys.argv[2]) if len(sys.argv) > 2 else 8192
bytes_per_value = float(sys.argv[3]) if len(sys.argv) > 3 else 2

layers = config["num_hidden_layers"]
types = config.get("layer_types")
if types:  # hybrid models: count the full attention layers only
    layers = types.count("full_attention")

heads = config["num_attention_heads"]
kv_heads = config.get("num_key_value_heads", heads)
head_dim = config.get("head_dim") or config["hidden_size"] // heads

per_token = 2 * layers * kv_heads * head_dim * bytes_per_value
print(f"attention layers={layers} kv_heads={kv_heads}"
      f" head_dim={head_dim}")
print(f"per token: {per_token / 1024:.0f} KiB")
gib = per_token * context / 2**30
print(f"{context} tokens: {gib:.2f} GiB per sequence")
