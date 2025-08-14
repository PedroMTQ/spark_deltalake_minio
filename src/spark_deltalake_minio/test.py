from pyspark.sql import SparkSession
from delta import configure_spark_with_delta_pip

# ---------- Spark + Delta Lake session ----------
builder = SparkSession.builder \
    .appName("DeltaLakeWithMinIO") \
    .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension") \
    .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog") \
    .config("spark.hadoop.fs.s3a.endpoint", "http://localhost:9000") \
    .config("spark.hadoop.fs.s3a.access.key", "minioadmin") \
    .config("spark.hadoop.fs.s3a.secret.key", "minioadmin") \
    .config("spark.hadoop.fs.s3a.path.style.access", "true") \
    .config("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem")

spark = configure_spark_with_delta_pip(builder).getOrCreate()

# ---------- Create test data ----------
data = [("Alice", 34), ("Bob", 45), ("Cathy", 29)]
columns = ["name", "age"]

df = spark.createDataFrame(data, columns)

# ---------- Write to Delta Lake on MinIO ----------
bucket = "delta-lake"
path = f"s3a://{bucket}/people"

# Create bucket in MinIO using boto3 (optional, to avoid "No such bucket" error)
import boto3
s3 = boto3.client("s3",
    endpoint_url="http://localhost:9000",
    aws_access_key_id="minioadmin",
    aws_secret_access_key="minioadmin",
)
try:
    s3.create_bucket(Bucket=bucket)
except s3.exceptions.BucketAlreadyOwnedByYou:
    pass

df.write.format("delta").mode("overwrite").save(path)

# ---------- Read from Delta Lake on MinIO ----------
df_read = spark.read.format("delta").load(path)
df_read.show()

spark.stop()
