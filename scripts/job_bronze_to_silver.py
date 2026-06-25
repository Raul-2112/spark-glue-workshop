import sys

from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from pyspark.sql import functions as F


args = getResolvedOptions(sys.argv, ["JOB_NAME", "SOURCE_PATH", "TARGET_PATH"])

sc = SparkContext()
glue_context = GlueContext(sc)
spark = glue_context.spark_session
job = Job(glue_context)
job.init(args["JOB_NAME"], args)

source_path = args["SOURCE_PATH"]
target_path = args["TARGET_PATH"]

bronze = spark.read.option("header", True).csv(source_path)

invoice_ts = F.coalesce(
    F.to_timestamp("InvoiceDate", "yyyy-MM-dd HH:mm:ss"),
    F.to_timestamp("InvoiceDate", "M/d/yyyy H:mm"),
    F.to_timestamp("InvoiceDate", "M/d/yy H:mm"),
)

silver = (
    bronze.select(
        F.trim(F.col("Invoice")).alias("invoice_no"),
        F.trim(F.col("StockCode")).alias("stock_code"),
        F.trim(F.col("Description")).alias("description"),
        F.col("Quantity").cast("int").alias("quantity"),
        invoice_ts.alias("invoice_ts"),
        F.col("Price").cast("double").alias("unit_price"),
        F.trim(F.col("Customer ID")).alias("customer_id"),
        F.trim(F.col("Country")).alias("country"),
    )
    .filter(F.col("invoice_no").isNotNull())
    .filter(F.col("stock_code").isNotNull())
    .withColumn("is_cancelled", F.col("invoice_no").startswith("C"))
    .withColumn("line_amount", F.col("quantity") * F.col("unit_price"))
    .withColumn("invoice_date", F.to_date("invoice_ts"))
)

(
    silver.write.mode("overwrite")
    .partitionBy("invoice_date")
    .parquet(target_path)
)

job.commit()
