
from flask import Flask, render_template, request, jsonify
from src.predictor import predict_message

app = Flask(__name__)


SUSPICIOUS_PATTERNS = [
    "won a prize",
    "won a free",
    "claim now",
    "claim your",
    "cash reward",
    "free entry",
    "urgent",
    "congratulations",
    "call now",
    "click here",
    "reply now",
    "limited time",
    "selected winner",
    "prize",
    "lottery",
    "account suspended",
    "verify your account",
    "http://",
    "https://"
]


def find_indicators(message):
    message_lower = message.lower()

    return [
        phrase for phrase in SUSPICIOUS_PATTERNS
        if phrase in message_lower
    ]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/detector")
def detector():
    return render_template("detector.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "")

    if not isinstance(message, str) or not message.strip():
        return jsonify({
            "error": "Please enter an SMS message to analyze."
        }), 400

    if len(message) > 5000:
        return jsonify({
            "error": "Message is too long. Maximum limit is 5,000 characters."
        }), 400

    try:
        result = predict_message(message)

        return jsonify({
            "prediction": result["prediction"],
            "confidence": result["confidence"],
            "spam_probability": result["spam_probability"],
            "indicators": find_indicators(message)
        })

    except FileNotFoundError:
        return jsonify({
            "error": "Trained model not found. Please train the model first."
        }), 500

    except Exception:
        app.logger.exception("Prediction failed")

        return jsonify({
            "error": "Something went wrong while analyzing the message."
        }), 500


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
