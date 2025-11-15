from pyspark.sql import DataFrame
from pyspark.sql.functions import avg, count, col, desc

def avg_rating_per_movie(ratings: DataFrame) -> DataFrame:
    return ratings.groupBy("MovieID").agg(
        avg("Rating").alias("avg_rating"),
        count("*").alias("votes")
    )

def most_rated_movies(ratings: DataFrame) -> DataFrame:
    return ratings.groupBy("MovieID") \
        .agg(count("*").alias("votes")) \
        .orderBy(desc("votes"))

def rating_by_genre(ratings: DataFrame, movies_genres: DataFrame) -> DataFrame:
    df = ratings.join(movies_genres, "MovieID")
    return df.groupBy("Genre").agg(
        avg("Rating").alias("avg_rating"),
        count("*").alias("votes")
    )

def preferences_by_age_gender(ratings: DataFrame, users: DataFrame) -> DataFrame:
    df = ratings.join(users, "UserID")
    return df.groupBy("Age", "Gender").agg(
        avg("Rating").alias("avg_rating"),
        count("*").alias("votes")
    )

def top10_movies(ratings_summary: DataFrame) -> DataFrame:
    return ratings_summary.filter(col("votes") > 100) \
        .orderBy(desc("avg_rating")) \
        .limit(10)
