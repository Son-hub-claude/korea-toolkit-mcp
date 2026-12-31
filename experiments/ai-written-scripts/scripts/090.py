# packages: nltk
# task: basic text processing with NLTK
from nltk import FreqDist, bigrams, ngrams
from nltk.classify import NaiveBayesClassifier
from nltk.metrics.distance import edit_distance
from nltk.stem import PorterStemmer, SnowballStemmer
from nltk.tokenize import RegexpTokenizer, TreebankWordTokenizer

text = """Natural language processing lets computers understand language.
Computers are running many language models, and runners love running."""

tokenizer = RegexpTokenizer(r"\w+")
tokens = [t.lower() for t in tokenizer.tokenize(text)]
stop = {"and", "are", "the", "a", "many", "lets"}
words = [t for t in tokens if t not in stop]

porter = PorterStemmer()
snow = SnowballStemmer("english")
print([porter.stem(w) for w in words])
print([snow.stem(w) for w in words[:5]])

freq = FreqDist(words)
print(freq.most_common(3))
print(list(bigrams(words))[:4])
print(list(ngrams(words, 3))[:3])
print(TreebankWordTokenizer().tokenize("I can't go, it's late."))
print(edit_distance("kitten", "sitting"))


def features(sentence):
    return {w: True for w in sentence.lower().split()}


train = [(features("great fun movie"), "pos"), (features("loved it"), "pos"),
         (features("boring bad film"), "neg"), (features("hated it"), "neg")]
clf = NaiveBayesClassifier.train(train)
print(clf.classify(features("a great film we loved")))
clf.show_most_informative_features(3)
