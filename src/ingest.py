from pyspark.sql import SparkSession
from pyspark.sql.functions import split, col

def load_ratings(spark: SparkSession, path: str):
    raw = spark.read.text(path)

    return raw.select(
        split(col("value"), "::").getItem(0).cast("int").alias("UserID"),
        split(col("value"), "::").getItem(1).cast("int").alias("MovieID"),
        split(col("value"), "::").getItem(2).cast("float").alias("Rating"),
        split(col("value"), "::").getItem(3).cast("long").alias("Timestamp"),
    )

def load_users(spark: SparkSession, path: str):
    raw = spark.read.text(path)

    return raw.select(
        split(col("value"), "::").getItem(0).cast("int").alias("UserID"),
        split(col("value"), "::").getItem(1).alias("Gender"),
        split(col("value"), "::").getItem(2).cast("int").alias("Age"),
        split(col("value"), "::").getItem(3).cast("int").alias("Occupation"),
        split(col("value"), "::").getItem(4).alias("Zipcode"),
    )

def load_movies(spark: SparkSession, path: str):
    raw = spark.read.text(path)

    return raw.select(
        split(col("value"), "::").getItem(0).cast("int").alias("MovieID"),
        split(col("value"), "::").getItem(1).alias("Title"),
        split(col("value"), "::").getItem(2).alias("Genres"),
    )
