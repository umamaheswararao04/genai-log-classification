import joblib
from sentence_transformers import SentenceTransformer

# Load embedding model
model_embedding = SentenceTransformer("all-MiniLM-L6-v2")

# Load trained classifier
try:
    model_classification = joblib.load("bert_model.joblib")
except:
    model_classification = None


def bert_classify(log_message):
    """
    Classify log using BERT embeddings + ML classifier
    Returns: (label, confidence)
    """
    if model_classification is None:
        return None, 0.0

    embeddings = model_embedding.encode([log_message])
    probabilities = model_classification.predict_proba(embeddings)[0]
    confidence = max(probabilities)

    if confidence < 0.5:
        return None, confidence

    predicted_label = model_classification.predict(embeddings)[0]
    return predicted_label, confidence
