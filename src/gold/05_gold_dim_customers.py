# Databricks notebook source
# MAGIC %md
# MAGIC # Gold Layer: Dimension Table - Customer (Star Schema)
# MAGIC **Project:** Brazilian E-Commerce Analytics (Olist)  
# MAGIC **Description:** Creating a clean, distinct Customer dimension table for Power BI.

# COMMAND ----------
# MAGIC %md
# MAGIC ### TRANSFORM & LOAD
# MAGIC *Extracting distinct records from Silver and writing to Gold.*

# COMMAND ----------
%sql
USE olist_ecommerce;

# COMMAND ----------
%sql
CREATE OR REPLACE TABLE gold_dim_customers AS
SELECT DISTINCT
    customer_id,          -- Primary Key for the Fact Table relationship
    customer_unique_id,   -- Actual user identifier
    customer_city,
    customer_state
FROM silver_customers;