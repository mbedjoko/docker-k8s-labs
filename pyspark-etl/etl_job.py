import os
from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count


def resolve_input_path():
    env_path = os.getenv("INPUT_PATH")
    candidates = [
        env_path,
        "/opt/spark/data/input.csv",
        str(Path(__file__).resolve().parent / "data" / "input.csv"),
    ]

    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return candidate

    return candidates[0] or str(Path(__file__).resolve().parent / "data" / "input.csv")


def main():
    input_path = resolve_input_path()
    print(f"Reading input from: {input_path}")

    spark = SparkSession.builder.appName("simple-etl").getOrCreate()

    df = spark.read.option("header", True).option("inferSchema", True).csv(input_path)

    result = df.filter(col("amount") > 0) \
        .groupBy("category") \
        .agg(count("*").alias("num_records"))

    result.show(truncate=False)

    spark.stop()


if __name__ == "__main__":
    main()
