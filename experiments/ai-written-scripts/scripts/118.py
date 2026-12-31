# packages: sentence-transformers torch transformers
# task: semantic search with sentence embeddings
import torch
from sentence_transformers import SentenceTransformer, models, util
from transformers import BertConfig, BertModel, BertTokenizer

words = "[PAD] [UNK] [CLS] [SEP] [MASK] the a cat dog sat ran on mat park stock market fell".split()
with open("vocab.txt", "w") as fh:
    fh.write("\n".join(words))

torch.manual_seed(0)
config = BertConfig(vocab_size=len(words), hidden_size=32, num_hidden_layers=1,
                    num_attention_heads=2, intermediate_size=64)
BertModel(config).save_pretrained("tiny-bert")
BertTokenizer("vocab.txt").save_pretrained("tiny-bert")

word_model = models.Transformer("tiny-bert")
pooling = models.Pooling(word_model.get_word_embedding_dimension(), pooling_mode="mean")
model = SentenceTransformer(modules=[word_model, pooling, models.Normalize()], device="cpu")

corpus = ["the cat sat on the mat", "a dog ran in the park", "the stock market fell"]
corpus_emb = model.encode(corpus, convert_to_tensor=True, batch_size=2)
query_emb = model.encode("a cat on a mat", convert_to_tensor=True)

hits = util.semantic_search(query_emb, corpus_emb, top_k=3)[0]
for hit in hits:
    print(round(hit["score"], 3), corpus[hit["corpus_id"]])

print(util.cos_sim(corpus_emb, corpus_emb))
print(model.similarity(query_emb, corpus_emb))
model.save_pretrained("tiny-st")
print(SentenceTransformer("tiny-st").encode(["the dog"]).shape)
