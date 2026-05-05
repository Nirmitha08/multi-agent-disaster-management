# 🏥 Autonomous Multi-Agent Hospital Resource Negotiation System

## 📌 Overview
This project is an **AI-driven multi-agent system** designed to manage critical hospital resources during flood situations. It enables **real-time, intelligent allocation of power, water, and emergency capacity** across multiple hospitals based on demand, priority, and environmental conditions.

---

## 🚨 Problem Statement
During floods, hospitals face:
- Limited power supply  
- Water shortages  
- Increased emergency cases  

Traditional systems fail to dynamically distribute resources. This project solves that using **autonomous agents and real-time data**.

---

## 🤖 Solution
- Each hospital is modeled as an **independent agent**
- A central grid agent manages **resource distribution**
- System uses:
  - **Real-time weather data**
  - **Priority-based allocation**
  - **AI/ML demand prediction**

---

## ⚙️ Key Features

### 🔹 Multi-Agent Architecture
- Hospital agents calculate demand
- Grid agent allocates resources based on priority

### 🔹 Real-Time Data Integration
- Weather data (rainfall, temperature) via API
- Demand dynamically updates

### 🔹 Resource Allocation
- Power (kW)
- Water (Liters/hour)
- Emergency load (patients/hour)

### 🔹 Deficit Detection
- Identifies shortages instantly

### 🔹 AI Demand Prediction
- Linear Regression model
- Predicts next-hour power demand

### 🔹 Visualization Dashboard
- Demand vs Allocation charts  
- Resource deficit metrics  
- Alerts & logs  
- Heatmap of hospital stress  
- Rainfall trend graph  

---

## 🧠 How It Works

1. Fetch real-time weather data  
2. Hospitals compute demand  
3. Assign priority scores  
4. Grid allocates resources  
5. System calculates deficits  
6. ML predicts future demand  
7. Dashboard visualizes results  

---

## 📊 Technologies Used

- Python  
- Streamlit  
- Pandas  
- Scikit-learn  
- Folium (maps & heatmap)  
- OpenWeather API  

---

## 📁 Project Structure
project/
│
├── app.py # Main Streamlit app
├── agents.py # Hospital & Grid agents
├── simulation.py # Core simulation logic
├── data_fetch.py # Weather API integration
├── train_model.py # ML model training
├── data.csv # Training dataset
├── report.pdf # Project documentation
└── README.md


---



