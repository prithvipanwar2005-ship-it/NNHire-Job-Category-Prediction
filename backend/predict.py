import joblib

# Load saved model
model = joblib.load("model.pkl")

# Load saved vectorizer
vectorizer = joblib.load("vectorizer.pkl")

# Job title to test
job_title = "React Developer"

# Convert text into numbers
job_vector = vectorizer.transform([job_title])

# Predict
prediction = model.predict(job_vector)

print("Job Title :", job_title)
print("Predicted Category :", prediction[0])