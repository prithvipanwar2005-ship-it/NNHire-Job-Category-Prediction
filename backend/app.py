from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib

app = Flask(__name__)
CORS(app)

model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

@app.route("/")
def home():
    return "NNHire Backend is Running!"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    job_title = data["job_title"]

    job_vector = vectorizer.transform([job_title])

    prediction = model.predict(job_vector)[0]

    return jsonify({
        "category": prediction
    })

if __name__ == "__main__":
    app.run(debug=True)