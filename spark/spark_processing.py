from pyspark.sql import SparkSession
from pyspark.sql.functions import sum
import os

# Create Spark session
spark = SparkSession.builder.appName("SportsAnalytics").getOrCreate()

# Get project base directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

input_file = os.path.join(BASE_DIR, "data", "clean_matches.csv")

# Load cleaned data
df = spark.read.csv(input_file, header=True, inferSchema=True)

# Aggregate total runs per player
top_players = df.groupBy("player_id") \
                .agg(sum("runs").alias("total_runs")) \
                .orderBy("total_runs", ascending=False)

print("Top Players by Total Runs:")
top_players.show()

spark.stop()