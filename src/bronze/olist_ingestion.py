# Databricks notebook source
# MAGIC %md
# MAGIC # Bronze Layer: Data Ingestion Pipeline
# MAGIC **Project:** Brazilian E-Commerce Analytics (Olist)  
# MAGIC **Description:** Downloads raw datasets from Kaggle API via Pandas Bridge and saves them as Managed Delta Tables.

# COMMAND ----------
# 1. Install required dependencies
# MAGIC %pip install kaggle --quiet

# COMMAND ----------
import os
import pandas as pd
import pyspark.sql.functions as F

# Restart Python to ensure Kaggle library is loaded properly
dbutils.library.restartPython()

# COMMAND ----------
# 2. Secure Credentials Retrieval via Widgets (Safe for GitHub)
dbutils.widgets.text("KAGGLE_API_TOKEN", "Paste your token here")
os.environ['KAGGLE_API_TOKEN'] = dbutils.widgets.get("KAGGLE_API_TOKEN")

# COMMAND ----------
# 2.5 Create and use a dedicated database for our project
database_name = "olist_ecommerce"
spark.sql(f"CREATE DATABASE IF NOT EXISTS {database_name}")
spark.sql(f"USE {database_name}")

# COMMAND ----------
# 3. Download to Local Temporary Storage (Driver Node)
local_download_path = "/tmp/olist_raw"
os.makedirs(local_download_path, exist_ok=True)

print("Starting download from Kaggle API to local driver...")
!kaggle datasets download -d olistbr/brazilian-ecommerce -p {local_download_path} --unzip
print("Download completed!\n")

# COMMAND ----------
# 4. Ingest using Pandas Bridge to Spark (Bypassing DBFS restrictions)
tables_to_load = {
    "orders": "olist_orders_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "products": "olist_products_dataset.csv"
}

print("-" * 60)
for table_name, file_name in tables_to_load.items():
    print(f"Processing table: [ {table_name} ]...")
    
    local_csv_path = f"{local_download_path}/{file_name}"
    
    # STEP A: Read locally using Pandas (bypasses Spark local file restriction in CE)
    print("  -> Reading CSV via Pandas...")
    pdf = pd.read_csv(local_csv_path)
    
    # Clean up mixed types for Spark compatibility
    for col in pdf.select_dtypes(include=['object']).columns:
        pdf[col] = pdf[col].astype(str)
        
    # STEP B: Convert Pandas DataFrame to Spark DataFrame
    print("  -> Converting to Spark DataFrame...")
    df_raw = spark.createDataFrame(pdf)
    
    # STEP C: Audit Metadata Columns (Data Lineage best practice)
    df_bronze = (df_raw
                 .withColumn("ingestion_timestamp", F.current_timestamp())
                 .withColumn("source_file_name", F.lit(file_name)))
    
    # STEP D: Write as a Databricks Managed Table (Saves data permanently in the database)
    target_table_name = f"{database_name}.bronze_{table_name}"
    print(f"  -> Saving to Managed Delta Table: {target_table_name}...")
    
    (df_bronze.write
     .format("delta")
     .mode("overwrite")
     .saveAsTable(target_table_name))
    
    print("  -> Success!\n")

print("-" * 60)
print("BRONZE LAYER INGESTION PIPELINE SUCCESSFUL!")