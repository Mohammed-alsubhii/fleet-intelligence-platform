# Fleet & Operations Intelligence Platform 🚚📊

End-to-End Data Engineering & Analytics Platform that consolidates scattered fleet data (Excel + APIs) into a centralized SQL Server Data Warehouse using **Medallion Architecture (Bronze → Silver → Gold)**.

## 🏗️ Architecture
- **Sources:** Excel (Fuel Data) + Open-Meteo API (Weather Data)
- **Ingestion (Bronze):** Python (Pandas, SQLAlchemy, PyODBC)
- **Transformation (Silver & Gold):** dbt (Cleaning + Star Schema + Data Quality Tests)
- **Orchestration:** Apache Airflow + Docker Compose
- **Analytics:** Power BI (DAX Executive Dashboard)

## 🛠️ Tech Stack
- **Languages:** Python, SQL, DAX
- **Database:** SQL Server 2022
- **Tools:** dbt, Apache Airflow, Docker, Power BI, Git

## ⚙️ How to Run
1. `docker compose up -d --build`
2. Open Airflow: `http://localhost:8080` (admin / admin)
3. Trigger DAG: `fleet_intelligence_pipeline`
4. Open `Fleet_Intelligence_Report.pbix` in Power BI Desktop

## 📈 Key Results
- Automated daily ELT pipeline replacing manual Excel work.
- 100% Data Quality validation via dbt tests before Gold layer.
- Star Schema (`fact_fuel_usage`, `dim_vehicle`, `dim_site`, `dim_date`) for scalable reporting.
- Interactive Power BI dashboard for fuel cost & consumption analysis.

## 🔗 Repository
https://github.com/Mohammed-alsubhii/fleet-intelligence-platform

## 📸 Screenshots
![Airflow DAG]
<img width="1919" height="861" alt="airflow_dag" src="https://github.com/user-attachments/assets/90acb9ca-f966-4946-a988-a914e8903317" />
![dbt Logs]
<img width="1620" height="1046" alt="dbt_logs" src="https://github.com/user-attachments/assets/37ac6d1f-d86b-4c0e-9830-5acaa95fef3e" />
![Power BI Dashboard]
<img width="1162" height="660" alt="powerbi_dashboard" src="https://github.com/user-attachments/assets/585348cd-abb9-4586-b919-ca6428a6cb5e" />

