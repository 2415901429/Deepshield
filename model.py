from transformers import pipeline

MODEL = "ealvaradob/bert-finetuned-phishing"
PHISHING_LABEL = "phishing"

classifier = pipeline("text-classification", model=MODEL, top_k=None)
print("Labels in this model:", classifier.model.config.id2label)


def phishing_probability(url):
    results = classifier([url], truncation=True)[0]
    scores = {r["label"]: r["score"] for r in results}
    return scores[PHISHING_LABEL]