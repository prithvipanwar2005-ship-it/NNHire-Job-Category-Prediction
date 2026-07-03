import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# Read cleaned dataset
df = pd.read_csv("../dataset/cleaned_jobs.csv")

# Features and Target
X = df["job-title"]
y = df["categories"]

# TF-IDF
vectorizer = TfidfVectorizer()
X_tfidf = vectorizer.fit_transform(X)

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X_tfidf,
    y,
    test_size=0.2,
    random_state=42
)

# Train Model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Accuracy
accuracy = model.score(X_test, y_test)
print(f"Model Accuracy: {accuracy*100:.2f}%")

# Save Model
joblib.dump(model, "model.pkl")

# Save TF-IDF Vectorizer
joblib.dump(vectorizer, "vectorizer.pkl")

print("\nModel saved successfully!")
print("Vectorizer saved successfully!")
