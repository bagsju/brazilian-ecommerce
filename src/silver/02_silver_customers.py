# Databricks notebook source
# MAGIC %md
# MAGIC # Silver Layer: Domain - Customer
# MAGIC **Project:** Brazilian E-Commerce Analytics (Olist)  
# MAGIC **Description:** Standardizing and cleaning customer records using PySpark.

# COMMAND ----------
# MAGIC %md
# MAGIC ### EXTRACT
# MAGIC *Read raw data from the Bronze layer.*

# COMMAND ----------
import pyspark.sql.functions as F

# Read the raw Bronze table
df_bronze_customers = spark.table("olist_ecommerce.bronze_customers")

# COMMAND ----------
# MAGIC %md
# MAGIC ### TRANSFORM
# MAGIC *Apply data quality rules and text standardization.*

# COMMAND ----------
df_silver_customers = (
    df_bronze_customers
    # Data Quality Check: Filter out missing primary keys
    .filter(F.col("customer_id").isNotNull() & F.col("customer_unique_id").isNotNull())
    
    # Text Cleaning
    .withColumn("customer_city", F.trim(F.lower(F.col("customer_city"))))
    .withColumn("customer_state", F.upper(F.trim(F.col("customer_state"))))
    
    # Audit Lineage
    .withColumn("bronze_ingestion_timestamp", F.col("ingestion_timestamp"))
    .withColumn("silver_processing_timestamp", F.current_timestamp())
    
    # Selecting schema
    .select(
        "customer_id", "customer_unique_id", "customer_city",
        "customer_state", "customer_zip_code_prefix",
        "bronze_ingestion_timestamp", "silver_processing_timestamp"
    )
)

# COMMAND ----------
# MAGIC %md
# MAGIC ### LOAD
# MAGIC *Save cleaned data into Managed Delta Table.*

# COMMAND ----------
(df_silver_customers.write
 .format("delta")
 .mode("overwrite")
 .saveAsTable("olist_ecommerce.silver_customers"))