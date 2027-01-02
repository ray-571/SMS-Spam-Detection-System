# SMS-Spam-Detection-System

It is a machine learning-based web application that classifies English SMS messages as **Spam** or **Legitimate (Ham)**. It uses Natural Language Processing (NLP) and machine learning techniques to identify suspicious patterns in text messages.

## Features

- **SMS Classification:** Classifies messages as Spam or Legitimate.
- **Spam Probability:** Displays the estimated probability of a message being spam.
- **Prediction Confidence:** Shows the confidence associated with the predicted classification.
- **Suspicious Indicators:** Highlights predefined suspicious phrases found in the message.
- **Risk Assessment:** Assigns Low, Moderate, or High risk labels based on spam probability.
- **Dark and Light Themes:** Supports both interface themes.
- **Input Validation:** Handles empty messages and limits message length.

## Tech Stack

- **Programming Language:** Python
- **Web Framework:** Flask
- **Machine Learning:** Scikit-learn
- **Feature Extraction:** Word-level and Character-level TF-IDF
- **Classification Algorithm:** Logistic Regression
- **Model Serialization:** Joblib
- **Frontend:** HTML, CSS, JavaScript

## Machine Learning Approach

The model uses a combination of Word-level and Character-level TF-IDF feature extraction.

### Word-level TF-IDF
- Uses unigrams and bigrams.
- Captures individual words and short word combinations.

### Character-level TF-IDF
- Uses character n-grams ranging from 3 to 5.
- Captures character patterns and variations in message text.

### Classification Model
- Logistic Regression with balanced class weighting.
- Classification threshold: 0.45.
- Trained using the UCI SMS Spam Collection dataset.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Annshuu71/SMS-Spam-Detection-System.git
cd SMS-Spam-Detection-System
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```cmd
.venv\Scripts\activate.bat
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python main.py
```

### 6. Open in Browser

Visit:

```text
http://127.0.0.1:5000
```


