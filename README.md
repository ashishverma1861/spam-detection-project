# 🚀 Spam Message Detection System

## 📌 Overview

This is a Machine Learning-based web application that detects whether a given message is **Spam or Not Spam**.
It uses a trained ML model along with a Django web interface to provide real-time predictions.

---

## 🧠 Features

* ✅ Spam / Not Spam Detection
* 📊 Confidence Score Display
* 🎨 Modern Neon UI (Glass Effect)
* ⚡ Real-time Prediction using Django
* 🧾 Displays User Input Message

---

## 🛠️ Tech Stack

* **Backend:** Django (Python)
* **Machine Learning:** Scikit-learn
* **Frontend:** HTML, CSS, Bootstrap
* **Model:** Trained using spam dataset

---

## 📂 Project Structure

Spam-Detection-Project/
│
├── ml_model/
│   ├── train_model.py
│   ├── spam.csv
│   ├── model.pkl
│   └── vectorizer.pkl
│
├── web_app/
│   ├── manage.py
│   ├── db.sqlite3
│   ├── spamproject/
│   ├── detector/
│   ├── templates/
│   │   └── index.html
│   └── static/

---

## ⚙️ How to Run the Project

### 1️⃣ Clone the repository

git clone https://github.com/your-username/spam-detection-project.git

### 2️⃣ Navigate to project folder

cd Spam-Detection-Project/web_app

### 3️⃣ Install dependencies

pip install -r requirements.txt

### 4️⃣ Run server

python manage.py runserver

### 5️⃣ Open in browser

http://127.0.0.1:8000/

---

## 📊 How It Works

1. User enters a message
2. Text is processed using vectorizer
3. ML model predicts spam or not
4. Confidence score is calculated
5. Result is displayed on UI

---

## 🎯 Future Improvements

* 🔗 Add REST API
* 🌗 Dark/Light Mode Toggle
* 📈 Model Improvement
* 🧪 More dataset training

---

## 👨‍💻 Author

**Ashish Kumar**
