# Brazilian E-Commerce Data Engineering Pipeline (Olist)

![Data Engineering](https://img.shields.io/badge/Data%20Engineering-End--to--End-blue)
![Python](https://img.shields.io/badge/Python-3.8+-yellow)
![Apache Spark](https://img.shields.io/badge/Apache%20Spark-PySpark-orange)
![Databricks](https://img.shields.io/badge/Databricks-Delta%20Lake-red)
![SQL](https://img.shields.io/badge/SQL-Analytics-lightgrey)

## Project Overview
This project is an end-to-end Data Engineering pipeline built on **Databricks**. It processes the Olist Brazilian E-Commerce dataset using a **Polyglot Data Engineering approach** (PySpark & SQL) and follows the strict best practices of the **Medallion Architecture** (Bronze, Silver, Gold).

The project is fully orchestrated via Databricks Asset Bundles (`databricks.yml`), making it production-ready for commercial Databricks Workspaces, while being fully developed, tested, and compatible with the **Databricks Community Edition**.

---

## Tech Stack
* **Cloud & Compute:** Databricks Community Edition, Apache Spark cluster
* **Processing:** Python (Pandas, PySpark API), pure SQL
* **Storage Format:** Managed Delta Tables (ACID transactions, Time Travel)
* **Orchestration:** Databricks Asset Bundles (`databricks.yml`), Workflow DAGs
* **Version Control:** Git & GitHub

---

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
```
erDiagram
    gold_fact_sales {
        string order_id
        string customer_id FK
        string product_id FK
        string seller_id
        float item_price
        float delivery_cost
        float total_order_value
        timestamp order_purchase_timestamp
        int purchase_year
        int purchase_month
    }
    gold_dim_customers {
        string customer_id PK
        string customer_unique_id
        string customer_city
        string customer_state
    }
    gold_dim_products {
        string product_id PK
        string product_category_name
        float product_weight_g
        float product_length_cm
        float product_height_cm
        float product_width_cm
    }

    gold_dim_customers ||--o{ gold_fact_sales : "links via customer_id"
    gold_dim_products ||--o{ gold_fact_sales : "links via product_id"

*(Note: Power BI Dashboard screens will be uploaded here shortly)*

---

## Data Pipeline Stages (Medallion Architecture)

### 1. Bronze Layer (Raw Data Ingestion)
* **Automated Extraction:** Ingests raw CSV files directly from the Kaggle API.
* **Bridge Architecture:** Data is loaded into a Databricks local temporary storage using a **Pandas-to-Spark bridge**.
* **Storage:** Saved as Managed Delta Tables in a dedicated `olist_ecommerce` database with lineage metadata (ingestion timestamp, source file name).

### 2. Silver Layer (Cleaned & Conformed Data)
* **Data Cleaning & Deduplication:** Standardized text fields (lowercase/trimming) and handled missing values using `COALESCE`.
* **Schema Enforcement:** Resolved source schema typos and cast string dates to Timestamps.
* **Transformations:** Performed `INNER JOIN` between orders and items, and resolved duplicate lineage column names.

### 3. Gold Layer (Business Aggregations & Star Schema)
* **Star Schema Design:** Created distinct dimension dictionaries (`gold_dim_customers`, `gold_dim_products`) and a centralized Fact Table (`gold_fact_sales`) for BI reporting.
* **Performance Tuning:** Fact table is physically partitioned by year/month and optimized using Z-Order clustering (`OPTIMIZE ... ZORDER BY`).
* **Advanced Analytics:** Implemented a reporting view using SQL Window Functions (`RANK() OVER`) to rank top-selling products per category.

---

## How to Run
1. Clone this repository.
2. Generate a Kaggle API Token (`kaggle.json`).
3. Import the notebooks from the `src/` folder into your Databricks Workspace.
4. Run the Bronze pipeline and provide your Kaggle API token when prompted by the **Databricks widget** at the top of the notebook.
5. Run the Silver and Gold notebooks sequentially (or trigger via the `databricks.yml` bundle if on commercial Databricks).