# Movie-Recommendation-System

**Author:** Neev Ahirwar  
**Created by:** Neev Ahirwar (with Nikhil Verma & Piyush Dahat)  
**Core Objective:** Reduce decision fatigue and search time by providing relevant movie recommendations based on movie genres and descriptions.

# Description

## Overview

With thousands of movies available on streaming platforms, users often face choice overload—spending excessive time scrolling and feeling less satisfied with their selection.

This **Movie Recommendation System** aims to solve this problem by analysing movie features such as genres and plot descriptions to suggest similar movies, helping users discover relevant films more easily.

## Features & Architecture

* **Recommendation Technique:** Content-Based Filtering.
* **Text Processing:** TF-IDF (Term Frequency–Inverse Document Frequency).
* **Similarity Calculation:** Cosine Similarity.
* **Dataset:** Movie information stored in a CSV file.
* **Interface:** Streamlit-based web application.

## Data Entities

The proposed system design includes:

* **User:** Stores user details (`User_ID`, `Name`).
* **Movie:** Stores movie details (`Movie_ID`, `Movie_Name`, `Genre`).
* **Rating:** Stores movie ratings given by users (`Rating_ID`, `User_ID`, `Movie_ID`, `Rating`).

*Note: These are proposed design entities. The current prototype uses movie metadata from a CSV file and does not yet implement user accounts or a ratings database.*

## Tech Stack & Libraries

* **Programming Language:** Python.
* **Data Manipulation:** Pandas, NumPy.
* **Machine Learning:** Scikit-learn.
* **Frontend:** Streamlit.
* **Dataset Format:** CSV.

# Development Pipeline

* **Programming Fundamentals:** Python basics, variables, loops, functions, conditions, lists, dictionaries, tuples and sets.
* **Data Collection:** Preparing movie information, genres, ratings and descriptions.
* **Data Preprocessing:** Handling missing values, duplicate records and preparing text data.
* **Exploratory Data Analysis (EDA):** Analysing movie genres, ratings and dataset information.
* **Feature Construction:** Combining movie genres and plot descriptions into a single text feature.
* **TF-IDF Vectorization:** Converting movie descriptions into numerical vectors.
* **Cosine Similarity:** Measuring similarity between movies.
* **Recommendation Engine:** Ranking and suggesting movies similar to the selected title.
* **Frontend Development:** Building an interactive web interface using Streamlit.

# Future Enhancements

* Expand the movie dataset.
* Add user accounts and rating functionality.
* Implement Collaborative Filtering.
* Explore Hybrid Recommendation techniques.
* Improve the user interface and recommendation experience.

---

**Project Status:** Under Development

