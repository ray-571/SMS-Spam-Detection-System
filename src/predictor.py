
from pathlib import Path
import joblib

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "sms_spam_pipeline.joblib"

# Selected using validation data, not the final test set.
CLASSIFICATION_THRESHOLD = 0.45


def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Trained model not found: {MODEL_PATH}")

    return joblib.load(MODEL_PATH)


def predict_message(message, model=None):
    if not isinstance(message, str) or not message.strip():
        raise ValueError("Please enter a valid SMS message.")

    if model is None:
        model = load_model()

    probabilities = model.predict_proba([message])[0]

    classes = list(model.classes_)
    spam_index = classes.index("spam")
    ham_index = classes.index("ham")

    spam_probability = float(probabilities[spam_index])

    prediction = (
        "spam"
        if spam_probability >= CLASSIFICATION_THRESHOLD
        else "ham"
    )

    prediction_index = spam_index if prediction == "spam" else ham_index
    confidence = float(probabilities[prediction_index]) * 100

    return {
        "prediction": prediction,
        "confidence": round(confidence, 2),
        "spam_probability": round(spam_probability * 100, 2),
        "indicators": []
    }


if __name__ == "__main__":
    test_messages = [
        "Congratulations! You have won a free prize. Call now to claim.",
        "Hey, are we still meeting for lunch tomorrow?",
        "URGENT! You have won a cash reward. Reply NOW!",
        "I'll reach home in 10 minutes."
    ]

    model = load_model()

    for message in test_messages:
        result = predict_message(message, model)

        print("\nMessage:", message)
        print("Prediction:", result["prediction"].upper())
        print("Confidence:", f'{result["confidence"]}%')
        print("Spam probability:", f'{result["spam_probability"]}%')
