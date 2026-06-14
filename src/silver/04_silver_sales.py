# Databricks notebook source
# MAGIC %md
# MAGIC # Silver Layer: Domain - Sales
# MAGIC **Project:** Brazilian E-Commerce Analytics (Olist)  
# MAGIC **Description:** Enriching orders with item details and applying physical partitioning via PySpark.

# COMMAND ----------
# MAGIC %md
# MAGIC ### EXTRACT
# MAGIC *Load Bronze datasets required for the sales domain.*

# COMMAND ----------
import pyspark.sql.functions as F

df_bronze_orders = spark.table("olist_ecommerce.bronze_orders")
df_bronze_items = spark.table("olist_ecommerce.bronze_order_items")

# COMMAND ----------
# MAGIC %md
# MAGIC ### TRANSFORM
# MAGIC *Deduplicate, join, and prepare columns for physical partitioning.*

# COMMAND ----------
# Data Quality Check: Filter out invalid records
df_orders_clean = df_bronze_orders.filter(F.col("order_id").isNotNull())

# Drop duplicate lineage columns from items table to prevent name collision during join
df_items_clean = (df_bronze_items
                  .filter(F.col("order_id").isNotNull() & F.col("order_item_id").isNotNull())
                  .drop("ingestion_timestamp", "source_file_name"))

# INNER JOIN to match orders with their items
df_sales_joined = df_orders_clean.join(df_items_clean, on="order_id", how="inner")

# Transform schemas & extract partitioning keys
df_silver_sales = (
    df_sales_joined
    .withColumn("order_purchase_timestamp", F.to_timestamp("order_purchase_timestamp"))
    
    # Performance Optimization: Extracting partition keys
    .withColumn("purchase_year", F.year("order_purchase_timestamp"))
    .withColumn("purchase_month", F.month("order_purchase_timestamp"))
    
    # Audit Lineage
    .withColumn("silver_processing_timestamp", F.current_timestamp())
)

# COMMAND ----------
# MAGIC %md
# MAGIC ### LOAD
# MAGIC *Save with optimized Partitioning Strategy.*

# COMMAND ----------
(df_silver_sales.write
 .format("delta")
 .mode("overwrite")
 .partitionBy("purchase_year", "purchase_month")
 .saveAsTable("olist_ecommerce.silver_sales"))
