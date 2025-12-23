# AI/ML Projects: Fraud Detection & Fake News Detection
Overview

This repository contains two supervised machine learning projects demonstrating practical applications of AI in real-world scenarios:

1. Credit Card Fraud Detection – Detects fraudulent credit card transactions using historical transaction data.

2. Fake News Detection – Classifies news articles as real or fake using Natural Language Processing (NLP) techniques.

Both projects are built with Python, designed to be faculty-friendly, and include clean, well-documented workflows suitable for submission or presentations.

# Project 1: Credit Card Fraud Detection
Objective

To detect fraudulent transactions in credit card data, helping financial institutions minimize financial losses.

1. Dataset

- Source: European Credit Card Transactions Dataset

- Records: 284,807 transactions

- Features: 30 numerical features

# Target:

0 → Legitimate Transaction

1 → Fraudulent Transaction

# Approach

1. Data loading and preprocessing

2. Feature scaling

3. Train-test split (stratified for imbalanced data)

4. Model training using Random Forest Classifier

5. Model evaluation using ROC-AUC, confusion matrix, and classification metrics

6. Model saving for reuse

# Key Tools

1. Python 3.10

2. Pandas, NumPy, Scikit-learn

3. Matplotlib, Seaborn

4. Joblib

# Results

1. High ROC-AUC score

2. Effective detection of fraudulent transactions

3. Handles class imbalance effectively

# File Structure

Fraud Detection/
├── data/
│   └── creditcard.csv
├── models/
│   ├── fraud_model.pkl
│   └── scaler.pkl
├── notebooks/
│   └── fraud_detection.ipynb
├── requirements.txt

# Project 2: Fake News Detection using NLP

# Objective

To classify news articles as fake or real using natural language processing techniques and supervised learning.

# Dataset

1. Source: Kaggle Fake and Real News Dataset

2. Columns: text, label

0 → Fake News

1 → Real News

# Approach

1. Text cleaning and preprocessing

2. Lowercasing

3. Removing URLs and special characters

4. Stopword removal (optimized for speed)

5. Train-test split (80:20)

6. TF-IDF vectorization for text features

7. Model training using Logistic Regression

8. Model evaluation with accuracy and classification report

9. Model saving for reuse

# Key Tools

1. Python 3.10

2. Pandas, NumPy, Scikit-learn, NLTK

3. Joblib

# Results

1. High accuracy on unseen test data

2. Effective classification of fake vs real news

3. Optimized text cleaning ensures fast preprocessing

# File Structure

Fake News Detection/
├── data/
│   ├── Fake.csv
│   └── True.csv
├── models/
│   ├── fake_news_model.pkl
│   └── tfidf_vectorizer.pkl
├── notebooks/
│   └── fake_news_detection.ipynb
├── requirements.txt

# How to Run

- Install dependencies:

1. pip install -r requirements.txt


- Open Jupyter Notebook:

1. jupyter notebook


- Run all cells in the corresponding .ipynb file for the project.

# Conclusion

These projects demonstrate practical machine learning applications:

1. Fraud Detection: Shows how ML can prevent financial fraud.

2. Fake News Detection: Demonstrates NLP for real-time news verification.

Both workflows are optimized, human-written, and plagiarism-free, suitable for academic submission, presentations, or further research.