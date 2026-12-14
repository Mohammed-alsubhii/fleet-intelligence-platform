# Fleet & Operations Intelligence Platform 📊

End-to-End Data Engineering & Analytics Platform that consolidates scattered fleet and operations data from Excel files and APIs into a centralized **SQL Server** Data Warehouse using the **Medallion Architecture (Bronze → Silver → Gold)**.

## 🏗️ Architecture
```text
Excel (Fuel Data) ──┐
                    ├──> Python Ingest ──> Bronze (Raw) ──> dbt Silver ──> dbt Gold (Star Schema) ──> Power BI
Weather API ────────┘                         │                               │
                                              └──────── Apache Airflow Orchestration ─────────┘

 Tech Stack

· Languages: Python (Pandas, SQLAlchemy, PyODBC), SQL, DAX
· Database: SQL Server 2022 (Docker)
· Transformation: dbt (Data Build Tool) with Data Quality Tests
· Orchestration: Apache Airflow + Docker Compose
· Analytics: Power BI (Executive Dashboard)

 How to Run

1. docker compose up -d --build
2. Open Airflow: http://localhost:8080 (admin / admin)
3. Trigger DAG: fleet_intelligence_pipeline
4. Open Fleet_Intelligence_Report.pbix in Power BI Desktop

 Key Results

· Automated daily ELT pipeline replacing manual Excel work.
· 100% Data Quality validation via dbt tests before Gold layer.
· Star Schema (fact_fuel_usage, dim_vehicle, dim_site, dim_date) for scalable reporting.
· Interactive Power BI dashboard for fuel cost & consumption analysis.

🔗 Repository

https://github.com/Mohammed-alsubhii/fleet-intelligence-platform

<<<<<<< HEAD
 ## 📸 Screenshots
=======



>>>>>>> 58b642e11cf2eca173f79a8d38f744e6484a2e89

![Airflow DAG](screenshots/airflow_dag.png)
![Power BI](screenshots/powerbi_dashboard.png)
![dbt Logs](screenshots/dbt_logs.png)