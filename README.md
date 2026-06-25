# Spark Glue Workshop

Repositorio base para el workshop de AWS Glue, Spark y Athena usando el dataset Online Retail II.

## Estructura

```text
spark-glue-workshop/
├── README.md
├── .gitignore
├── data/
│   ├── online_retail_II.zip
│   ├── online_retail_II.xlsx
│   ├── online_retail_ii_2009_2010.csv
│   └── online_retail_ii_2010_2011.csv
├── scripts/
│   ├── prepare_csv.py
│   ├── job_bronze_to_silver.py
│   └── job_silver_to_gold.py
├── sql/
│   ├── create_athena_tables.sql
│   └── business_questions.sql
└── evidence/
```

## Datos esperados

Coloca en `data/` el archivo `online_retail_II.xlsx` o el ZIP original `online_retail_II.zip` antes de ejecutar la preparacion local.

```bash
python scripts/prepare_csv.py
```

El script genera:

- `data/online_retail_ii_2009_2010.csv`
- `data/online_retail_ii_2010_2011.csv`

## AWS Glue

Los jobs incluidos estan pensados para ejecutarse en AWS Glue con parametros de entrada:

- `--JOB_NAME`
- `--SOURCE_PATH`
- `--TARGET_PATH`

Ejemplo conceptual:

```bash
--SOURCE_PATH s3://<bucket>/bronze/online-retail-ii/
--TARGET_PATH s3://<bucket>/silver/online-retail-ii/
```

## Athena

Antes de ejecutar los SQL, reemplaza:

- `<database_name>` por el nombre de la base de datos en Athena/Glue Catalog.
- `<bucket_name>` por el bucket S3 del workshop.

Las evidencias del laboratorio se pueden guardar en `evidence/`.
