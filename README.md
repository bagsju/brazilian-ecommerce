# Brazilian E-Commerce Data Engineering Pipeline (Olist)

![Data Engineering](https://img.shields.io/badge/Data%20Engineering-End--to--End-blue)
![Python](https://img.shields.io/badge/Python-3.8+-yellow)
![Apache Spark](https://img.shields.io/badge/Apache%20Spark-PySpark-orange)
![Databricks](https://img.shields.io/badge/Databricks-Delta%20Lake-red)
![SQL](https://img.shields.io/badge/SQL-Analytics-lightgrey)

## Project Overview
An End-to-End Data Engineering portfolio project that builds a highly scalable batch data pipeline using the **Medallion Architecture**. It extracts raw data from the Kaggle API (Olist dataset) and transforms it through Bronze, Silver, and Gold layers using a **Polyglot Data Engineering approach** (PySpark & SQL) inside **Databricks**.

The project is fully orchestrated via Databricks Asset Bundles (`databricks.yml`), making it production-ready for commercial Databricks Workspaces, while remaining compatible with the Community Edition.

## Architecture & Data Modeling

```mermaid
graph TD
    %% Define Styles
    classDef bronze fill:#cd7f32,stroke:#333,stroke-width:2px,color:#fff;
    classDef silver fill:#c0c0c0,stroke:#333,stroke-width:2px,color:#000;
    classDef gold fill:#ffd700,stroke:#333,stroke-width:2px,color:#000;
    classDef tool fill:#2b3137,stroke:#333,stroke-width:2px,color:#fff;
    classDef bi fill:#f2c811,stroke:#333,stroke-width:2px,color:#000;

    %% Nodes
    A[Kaggle API]:::tool -->|Python/Pandas| B(Bronze: Raw Tables):::bronze
    
    B -->|PySpark| C(Silver: Customers):::silver
    B -->|SQL| D(Silver: Products):::silver
    B -->|PySpark| E(Silver: Sales):::silver
    
    C -->|SQL| F(Gold: Dim Customers):::gold
    D -->|SQL| G(Gold: Dim Products):::gold
    E -->|SQL| H(Gold: Fact Sales):::gold
    
    F --> H
    G --> H
    
    H -->|SQL Window Functions| I(Gold: Analytical Views):::gold
    
    H -.->|Import| J[Power BI Desktop]:::bi
    I -.->|Import| J