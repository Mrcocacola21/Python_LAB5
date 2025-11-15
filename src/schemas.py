from pyspark.sql.types import (
    StructType, StructField, IntegerType, StringType, FloatType, LongType
)

ratings_schema = StructType([
    StructField("UserID", IntegerType(), False),
    StructField("MovieID", IntegerType(), False),
    StructField("Rating", FloatType(), False),
    StructField("Timestamp", LongType(), False),
])

users_schema = StructType([
    StructField("UserID", IntegerType(), False),
    StructField("Gender", StringType(), True),
    StructField("Age", IntegerType(), True),
    StructField("Occupation", IntegerType(), True),
    StructField("Zipcode", StringType(), True),
])

movies_schema = StructType([
    StructField("MovieID", IntegerType(), False),
    StructField("Title", StringType(), True),
    StructField("Genres", StringType(), True),
])
