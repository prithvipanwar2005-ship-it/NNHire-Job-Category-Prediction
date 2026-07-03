import { useState } from "react";
import "./App.css";

function App() {
  const [jobTitle, setJobTitle] = useState("");
  const [category, setCategory] = useState("");

  const predictCategory = async () => {
    const response = await fetch("http://127.0.0.1:5000/predict", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        job_title: jobTitle,
      }),
    });

    const data = await response.json();
    setCategory(data.category);
  };

  return (
    <div className="container">
      <div className="card">
        <h1>NNHire</h1>
        <h2>Job Category Prediction</h2>

        <input
          type="text"
          placeholder="Enter Job Title"
          value={jobTitle}
          onChange={(e) => setJobTitle(e.target.value)}
        />

        <button onClick={predictCategory}>
          Predict
        </button>

        {category && (
          <div className="result">
            <h3>Predicted Category</h3>
            <p>{category}</p>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;