from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    diseases = [
        "Normal",
        "Pneumonia",
        "Tuberculosis",
        "Lung Infection"
    ]

    prediction = random.choice(diseases)
    confidence = round(random.uniform(90, 99), 2)

    return render_template(
        "index.html",
        prediction=prediction,
        confidence=confidence
    )

if __name__ == "__main__":
    app.run(debug=True)