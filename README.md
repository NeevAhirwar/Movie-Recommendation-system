# 🎬 CineMatch – Movie Recommendation System

A content-based movie recommendation web application developed using Python, Pandas, Scikit-learn, and Streamlit. CineMatch helps users discover movies similar to a movie they already know or enjoy.

The system analyses movie genres and plot descriptions to identify similarities and generate relevant movie recommendations.

---

## 📌 Project Overview

Choosing a movie from a large collection can sometimes become confusing and time-consuming. Users often need to browse multiple titles, compare genres, and read descriptions before deciding what to watch.

CineMatch aims to simplify this process by providing movie recommendations based on the content of a selected movie.

The project uses **Content-Based Filtering**, where movie information is processed and compared to identify similar movies.

The application uses TF-IDF vectorization to convert movie descriptions into numerical representations and Cosine Similarity to measure the similarity between movies.

---

## ✨ Features

- **Movie Recommendations:** Suggests movies similar to a movie selected by the user.
- **Content-Based Filtering:** Uses movie genres and plot overviews to identify related movies.
- **TF-IDF Vectorization:** Converts textual movie information into numerical vectors.
- **Cosine Similarity:** Calculates similarity between movies.
- **Movie Search:** Allows users to find a movie by entering its title.
- **Released Movies:** Uses released movie records for generating recommendations.
- **Upcoming Movies:** Maintains a separate collection of upcoming movies.
- **Dataset Analysis:** Provides information about the movie dataset.
- **Interactive Web Interface:** Provides a browser-based interface developed using Streamlit.

---

## 🧠 Recommendation Methodology

CineMatch follows a content-based recommendation approach.

The recommendation process consists of the following steps:

### 1. Dataset Collection

Movie information is stored in a CSV file named `movies.csv`.

The dataset contains attributes such as:

- Movie ID
- Movie Title
- Industry
- Genre
- Release Year
- Rating
- Language
- Overview
- Country
- Release Status
- Release Date

### 2. Data Preprocessing

The dataset is loaded using Pandas.

Preprocessing includes:

- Removing duplicate records.
- Cleaning column names.
- Handling missing text values.
- Separating released and upcoming movies.
- Preparing movie information for text processing.

### 3. Feature Construction

The genre and overview of each released movie are combined into a single text field called `tags`.

This provides a combined textual representation of each movie.

### 4. TF-IDF Vectorization

TF-IDF stands for Term Frequency–Inverse Document Frequency.

It converts the combined movie descriptions into numerical vectors. It gives importance to words based on their frequency in a movie description and their occurrence across the dataset.

### 5. Cosine Similarity

Cosine Similarity is used to calculate the similarity between the TF-IDF vectors of movies.

It measures how closely the textual features of two movies are related.

### 6. Recommendation Generation

When a user selects a movie:

1. The system identifies the selected movie.
2. It retrieves the corresponding similarity scores.
3. Other movies are sorted according to their similarity scores.
4. The selected movie is excluded from the results.
5. The most similar movies are displayed as recommendations.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Dataset loading and preprocessing |
| NumPy | Numerical computing |
| Scikit-learn | TF-IDF and Cosine Similarity |
| Streamlit | Web application interface |
| CSV | Movie dataset storage |
| Git & GitHub | Version control and project hosting |
| VS Code | Development environment |

---

## 📂 Project Structure

```text
Movie_Recommendatio_system/
│
├── app.py                  # Streamlit web application
│
├── recommender.py          # Movie recommendation engine
│
├── movies.csv              # Movie dataset
│
├── requirements.txt        # Required Python libraries
│
├── README.md               # Project documentation
│
└── .gitignore              # Files excluded from Git
```

---

## ⚙️ Installation and Setup

Follow these steps to run CineMatch on your local computer.

### Prerequisites

Make sure you have installed:

- Python 3.10 or above
- Visual Studio Code (or another Python editor)
- Git

### Step 1: Clone the Repository

Open your terminal and run:

```bash
git clone https://github.com/NeevAhirwar/Movie-Recommendation-system.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Movie-Recommendation-system
```

### Step 3: Create a Virtual Environment

```bash
python3 -m venv .venv
```

### Step 4: Activate the Virtual Environment

For macOS and Linux:

```bash
source .venv/bin/activate
```

For Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 6: Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your default browser.

If it does not open automatically, visit:

```text
http://localhost:8501
```

---

## 📦 Requirements

The project uses the following Python libraries:

```text
pandas
numpy
scikit-learn
streamlit
```

These dependencies are listed in `requirements.txt`.

---

## 📊 Dataset Information

The project uses a locally stored CSV dataset containing movie information from Indian and international cinema.

The dataset includes movie titles, genres, release years, ratings, languages, descriptions, and release information.

The CSV-based approach allows the application to load movie records locally without depending on an external movie database or online movie API.

Upcoming movie records are maintained separately from released movies so that unreleased titles are not included in the recommendation calculation.

---

## 🔍 Type of Recommendation System

**Content-Based Filtering**

CineMatch uses content-based filtering rather than collaborative filtering.

The system compares the descriptive features of movies instead of relying on user ratings, watch history, or feedback from a community of users.

This makes it suitable for a small academic project with a locally maintained movie dataset.

---

## ⚠️ Current Limitations

- Recommendations depend on the quality and availability of movie descriptions.
- The system does not currently learn individual user preferences from personal watch history.
- It does not use collaborative filtering.
- Recommendations may favour movies with similar genres and plot descriptions.
- The system is designed as an academic prototype rather than a large-scale commercial recommendation platform.

---

## 🚀 Future Improvements

The project can be enhanced further by introducing:

- A larger and more diverse movie dataset.
- Movie poster integration.
- Advanced search and genre-based filtering.
- User accounts and personal watchlists.
- User ratings and feedback.
- Collaborative filtering.
- Hybrid recommendation techniques.
- Improved recommendation ranking.
- Deployment on a public hosting platform.

---

## 🎯 Learning Outcomes

Through this project, I aim to understand and implement:

- Python programming and file handling.
- Data preprocessing using Pandas.
- Exploratory Data Analysis (EDA).
- Text processing and feature extraction.
- TF-IDF vectorization.
- Cosine Similarity.
- Content-based recommendation algorithms.
- Building interactive applications using Streamlit.
- Version control using Git and GitHub.

---

## 👨‍💻 Project Information

**Project Name:** CineMatch – Movie Recommendation System

**Project Type:** B.Tech Mini Project

**Department:** Computer Science and Engineering (AI & ML)

**Institution:** Lakshmi Narain College of Technology (LNCT), Bhopal

**Academic Year:** 2026–27

**Developed By:** Neev Ahirwar, Nikhil Verma, and Piyush Dahat

---

## 📚 References

- [Scikit-learn Documentation](https://scikit-learn.org/stable/)
- [TF-IDF Vectorizer Documentation](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html)
- [Cosine Similarity Documentation](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- Recommender Systems Handbook – Francesco Ricci, Lior Rokach, and Bracha Shapira.

---

**CineMatch – Discover Movies Beyond Your Search.** 🍿