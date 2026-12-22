# Pipeline Integrity Intelligence Platform

An industrial data management and analytics project designed to support pipeline integrity monitoring, corrosion analysis, anomaly detection, and risk-based assessment using Oracle Database, SQL, PL/SQL, and Python.

## Project Overview

The Pipeline Integrity Intelligence Platform explores how database engineering and data analytics can be applied to industrial pipeline monitoring. It organizes pipeline and inspection data, analyzes corrosion trends, identifies potentially unusual readings, and generates comparative corrosion risk indicators.

## Technical Stack

- **Database:** Oracle Database 26ai
- **Database Programming:** SQL, PL/SQL
- **Data Analysis:** Python, Pandas, NumPy
- **Machine Learning:** Scikit-learn, Isolation Forest
- **Data Visualization:** Matplotlib
- **Data Formats:** CSV

## Database Engineering

Designed and implemented a relational database schema containing 8 core tables:

- PI_PIPELINES
- PI_SENSORS
- PI_CORROSION_READINGS
- PI_INSPECTIONS
- PI_MAINTENANCE
- PI_INCIDENTS
- PI_RISK_ASSESSMENTS
- PI_AUDIT_LOG

Database implementation includes:

- Primary key and foreign key relationships.
- Data integrity constraints.
- PL/SQL procedures, functions, and packages.
- Automated audit logging through database triggers.
- Indexing for frequently queried relationship columns.
- SQL queries for corrosion monitoring and data validation.

## Data Analytics & Machine Learning

Python-based analytical workflows were developed to explore pipeline corrosion behavior and identify readings that may require further investigation.

Key analytical capabilities:

- Corrosion rate analysis.
- Pipeline wall-thickness trend analysis.
- Statistical anomaly detection using Z-scores.
- Exploratory anomaly detection using Isolation Forest.
- Comparative corrosion risk screening.
- Pipeline-level analytical summaries.
- Visualization of corrosion trends and analytical results.

## Corrosion Risk Assessment

Developed a comparative screening model using normalized corrosion-rate and wall-thickness-loss indicators.

The model generates a relative priority score to help compare the four synthetic pipeline datasets and identify pipelines that warrant further investigation.

**Note:** The risk score is an exploratory analytical indicator, not an engineering failure probability or certified integrity assessment.

## Project Structure

```text
Pipeline-Integrity-Intelligence-Platform/
│
├── 01_Database/
│   ├── SQL schema scripts
│   ├── PL/SQL procedures and packages
│   ├── Database indexes and audit trigger
│   └── Synthetic database datasets
│
├── 02_Data_Analytics/
│   ├── Python analysis scripts
│   ├── Anomaly detection models
│   ├── Corrosion risk assessment
│   ├── CSV analytical outputs
│   └── Data visualization charts
│
└── README.md
```

## Data Disclaimer

This project uses synthetic industrial pipeline data for development, testing, and analytical demonstration. Machine learning outputs and risk scores are exploratory and have not been validated against real operational incidents or engineering inspection standards.

## Skills Demonstrated

Oracle Database | SQL | PL/SQL | Relational Database Design | Database Optimization | Python | Pandas | Scikit-learn | Machine Learning | Anomaly Detection | Data Analytics | Corrosion Analysis | Data Visualization

## Author

**Amna Alrufaidi**

Computer Science Graduate
