# Databricks notebook source
# MAGIC %md
# MAGIC # Gold Layer: Dimension Table - Product (Star Schema)
# MAGIC **Project:** Brazilian E-Commerce Analytics (Olist)  
# MAGIC **Description:** Creating a clean, distinct Product dimension table for Power BI.

# COMMAND ----------
# MAGIC %md
# MAGIC ### TRANSFORM & LOAD

# COMMAND ----------
%sql
USE olist_ecommerce;

# COMMAND ----------
%sql
CREATE OR REPLACE TABLE gold_dim_products AS
SELECT DISTINCT
    product_id,           -- Primary Key
    product_category_name,
    product_weight_g,
    product_length_cm,
    product_height_cm,
    product_width_cm
FROM silver_products;