from pyspark.sql import DataFrame
from pyspark.sql.functions import from_unixtime, split, explode, col

def preprocess_ratings(df: DataFrame) -> DataFrame:
    return df.withColumn("Datetime", from_unixtime(col("Timestamp")))

def preprocess_movies(df: DataFrame) -> DataFrame:
    return df.withColumn("Genre", split(col("Genres"), "\|"))

def explode_movies_by_genre(df: DataFrame) -> DataFrame:
    return df.withColumn("Genre", explode(col("Genre")))

def preprocess_users(df: DataFrame) -> DataFrame:
    return df.na.drop(subset=["UserID"])
