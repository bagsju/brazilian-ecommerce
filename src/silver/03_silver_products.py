# Databricks notebook source
# MAGIC %md
# MAGIC # Silver Layer: Domain - Product
# MAGIC **Project:** Brazilian E-Commerce Analytics (Olist)  
# MAGIC **Description:** Cleaning products dataset and fixing source typos using Pure SQL.

# COMMAND ----------
# MAGIC %md
# MAGIC ### EXTRACT & ENVIRONMENT SETUP

# COMMAND ----------
%sql
USE olist_ecommerce;

# COMMAND ----------
# MAGIC %md
# MAGIC ### TRANSFORM & LOAD (SQL Idempotent Ingestion)
# MAGIC *Using COALESCE to handle missing values and renaming columns to fix source typos.*

# COMMAND ----------
%sql
CREATE OR REPLACE TABLE silver_products AS
SELECT 
    product_id,
    
    -- TRANSFORM: Text cleaning & NULL handling
    COALESCE(LOWER(TRIM(product_category_name)), 'unknown_category') AS product_category_name,
    
    -- TRANSFORM: Numeric NULL handling & fixing original typos ('lenght' -> 'length')
    COALESCE(product_name_lenght, 0) AS product_name_length,
    COALESCE(product_description_lenght, 0) AS product_description_length,
    COALESCE(product_photos_qty, 0) AS product_photos_qty,
    
    COALESCE(product_weight_g, 0) AS product_weight_g,
    COALESCE(product_length_cm, 0) AS product_length_cm,
    COALESCE(product_height_cm, 0) AS product_height_cm,
    COALESCE(product_width_cm, 0) AS product_width_cm,
    
    -- AUDIT LINEAGE
    ingestion_timestamp AS bronze_ingestion_timestamp,
    CURRENT_TIMESTAMP() AS silver_processing_timestamp

FROM bronze_products

-- DATA QUALITY CHECK
WHERE product_id IS NOT NULL;