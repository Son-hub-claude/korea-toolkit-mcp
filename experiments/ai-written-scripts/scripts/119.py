# packages: faiss-cpu numpy
# task: nearest neighbor search with FAISS
import faiss
import numpy as np

d, nb, nq = 64, 10000, 5
rng = np.random.default_rng(0)
xb = rng.random((nb, d)).astype("float32")
xq = xb[:nq] + rng.normal(0, 0.01, (nq, d)).astype("float32")

flat = faiss.IndexFlatL2(d)
flat.add(xb)
D, I = flat.search(xq, 4)
print("exact:", I)

nlist = 100
quantizer = faiss.IndexFlatL2(d)
ivf = faiss.IndexIVFFlat(quantizer, d, nlist)
ivf.train(xb)
ivf.add(xb)
ivf.nprobe = 10
_, I_ivf = ivf.search(xq, 4)
recall = np.mean([len(set(a) & set(b)) / 4 for a, b in zip(I, I_ivf)])
print("ivf recall:", recall)

hnsw = faiss.IndexHNSWFlat(d, 32)
hnsw.hnsw.efSearch = 64
hnsw.add(xb)
print("hnsw:", hnsw.search(xq, 1)[1].ravel())

normed = xb.copy()
faiss.normalize_L2(normed)
cosine = faiss.IndexIDMap(faiss.IndexFlatIP(d))
cosine.add_with_ids(normed, np.arange(1000, 1000 + nb))
print("cosine ids:", cosine.search(normed[:2], 3)[1])

faiss.write_index(ivf, "ivf.index")
print("loaded vectors:", faiss.read_index("ivf.index").ntotal)
