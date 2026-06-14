# Brazilian E-Commerce Data Pipeline (Olist)

## Project Overview
This project is an end-to-end Data Engineering pipeline built on **Databricks**. It processes the Olist Brazilian E-Commerce dataset using **PySpark** and follows the best practices of the **Medallion Architecture** (Bronze, Silver, Gold).

## Tech Stack
* **Cloud & Compute:** Databricks Community Edition
* **Processing:** PySpark, Pandas
* **Storage Format:** Delta Lake
* **Orchestration:** Databricks Jobs (Planned)
* **Version Control:** Git & GitHub

## Architecture (Medallion)
1. **🟫 Bronze Layer (Raw Data):** * Automated ingestion of raw CSV files directly from the Kaggle API.
   * Data is loaded into a Databricks local temporary storage using a Pandas-to-Spark bridge.
   * Saved as Managed Delta Tables in a dedicated `olist_ecommerce` database with lineage metadata (ingestion timestamp, source file name).
2. **⬜ Silver Layer (Cleaned & Conformed):** * *[Work in Progress]* - Data cleaning, deduplication, and schema enforcement.
3. **🟨 Gold Layer (Business Aggregations):** * *[Work in Progress]* - Business-level aggregations for BI reporting.

## How to Run
1. Clone this repository.
2. Generate a Kaggle API Token (`kaggle.json`).
3. Import the notebooks from the `src/` folder into your Databricks Workspace.
4. Run the Bronze pipeline and provide your Kaggle API token when prompted by the Databricks widget.