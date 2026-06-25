CREATE DATABASE IF NOT EXISTS <database_name>;

CREATE EXTERNAL TABLE IF NOT EXISTS <database_name>.silver_online_retail_ii (
  invoice_no string,
  stock_code string,
  description string,
  quantity int,
  invoice_ts timestamp,
  unit_price double,
  customer_id string,
  country string,
  is_cancelled boolean,
  line_amount double
)
PARTITIONED BY (invoice_date date)
STORED AS PARQUET
LOCATION 's3://<bucket_name>/silver/online-retail-ii/';

CREATE EXTERNAL TABLE IF NOT EXISTS <database_name>.gold_daily_sales (
  country string,
  invoices bigint,
  customers bigint,
  units_sold bigint,
  revenue double
)
PARTITIONED BY (invoice_date date)
STORED AS PARQUET
LOCATION 's3://<bucket_name>/gold/online-retail-ii/daily_sales/';

CREATE EXTERNAL TABLE IF NOT EXISTS <database_name>.gold_top_products (
  stock_code string,
  description string,
  country string,
  units_sold bigint,
  revenue double
)
STORED AS PARQUET
LOCATION 's3://<bucket_name>/gold/online-retail-ii/top_products/';

MSCK REPAIR TABLE <database_name>.silver_online_retail_ii;
MSCK REPAIR TABLE <database_name>.gold_daily_sales;
