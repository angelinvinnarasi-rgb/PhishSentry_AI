# 🛡️ PhishSentry AI

### An Explainable Deep Learning-Based System for Phishing URL Detection and Risk Assessment

## 1. Project Overview

PhishSentry AI is a deep learning-based cybersecurity application developed to detect phishing URLs and classify websites as **Phishing** or **Legitimate**.

The system uses URL feature extraction and an Optimized CNN-BiLSTM model to identify suspicious URL patterns and predict potential phishing threats.

It provides URL scanning through a Flask-based web application and REST API. The application is also containerized using Docker for deployment.

## 2. Problem Statement

Phishing attacks are a major cybersecurity threat in which attackers create fraudulent websites to steal sensitive information such as login credentials and personal data.

Malicious URLs may closely resemble legitimate website addresses, making manual identification difficult.

PhishSentry AI addresses this problem by using deep learning techniques to analyze URL characteristics and automatically classify URLs as phishing or legitimate.

## 3. Dataset

**Dataset Name:** PhiUSIIL Phishing URL Dataset

**Dataset Source:** Hugging Face – `it4lia/PhiUSIIL_cleaned`

**Dataset Information:**

| Description | Value |
|---|---:|
| Total Records | 235,370 |
| Original Columns | 19 |
| Legitimate URLs | 134,850 |
| Phishing URLs | 100,520 |
| Legitimate Percentage | 57.29% |
| Phishing Percentage | 42.71% |

**Target Variable:** `label_int`

**Class Labels:**
- 0 – Phishing
- 1 – Legitimate

The dataset was cleaned and preprocessed before feature extraction and model development. The `timestamp` column, which contained 100% missing values, was removed during data cleaning.

## 4. Technologies Used

**Programming Language**
- Python

**Libraries and Frameworks**
- TensorFlow
- Keras
- NumPy
- Pandas
- Scikit-learn
- XGBoost
- Matplotlib
- OpenCV

**Web Development**
- Flask
- HTML
- CSS
- JavaScript

**Database**
- SQLite

**Deployment and Development Tools**
- Docker
- VS Code
- Jupyter Notebook
- Git and GitHub
- Google Colab

## 5. Model Details

**Selected Model:** Optimized CNN-BiLSTM

The project compares multiple machine learning and deep learning models and selects the Optimized CNN-BiLSTM based on its evaluation performance.

### Model Architecture

- **CNN (Convolutional Neural Network):** Extracts important patterns from URL feature representations.
- **BiLSTM (Bidirectional Long Short-Term Memory):** Learns relationships in the input feature sequence.
- **StandardScaler:** Scales numerical URL features.
- **SelectKBest:** Selects the 10 most relevant features for model training.

### Feature Extraction

The following 12 URL features are extracted:

1. `url_length`
2. `hostname_length`
3. `path_length`
4. `query_length`
5. `num_dots`
6. `num_hyphens`
7. `num_at`
8. `num_question`
9. `num_equals`
10. `num_slashes`
11. `num_digits`
12. `has_https`

After feature selection, 10 features are provided as input to the final model.

### Output Classes

- Phishing
- Legitimate

## 6. Installation

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
cd PhishSentry_AI
```

Replace the placeholder with your actual GitHub repository URL.

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
python app/app.py
```

### Step 6: Open the Application

Open the following URL in your browser:

```text
http://127.0.0.1:5000/
```

## 7. API Usage

PhishSentry AI provides a Flask REST API for URL prediction.

**Endpoint:** `/predict`

**Method:** POST

**Content-Type:** `application/json`

### Request

```json
{
  "url": "https://www.google.com"
}
```

### Example Response

```json
{
  "url": "https://www.google.com",
  "prediction": "Legitimate",
  "confidence": 0.9973
}
```

The API accepts a website URL and returns its predicted classification and confidence score.

## 8. Docker Instructions

Docker is used to containerize the PhishSentry AI application.

### Step 1: Build Docker Image

```bash
docker build -t phishsentry-ai .
```

### Step 2: Run Docker Container

```bash
docker run -p 8002:5000 phishsentry-ai
```

### Step 3: Access the Application

Open the following URL:

```text
http://localhost:8002/
```

### Step 4: Test API Using PowerShell

```powershell
Invoke-RestMethod -Uri "http://localhost:8002/predict" -Method POST -ContentType "application/json" -Body '{"url":"https://www.google.com"}'
```

### Expected API Output

```text
confidence prediction url
---------- ---------- ---
0.9973     Legitimate  https://www.google.com
```

*Note: The API output above is an example based on the tested Google URL. Actual predictions and confidence scores depend on the input URL.*

## 9. Results

The Optimized CNN-BiLSTM model achieved the following performance on the dataset.

### Model Performance

| Metric | Result |
|---|---:|
| Training Accuracy | 99.5335% |
| Validation Accuracy | 99.5304% |
| Testing Accuracy | 99.5969% |
| Precision | 99.3474% |
| F1 Score | 99.6502% |

### Class-wise Recall

| Class | Recall |
|---|---:|
| Phishing | 99.1134% |
| Legitimate | 99.9549% |

The model demonstrated strong classification performance on the test dataset.

The trained model was successfully integrated into a Flask application, tested through an API, and deployed using Docker.

## 10. Limitations

- Detection is primarily based on URL-based features.
- Newly emerging phishing techniques may require additional training data and model updates.
- Prediction performance depends on the quality and representativeness of the training dataset.
- The model may produce false-positive and false-negative predictions.
- The application is a research prototype and should be used as an additional security layer rather than a complete replacement for enterprise cybersecurity solutions.

## 11. Future Improvements

The following improvements can enhance the performance and practical usability of PhishSentry AI:

- **More Data:** Expand the dataset with larger and more diverse phishing and legitimate URL samples.
- **Better Models:** Explore advanced deep learning architectures and hybrid models to improve detection performance.
- **Cloud Deployment:** Deploy the application on cloud platforms to make it accessible to users from different locations.
- **Real-Time Implementation:** Integrate live threat intelligence feeds and real-time URL scanning to identify newly emerging phishing threats.
- **MLOps and Model Monitoring:** Implement continuous model monitoring, performance tracking, automated retraining, and model version management.

---

## Author

**Name:** Elaiyarasi E

**Project Name:** PhishSentry AI

**Project Title:** An Explainable Deep Learning-Based System for Phishing URL Detection and Risk Assessment

**Domain:** Cybersecurity / Deep Learning