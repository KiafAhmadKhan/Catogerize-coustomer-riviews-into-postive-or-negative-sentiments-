<div align="center">
  <h1>💬 Customer Review Sentiment Analysis (Naive Bayes)</h1>
  <p>An NLP text classification model built with <b>Scikit-Learn</b> using <b>Multinomial Naive Bayes</b> to automatically classify customer reviews into <b>Positive</b> or <b>Negative</b> sentiments.</p>

  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" />
  <img src="https://img.shields.io/badge/NLP-Naive_Bayes-FF2E2E?style=for-the-badge" />
</div>

---

## 🎯 Problem Statement

Develop an automated text classification model that analyzes customer reviews and predicts whether the sentiment expressed is **Positive (`1`)** or **Negative (`0`)**, helping businesses quickly gauge customer satisfaction.

---

## ⚙️ How It Works

1. **Text Vectorization:** Converts raw text reviews into a bag-of-words numerical feature matrix using `CountVectorizer`.
2. **Model Training:** Trains a `MultinomialNB` (Multinomial Naive Bayes) classifier on labeled positive and negative customer reviews.
3. **Real-Time Classification:** Accepts a custom review from the user via terminal input, transforms it using the fitted vectorizer, and predicts whether it is a **Positive Sentiment** or **Negative Sentiment**.

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **Libraries:** `numpy`, `scikit-learn` (`CountVectorizer`, `MultinomialNB`)

---

## 🚀 Installation & Usage

```bash
git clone [https://github.com/KiafAhmadKhan/Catogerize-coustomer-riviews-into-postive-or-negative-sentiments-.git](https://github.com/KiafAhmadKhan/Catogerize-coustomer-riviews-into-postive-or-negative-sentiments-.git)
cd Catogerize-coustomer-riviews-into-postive-or-negative-sentiments-
pip install numpy scikit-learn
python main.py

(Replace main.py with your actual .py filename.)

Example Output
Plaintext
enetr your review: i love this product, works great!
the use review i love this product, works great! is clasified as Positive Sentiment
👨‍💻 Author
Kaif Ahmad Khan
