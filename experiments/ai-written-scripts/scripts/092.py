# packages: gensim
# task: train Word2Vec and LDA topic models
from gensim import corpora, models, similarities
from gensim.models import Word2Vec
from gensim.utils import simple_preprocess

texts = [
    "the cat sat on the mat with another cat",
    "dogs and cats are friendly pets",
    "stock markets fell as investors sold shares",
    "the bank raised interest rates for investors",
    "my dog loves playing with the cat",
    "shares and markets recovered after the bank news",
] * 5
docs = [simple_preprocess(t) for t in texts]

w2v = Word2Vec(sentences=docs, vector_size=50, window=3, min_count=1, epochs=50, workers=1, seed=1)
print(w2v.wv.most_similar("cat", topn=3))
print(w2v.wv.similarity("bank", "markets"))
w2v.save("w2v.model")

dictionary = corpora.Dictionary(docs)
dictionary.filter_extremes(no_below=2, no_above=0.6)
corpus = [dictionary.doc2bow(d) for d in docs]

lda = models.LdaModel(corpus, num_topics=2, id2word=dictionary, passes=10, random_state=1)
for topic_id, words in lda.print_topics(num_words=4):
    print(topic_id, words)

tfidf = models.TfidfModel(corpus)
index = similarities.MatrixSimilarity(tfidf[corpus], num_features=len(dictionary))
query = dictionary.doc2bow(simple_preprocess("cat and dog"))
sims = index[tfidf[query]]
best = sorted(enumerate(sims), key=lambda s: -s[1])[:3]
for i, score in best:
    print(round(float(score), 3), texts[i])
