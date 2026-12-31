# packages: spacy
# task: extract entities and match patterns with spaCy
import spacy
from spacy.matcher import Matcher, PhraseMatcher
from spacy.tokens import Span

nlp = spacy.blank("en")
nlp.add_pipe("sentencizer")
ruler = nlp.add_pipe("entity_ruler")
ruler.add_patterns([
    {"label": "ORG", "pattern": "Acme Corp"},
    {"label": "PERSON", "pattern": [{"LOWER": "jane"}, {"LOWER": "doe"}]},
    {"label": "MONEY", "pattern": [{"ORTH": "$"}, {"LIKE_NUM": True}]},
])

text = "Jane Doe joined Acme Corp in Berlin. She earns $ 5000 a month. Contact jane@acme.com."
doc = nlp(text)

for sent in doc.sents:
    print("-", sent.text)
for ent in doc.ents:
    print(ent.text, ent.label_)

matcher = Matcher(nlp.vocab)
matcher.add("EMAIL", [[{"LIKE_EMAIL": True}]])
for match_id, start, end in matcher(doc):
    print(nlp.vocab.strings[match_id], doc[start:end].text)

phrases = PhraseMatcher(nlp.vocab, attr="LOWER")
phrases.add("CITY", [nlp.make_doc("berlin"), nlp.make_doc("paris")])
cities = [Span(doc, s, e, label="GPE") for _, s, e in phrases(doc)]
doc.ents = spacy.util.filter_spans(list(doc.ents) + cities)
print([(e.text, e.label_) for e in doc.ents])
print([t.lower_ for t in doc if t.is_alpha and not t.is_stop])
nlp.to_disk("my_pipeline")
print(spacy.load("my_pipeline").pipe_names)
