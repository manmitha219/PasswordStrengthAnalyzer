# Phishing Email Detection Model

## Project Description

This project is a Machine Learning-based phishing email detection system developed using Python and Scikit-learn. It analyzes email text and classifies it as either **Phishing** or **Safe**.

The model is trained on a dataset of phishing and legitimate emails using TF-IDF vectorization and the Multinomial Naive Bayes algorithm.

---

## Features

- Train a machine learning model
- Detect phishing and legitimate emails
- TF-IDF text feature extraction
- Multinomial Naive Bayes classifier
- Displays model accuracy
- Displays confusion matrix
- Saves trained model for future predictions

---

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Joblib
- Matplotlib
- NumPy

---

## Project Structure

```
PhishingEmailDetection/
│
├── phishing_emails.csv
├── train_model.py
├── predict.py
├── main.py
├── saved_model.pkl
├── vectorizer.pkl
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/manmitha219/PhishingEmailDetection.git
```

Move into the project directory

```bash
cd PhishingEmailDetection
```

Install required libraries

```bash
pip install -r requirements.txt
```

Run the project

```bash
python main.py
```

---

## Example

Input

```
Click here to verify your bank account immediately.
```

Output

```
Prediction:
Phishing
```

---

## Learning Outcomes

- Machine Learning basics
- Text Classification
- Feature Extraction using TF-IDF
- Email Security
- Phishing Detection
- Model Evaluation

---

## Future Enhancements

- Streamlit GUI
- Email File Upload
- URL Analysis
- Deep Learning Model
- Real-time Email Scanner

---

## Author

Manmitha
