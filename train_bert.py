import pandas as pd
import joblib
from sentence_transformers import SentenceTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

# 1️⃣ Load dataset
df = pd.read_csv("training_dataset/synthetic_logs.csv")

print("Dataset sample:")
print(df.head())

# 2️⃣ Split text and labels
X_text = df["log"].astype(str).tolist()
y = df["label"].tolist()

# 3️⃣ Load BERT model
print("\nLoading BERT model...")
bert = SentenceTransformer("all-MiniLM-L6-v2")

# 4️⃣ Convert logs to embeddings
print("Encoding logs...")
X = bert.encode(X_text)

# 5️⃣ Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 6️⃣ Train classifier
print("Training classifier...")
clf = LogisticRegression(max_iter=1000)
clf.fit(X_train, y_train)

# 7️⃣ Evaluate
y_pred = clf.predict(X_test)
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# 8️⃣ Save model
joblib.dump(clf, "bert_model.joblib")
print("\n✅ BERT model trained and saved as bert_model.joblib")
