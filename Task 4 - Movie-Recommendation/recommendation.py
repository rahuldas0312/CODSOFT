import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
movies = pd.read_csv("movies.csv")

# Convert genres into numerical vectors
vectorizer = CountVectorizer()
genre_matrix = vectorizer.fit_transform(movies["Genre"])

# Calculate similarity between all movies
similarity = cosine_similarity(genre_matrix)

print("========== Movie Recommendation System ==========\n")

movie_name = input("Enter a movie name: ")

# Check if movie exists
if movie_name not in movies["Movie"].values:
    print("\nMovie not found.")
    print("Please choose a movie from the dataset.\n")

    print("Available Movies:\n")
    for movie in movies["Movie"]:
        print(movie)

else:

    # Find movie index
    movie_index = movies[movies["Movie"] == movie_name].index[0]

    # Get similarity scores
    similarity_scores = list(enumerate(similarity[movie_index]))

    # Sort by similarity
    sorted_movies = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    print("\nRecommended Movies:\n")

    count = 0

    for movie in sorted_movies:

        index = movie[0]

        # Skip the selected movie itself
        if movies.iloc[index]["Movie"] != movie_name:
            print(movies.iloc[index]["Movie"])
            count += 1

        if count == 5:
            break