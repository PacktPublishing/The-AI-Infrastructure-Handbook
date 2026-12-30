from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained(
    "Qwen/Qwen4-35B-A3B", subfolder="tokenizer-compat")
prompt = ("Explain in two sentences what a GPU does "
          "when it runs a language model.")

ids = tokenizer.encode(prompt, add_special_tokens=False)
print(f"{len(ids)} tokens: {ids}")
print([tokenizer.decode([i]) for i in ids])

messages = [{"role": "user", "content": prompt}]
rendered = tokenizer.apply_chat_template(
    messages, tokenize=False, add_generation_prompt=True)
print(rendered)
count = len(tokenizer.encode(rendered, add_special_tokens=False))
print(f"{count} tokens after the template")
