from pyspark.sql import SparkSession

from ingest import load_movies, load_ratings, load_users
from preprocess import (
    preprocess_ratings, preprocess_movies,
    explode_movies_by_genre, preprocess_users
)
from analytics import (
    avg_rating_per_movie, most_rated_movies,
    rating_by_genre, preferences_by_age_gender,
    top10_movies
)

from utils import (
    print_table,
    plot_top_movies,
    plot_genre_ratings,
    plot_age_gender_preferences,
    interpret_top_movies,
    interpret_genres,
    interpret_age_gender
)


# ============================
# Spark Init
# ============================
spark = SparkSession.builder \
    .appName("MovieLens Analytics") \
    .master("local[*]") \
    .getOrCreate()


# ============================
# LOAD DATA
# ============================
movies = load_movies(spark, "../data/movies.dat")
ratings = load_ratings(spark, "../data/ratings.dat")
users = load_users(spark, "../data/users.dat")


# ============================
# PREPROCESSING
# ============================
ratings = preprocess_ratings(ratings)
movies = preprocess_movies(movies)
users = preprocess_users(users)

movies_exploded = explode_movies_by_genre(movies)


# ============================
# ANALYTICS
# ============================
ratings_summary = avg_rating_per_movie(ratings)
top10 = top10_movies(ratings_summary)

top_genres = rating_by_genre(ratings, movies_exploded)
age_gender_prefs = preferences_by_age_gender(ratings, users)
most_rated = most_rated_movies(ratings)


# ============================
# REPORTS / TABLES / PLOTS
# ============================

# ---- TOP 10 MOVIES ----
print_table(top10, "Top-10 Movies")
plot_top_movies(top10, movies)
interpret_top_movies(top10)

# ---- GENRES ----
print_table(top_genres, "Ratings by Genre")
plot_genre_ratings(top_genres)
interpret_genres(top_genres)

# ---- AGE + GENDER ----
print_table(age_gender_prefs, "Preferences by Age and Gender")
plot_age_gender_preferences(age_gender_prefs)
interpret_age_gender(age_gender_prefs)


# ============================
# RAW SPARK OUTPUT (OPTIONAL)
# ============================
print("\n=== RAW SPARK OUTPUT ===")
print("🔟 Top-10 movies:")
top10.show(truncate=False)

print("🎬 Most rated movies:")
most_rated.show(20, truncate=False)

print("🎭 Top genres:")
top_genres.show(truncate=False)

print("👥 User preferences by age/gender:")
age_gender_prefs.show(truncate=False)


# ============================
# Shutdown
# ============================
spark.stop()
