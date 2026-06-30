from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Resume Screening Platform"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "UP"
    })

@app.route("/predict", methods=["POST"])
def predict():
    return jsonify({
        "score": 85
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
