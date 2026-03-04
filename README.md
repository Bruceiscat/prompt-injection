# Phishing Email Detection — NLP Classifier

A machine learning pipeline that classifies emails as **Phishing** or **Safe** using TF-IDF vectorization and Logistic Regression.

---

## Dataset

**File:** `dataset/Phishing_Email.csv`

| Column | Description |
|--------|-------------|
| `Email Text` | Raw body text of the email |
| `Email Type` | Label — `Phishing Email` or `Safe Email` |

Emails are labeled into two classes:
- **Safe Email** — legitimate emails
- **Phishing Email** — malicious emails attempting to deceive the recipient

---

## Pipeline Overview

### 1. Load & Inspect
- Loads the CSV and prints the first few rows
- Checks class distribution with `value_counts()`
- Checks for missing values with `isnull().sum()`
- Drops rows where `Email Text` is null

### 2. Text Cleaning (`clean_text`)
Each email is cleaned by:
- Removing HTML tags
- Removing URLs
- Removing non-alphabetic characters
- Converting to lowercase

### 3. Train/Test Split
- 80% training / 20% testing
- Stratified split to preserve class balance

### 4. TF-IDF Vectorization
- Max 5,000 features
- English stop words removed
- Unigrams and bigrams (`ngram_range=(1, 2)`)

### 5. Model — Logistic Regression
- Trained on TF-IDF vectors
- Predicts on the test set

### 6. Evaluation
- Prints a `classification_report` (precision, recall, F1-score)
- Displays a **Confusion Matrix** with blue color map

---

## How to Run

1. Make sure the dataset is at `dataset/Phishing_Email.csv`
2. Install dependencies:
   ```bash
   pip install pandas scikit-learn matplotlib wordcloud
   ```
3. Run the script:
   ```bash
   python Nlp.py
   ```

---

## Project Structure

```
Phishing detection/
├── Nlp.py                  # Main NLP pipeline
├── main.py                 # Dataset loader test
├── dataset/
│   └── Phishing_Email.csv  # Labeled email dataset
└── README.md
```
