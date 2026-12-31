# packages: tiktoken
# task: count and encode tokens with a custom tokenizer
import tiktoken

mergeable = {bytes([i]): i for i in range(256)}
for piece in [b"th", b"he", b"the", b" the", b"in", b"er", b"an", b" a", b"ing"]:
    mergeable[piece] = len(mergeable)

enc = tiktoken.Encoding(
    name="demo",
    pat_str=r"""'s|'t|'re|'ve|'m|'ll|'d| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+""",
    mergeable_ranks=mergeable,
    special_tokens={"<|endoftext|>": len(mergeable)},
)

text = "the weather in the north is interesting"
tokens = enc.encode(text)
print("tokens:", tokens)
print("count:", len(tokens))
print([enc.decode_single_token_bytes(t) for t in tokens])
print(enc.decode(tokens))

batch = enc.encode_batch(["hello there", "singing in the rain"])
print([len(b) for b in batch])

special = enc.encode("done<|endoftext|>", allowed_special={"<|endoftext|>"})
print(special[-1], enc.n_vocab)


def truncate(s: str, limit: int) -> str:
    return enc.decode(enc.encode(s)[:limit])


print(truncate(text, 6))
