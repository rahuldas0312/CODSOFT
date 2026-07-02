# Task 4 — Movie Recommendation System

A content-based movie recommendation system that suggests similar movies based on shared genres using **cosine similarity**.

## Overview

Given a movie title from the dataset, the system finds the top 5 most similar movies by comparing genre vectors. Movies with overlapping genres receive higher similarity scores.

## Features

- Genre-based movie similarity using `CountVectorizer`
- Cosine similarity ranking across the full catalog
- Top 5 recommendations per query
- Helpful error handling with a list of available movies when input is not found

## Requirements

- Python 3.7 or higher
- pandas
- scikit-learn

## Installation

```bash
pip install -r requirements.txt
```

## How to Run

```bash
python recommendation.py
```

Make sure `movies.csv` is in the same directory as `recommendation.py`.

## Example Interaction

```
========== Movie Recommendation System ==========

Enter a movie name: Avengers

Recommended Movies:

Iron Man
Captain America
Batman Begins
The Dark Knight
John Wick
```

## Dataset

`movies.csv` contains movie titles and their genres:

| Column | Description |
|--------|-------------|
| `Movie` | Movie title |
| `Genre` | Space-separated genre tags (e.g., `Action Superhero`) |

## How It Works

1. **Vectorization** — Movie genres are converted into numerical vectors using `CountVectorizer`.
2. **Similarity matrix** — Pairwise cosine similarity is computed across all movies.
3. **Recommendation** — For the selected movie, similar titles are sorted by score and the top 5 (excluding the input movie) are returned.

## Project Structure

```
Task 4 - Movie-Recommendation/
├── recommendation.py    # Recommendation engine
├── movies.csv           # Movie and genre dataset
├── requirements.txt     # Python dependencies
└── README.md
```
