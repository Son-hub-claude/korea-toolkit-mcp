# packages: scikit-learn numpy
# task: cluster data and reduce dimensions
import numpy as np
from sklearn.cluster import DBSCAN, HDBSCAN, AgglomerativeClustering, KMeans
from sklearn.datasets import make_blobs
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.preprocessing import StandardScaler

X, truth = make_blobs(n_samples=300, centers=4, n_features=8, cluster_std=1.5, random_state=7)
X = StandardScaler().fit_transform(X)

pca = PCA(n_components=2)
X2 = pca.fit_transform(X)
print("explained variance:", pca.explained_variance_ratio_.round(3))

for k in range(2, 7):
    km = KMeans(n_clusters=k, n_init="auto", random_state=0).fit(X)
    print(k, round(km.inertia_, 1), round(silhouette_score(X, km.labels_), 3))

models = {
    "kmeans": KMeans(n_clusters=4, n_init=10, random_state=0),
    "agglo": AgglomerativeClustering(n_clusters=4, metric="euclidean", linkage="ward"),
    "dbscan": DBSCAN(eps=1.0, min_samples=5),
    "hdbscan": HDBSCAN(min_cluster_size=10, copy=True),
}
for name, model in models.items():
    labels = model.fit_predict(X)
    print(name, "ari:", round(adjusted_rand_score(truth, labels), 3),
          "clusters:", len(set(labels) - {-1}))

embedded = TSNE(n_components=2, perplexity=30, max_iter=500, random_state=0).fit_transform(X)
print(embedded.shape, np.round(embedded[:3], 2), X2[:3])
