# YouTube Sentiment Analysis Project

A Flask-based web application that performs sentiment analysis on YouTube video comments using machine learning and natural language processing (NLP). This project demonstrates the integration of a web framework with an ML pipeline to analyze real-world text data.

---

## 🚀 Features

- Input a YouTube video URL
- Fetch and process video comments
- Perform sentiment analysis on comments
- Display results through a Flask web interface
- Clean and modular project structure

---

## 🛠 Tech Stack

- **Programming Language:** Python  
- **Web Framework:** Flask  
- **Machine Learning / NLP:** Scikit-learn  
- **Data Processing:** Pandas, NumPy  
- **Frontend:** HTML, CSS (Flask Templates)  
- **Version Control:** Git, GitHub  

---

## 📂 Project Structure

YCSentimentAnalysis/
└── YoutubeCommentSentimentAnalysis/
├── app.py
├── classifier.py
├── views/
├── templates/
├── static/
├── data/
├── requirements.txt
└── test_input.txt




---

## ⚙️ Installation & Setup

1. **Clone the repository**
```bash
git clone https://github.com/aosafmohd/YouTube_Sentiment_Analysis.git
cd YouTube_Sentiment_Analysis


Create and activate a virtual environment

python -m venv venv
source venv/bin/activate     # On Windows: venv\Scripts\activate

Install dependencies

pip install -r requirements.txt


Run the application

python app.py


Open your browser and navigate to:

http://127.0.0.1:5000/
