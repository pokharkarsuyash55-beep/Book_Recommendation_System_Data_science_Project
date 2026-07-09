# 📚 Book Recommendation System

A Hybrid Book Recommendation System developed using **Python, Machine Learning, and Streamlit**. The project recommends books using multiple recommendation techniques and provides an interactive web application for users.

---

## 🚀 Features

- 📖 Popularity-Based Recommendation
- 🤝 Collaborative Filtering
- 🧠 Content-Based Filtering
- 🔀 Hybrid Recommendation System
- 🔍 Search books by title
- 📊 Interactive Streamlit Dashboard
- 📈 Model comparison and evaluation

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Streamlit
- Pickle

---

## 📂 Project Structure

```
Book-Recommendation-System/
│
├── Book_Recommendation_Project.ipynb
├── stream_app.py
├── requirements.txt
├── README.md
├── model.zip
└── dataset.zip
```

---

## 📊 Dataset

The project uses the Book-Crossing Dataset consisting of:

- Books.csv
- Ratings.csv
- Users.csv

---

## 🤖 Recommendation Models

### 1. Popularity-Based Recommendation
Recommends books based on average rating and number of ratings.

### 2. Collaborative Filtering
Uses user-item interactions and cosine similarity to recommend similar books.

### 3. Content-Based Filtering
Uses TF-IDF Vectorization and Cosine Similarity based on book author and publisher.

### 4. Hybrid Recommendation
Combines Collaborative Filtering and Content-Based Filtering to improve recommendation quality.

---

## 📈 Model Comparison

| Model | Coverage | Personalization |
|--------|----------|-----------------|
| Popularity Based | 1.01% | Low |
| Collaborative Filtering | 0.45% | High |
| Content Based | High | Medium |
| Hybrid | High | High |

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/book-recommendation-system.git
```

Move into the project folder:

```bash
cd book-recommendation-system
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run stream_app.py
```

---

## 🌐 Deployment

The application is deployed using **Streamlit Community Cloud**.

Repository contains:

- stream_app.py
- requirements.txt
- model.zip
- dataset.zip

---

## 📷 Application Features

- View Top Popular Books
- Search Books
- Select Book from Dropdown
- Manual Book Search
- Hybrid Recommendations
- Model Comparison Dashboard

---

## 📌 Future Improvements

- Deep Learning Recommendation Models
- NLP-Based Book Similarity
- User Authentication
- Personalized User Profiles
- Real-time Recommendation Updates

---

## 👨‍💻 Author

**Suyash Pokharkar**

BCA Graduate | Aspiring Data Analyst & Data Scientist

Skills:
- Python
- SQL
- Machine Learning
- Power BI
- Tableau
- Streamlit

---

## 📜 License

This project is developed for educational and academic purposes.
