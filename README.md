# 🛡️ Insurance Premium Prediction System

An end-to-end **Machine Learning–powered Insurance Premium Prediction** application built with **FastAPI** and **Streamlit**, designed using industry-grade architecture and deployment practices.

This project demonstrates how an ML model can be exposed as a scalable backend API and consumed via a modern, interactive web interface.

---

## 🚀 Project Overview

The system predicts an **insurance premium category** (Low / Medium / High) based on a user’s personal and lifestyle details such as age, BMI, income, city, and occupation.

### Key Highlights

* 🔹 Clean **frontend–backend separation**
* 🔹 Backend-driven **feature engineering** using Pydantic
* 🔹 Production-ready **FastAPI inference service**
* 🔹 Interactive, animated **Streamlit UI**
* 🔹 Docker & AWS-ready architecture

---

## 🏗️ Architecture

```
User → Streamlit UI → FastAPI API → ML Model → Prediction
```

### Components

* **Frontend**: Streamlit
* **Backend**: FastAPI
* **ML Model**: Scikit-learn (serialized `.pkl`)
* **Validation & Features**: Pydantic models
* **Deployment**: Docker / Docker Compose / AWS EC2 compatible

---

## 📁 Repository Structure

```
insurance-premium-prediction/
│
├── backend/
│   ├── app.py
│  
├── config/
│      └── city_tier.py
├── model/
│      ├── model.pkl
│      └── predict.py
├── schema/
│       ├── user_input.py
│       └── prediction_response.py
│
├── frontend/
│   ├── web_insurance.py
│  
├── Dockerfile
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🧠 Feature Engineering (Backend)

All feature engineering is handled **inside FastAPI**, ensuring consistency across clients:

* **BMI** → computed from height & weight
* **Age Group** → young / adult / middle-aged / senior
* **Lifestyle Risk** → based on BMI & smoking habit
* **City Tier** → derived from predefined city mappings

This keeps the UI lightweight and avoids duplication of logic.

---

## ⚙️ How to Run Locally

### 1️⃣ Clone the repository

```bash
https://github.com/AshutoshKumar18/Insurance-premium-prediction-Using--Streamlit-FastAPI-and-Docker.git
cd insurance-premium-prediction
```

---

### 2️⃣ Run Backend (FastAPI)

```bash
cd backend
uvicorn app:app --reload
```

Backend will be available at:

```
http://127.0.0.1:8000
```

Swagger Docs:

```
http://127.0.0.1:8000/docs
```

---

### 3️⃣ Run Frontend (Streamlit)

```bash
cd frontend
streamlit run web_insurance.py
```

Frontend will be available at:

```
http://localhost:8501
```

---

## 🐳 Run Using Docker Compose (Recommended)

```bash
docker-compose up --build
```

* FastAPI → `http://localhost:8000`
* Streamlit → `http://localhost:8501`

---

---

## 📊 Output Example

* **Premium Category**: Low / Medium / High
* **Confidence Score**: Model confidence
* **Class Probabilities**: Probability distribution across classes

---

## 🧪 Tech Stack

**Python 3.10+**
**FastAPI**
**Streamlit**
**Scikit-learn**
**Pydantic**
**Docker**

---

## 🧠 Design Philosophy

> *UI handles interaction. Backend handles intelligence.*

This design ensures:

* Single source of truth for business logic
* Easy scalability


---

## 📌 Future Enhancements

* User authentication
* Prediction history
* Model monitoring & logging
* CI/CD pipeline
* Model versioning

---

## 👤 Author

**Ashutosh Kumar Ranjan**
Student | Machine Learning & Backend Enthusiast

---

⭐ If you find this project useful, feel free to star the repository!
