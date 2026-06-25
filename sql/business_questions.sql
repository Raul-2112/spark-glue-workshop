-- 1. Ventas por pais
SELECT
  country,
  ROUND(SUM(revenue), 2) AS total_revenue,
  SUM(invoices) AS total_invoices,
  SUM(units_sold) AS total_units
FROM <database_name>.gold_daily_sales
GROUP BY country
ORDER BY total_revenue DESC;

-- 2. Tendencia mensual de ingresos
SELECT
  DATE_TRUNC('month', invoice_date) AS month,
  ROUND(SUM(revenue), 2) AS total_revenue
FROM <database_name>.gold_daily_sales
GROUP BY DATE_TRUNC('month', invoice_date)
ORDER BY month;

-- 3. Top 10 productos por ingresos
SELECT
  stock_code,
  description,
  ROUND(SUM(revenue), 2) AS total_revenue,
  SUM(units_sold) AS total_units
FROM <database_name>.gold_top_products
GROUP BY stock_code, description
ORDER BY total_revenue DESC
LIMIT 10;

-- 4. Clientes unicos por pais y dia
SELECT
  invoice_date,
  country,
  customers
FROM <database_name>.gold_daily_sales
ORDER BY invoice_date, country;

-- 5. Facturas canceladas en silver
SELECT
  country,
  COUNT(DISTINCT invoice_no) AS cancelled_invoices
FROM <database_name>.silver_online_retail_ii
WHERE is_cancelled
GROUP BY country
ORDER BY cancelled_invoices DESC;
