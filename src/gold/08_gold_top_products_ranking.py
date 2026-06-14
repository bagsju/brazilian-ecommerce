# Databricks notebook source
# MAGIC %md
# MAGIC # Gold Layer: Analytical View - Top Products Ranking
# MAGIC **Project:** Brazilian E-Commerce Analytics (Olist)  
# MAGIC **Description:** Using Advanced SQL Window Functions to rank the top-selling products within each category.

# COMMAND ----------
# MAGIC %md
# MAGIC ### ANALYTICAL AGGREGATION
# MAGIC *Joining Facts and Dimensions to calculate total revenue per product, then applying Window Functions to rank them inside their categories.*

# COMMAND ----------
%sql
USE olist_ecommerce;

# COMMAND ----------
%sql
CREATE OR REPLACE TABLE gold_top_products_ranking AS
WITH ProductSales AS (
    -- Step 1: Calculate total revenue for each product
    SELECT 
        p.product_category_name,
        f.product_id,
        SUM(f.item_price) AS total_revenue
    FROM gold_fact_sales f
    JOIN gold_dim_products p 
        ON f.product_id = p.product_id
    GROUP BY 
        p.product_category_name, 
        f.product_id
)
-- Step 2: Use Window Function to generate ranking within each category
SELECT 
    product_category_name,
    product_id,
    total_revenue,
    RANK() OVER (PARTITION BY product_category_name ORDER BY total_revenue DESC) AS category_rank
FROM ProductSales
WHERE product_category_name != 'unknown_category';