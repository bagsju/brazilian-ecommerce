# Databricks notebook source
# MAGIC %md
# MAGIC # Gold Layer: Fact Table - Sales (Star Schema)
# MAGIC **Project:** Brazilian E-Commerce Analytics (Olist)  
# MAGIC **Description:** Creating the central Fact table containing measurable metrics and foreign keys. Includes physical partitioning and Z-Order optimization.

# COMMAND ----------
# MAGIC %md
# MAGIC ### TRANSFORM & LOAD
# MAGIC *Creating the fact table with partitioning for query optimization.*

# COMMAND ----------
%sql
USE olist_ecommerce;

# COMMAND ----------
%sql
CREATE OR REPLACE TABLE gold_fact_sales
PARTITIONED BY (purchase_year, purchase_month)
AS
SELECT 
    -- Foreign Keys linking to Dimensions
    order_id,
    customer_id,
    product_id,
    seller_id,
    
    -- Facts / Measures
    price AS item_price,
    freight_value AS delivery_cost,
    (price + freight_value) AS total_order_value,
    
    -- Dates & Partition Columns
    order_purchase_timestamp,
    purchase_year,
    purchase_month
FROM silver_sales;

# COMMAND ----------
# MAGIC %md
# MAGIC ### PERFORMANCE TUNING
# MAGIC *Applying Z-Order clustering to co-locate related records and speed up BI queries.*

# COMMAND ----------
%sql
OPTIMIZE gold_fact_sales ZORDER BY (customer_id, product_id);