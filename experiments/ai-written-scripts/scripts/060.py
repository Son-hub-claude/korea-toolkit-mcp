# packages: transformers torch
# task: run a tiny GPT-2 model built from a config
import torch
from transformers import GPT2Config, GPT2LMHeadModel

torch.manual_seed(0)
config = GPT2Config(vocab_size=100, n_positions=64, n_embd=32, n_layer=2, n_head=4,
                    bos_token_id=0, eos_token_id=1)
model = GPT2LMHeadModel(config)
model.eval()

print("parameters:", sum(p.numel() for p in model.parameters()))

input_ids = torch.tensor([[0, 5, 9, 23, 42]])
attention_mask = torch.ones_like(input_ids)
with torch.no_grad():
    out = model(input_ids=input_ids, attention_mask=attention_mask, labels=input_ids,
                output_hidden_states=True)

print("loss:", out.loss.item())
print("logits:", out.logits.shape)
print("hidden layers:", len(out.hidden_states))
probs = out.logits[0, -1].softmax(-1)
top = torch.topk(probs, 5)
print("top tokens:", top.indices.tolist())

generated = model.generate(input_ids, attention_mask=attention_mask, max_new_tokens=10,
                           do_sample=True, top_k=20, temperature=0.8, pad_token_id=1)
print("generated:", generated[0].tolist())

model.save_pretrained("tiny-gpt2")
reloaded = GPT2LMHeadModel.from_pretrained("tiny-gpt2", dtype=torch.float32)
print("reloaded:", reloaded.config.n_layer, reloaded.dtype)
