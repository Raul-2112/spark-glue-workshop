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

silver = spark.read.parquet(source_path)

valid_sales = silver.filter(~F.col("is_cancelled")).filter(F.col("line_amount") > 0)

daily_sales = valid_sales.groupBy("invoice_date", "country").agg(
    F.countDistinct("invoice_no").alias("invoices"),
    F.countDistinct("customer_id").alias("customers"),
    F.sum("quantity").alias("units_sold"),
    F.round(F.sum("line_amount"), 2).alias("revenue"),
)

top_products = valid_sales.groupBy("stock_code", "description", "country").agg(
    F.sum("quantity").alias("units_sold"),
    F.round(F.sum("line_amount"), 2).alias("revenue"),
)

(
    daily_sales.write.mode("overwrite")
    .partitionBy("invoice_date")
    .parquet(f"{target_path.rstrip('/')}/daily_sales/")
)
top_products.write.mode("overwrite").parquet(f"{target_path.rstrip('/')}/top_products/")

job.commit()
