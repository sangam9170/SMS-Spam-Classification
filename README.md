
# 📩 SMS Spam Classification

## 📌 Project Overview

SMS Spam Classification is a Machine Learning project that automatically classifies SMS messages into two categories:

- **Ham (0):** Normal and legitimate messages.
- **Spam (1):** Unwanted, promotional, or suspicious messages.

The project uses Natural Language Processing (NLP) techniques and Machine Learning algorithms to identify spam messages based on their textual content.

## 🎯 Objectives

- Automatically detect spam SMS messages.
- Preprocess and clean text data.
- Convert text messages into numerical features.
- Train and compare multiple Machine Learning models.
- Evaluate model performance using classification metrics.
- Build an interactive web application using Streamlit.

## 📂 Dataset

The project uses the SMS Spam Collection dataset.

- Total messages: 5,572
- Ham messages: 4,825
- Spam messages: 747

The dataset contains two categories: ham and spam.

## ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- NLTK / Regular Expressions (as used in preprocessing)
- Matplotlib
- Seaborn
- Streamlit
- Joblib

## 🔄 Project Workflow

1. Data Loading
2. Data Cleaning and Preprocessing
3. Label Encoding
4. Train-Test Split
5. Text Vectorization
6. Model Training
7. Model Evaluation
8. Model Comparison
9. Error Analysis
10. Streamlit Web Application

## 🧹 Text Preprocessing

The SMS messages are cleaned using text preprocessing techniques such as:

- Converting text to lowercase.
- Removing URLs.
- Handling numerical values.
- Removing punctuation and special characters.
- Removing extra whitespace.

## 🔤 Feature Extraction

Two text vectorization techniques are used:

### 1. CountVectorizer
Converts text into numerical features based on word occurrence counts.

### 2. TF-IDF Vectorizer
Assigns importance to words based on their frequency in a document and across the document collection.

Both vectorizers use unigrams and bigrams.

## 🤖 Machine Learning Algorithms

Three classification algorithms are compared:

1. Multinomial Naive Bayes
2. Logistic Regression
3. Linear Support Vector Machine (SVM)

A total of six combinations are evaluated using the two vectorization techniques.

## 📊 Model Evaluation

The models are evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix

### Model Comparison Results

| Vectorizer | Classifier | Accuracy | Precision | Recall | F1 Score |
|---|---|---:|---:|---:|---:|
| CountVectorizer | Naive Bayes | 97.94% | 94.37% | 89.93% | 92.10% |
| CountVectorizer | Logistic Regression | 98.48% | 98.53% | 89.93% | 94.04% |
| CountVectorizer | Linear SVM | 98.39% | 97.12% | 90.60% | 93.75% |
| TF-IDF | Naive Bayes | 94.98% | 100.00% | 62.42% | 76.86% |
| TF-IDF | Logistic Regression | 96.32% | 92.19% | 79.19% | 85.20% |
| TF-IDF | Linear SVM | 98.21% | 92.72% | 93.96% | 93.33% |

## 🏆 Best Model

CountVectorizer + Logistic Regression achieved the highest F1 Score of approximately **94.04%** and an accuracy of approximately **98.48%**.

Therefore, it was selected as the best-performing model for the application.

## 🌐 Streamlit Web Application

An interactive web application is developed using Streamlit.

Users can:

- Enter an SMS message.
- Click the Predict button.
- View whether the message is Spam or Ham.

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/USERNAME/SMS-Spam-Classification.git
```

### 2. Navigate to the project folder

```bash
cd SMS-Spam-Classification
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📁 Project Structure

```text
SMS-Spam-Classification/
│
├── app.py
├── model.pkl
├── vectorizer.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

## 🔮 Future Improvements

- Experiment with additional machine learning algorithms.
- Improve spam detection recall.
- Explore deep learning-based text classification.
- Deploy the application online.
- Improve the user interface and prediction explanations.

