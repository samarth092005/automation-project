# automation-project
Built an automated data pipeline to extract structured data (CSV/API), process and clean it using Python, store it in PostgreSQL, and generate basic analytical insights. The project is configuration-driven and demonstrates core data engineering and automation skills.

<img width="445" height="200" alt="image" src="https://github.com/user-attachments/assets/dc5eb3a4-6d29-4b14-acd7-f6a716d146fd" />

# 📦 Automation ETL Project

## 📌 Project Overview

This project is an **end-to-end ETL (Extract, Transform, Load) + Analysis pipeline** built using **Python, Pandas, and PostgreSQL**.

The goal of the project is to:

* Take raw input data (CSV)
* Clean and transform it into business-ready form
* Store it reliably in a database
* Generate meaningful analytical insights

This project focuses on **understanding data flow, debugging, and system design**, not just writing scripts.

---

## 🧠 Why This Project Was Built

In real-world data engineering and analytics:

* Data never comes clean
* Databases are mandatory
* Analysis depends on correct transformations
* Debugging is unavoidable

This project was created to **deeply understand**:

* How data flows from file → database → insights
* How small mistakes (column names, casing, configs) break systems
* How to systematically debug and verify each stage

---

## 🏗️ Project Architecture (High Level)

```
Raw CSV Data
   ↓
Extract (read data)
   ↓
Transform (clean + compute)
   ↓
Load (PostgreSQL)
   ↓
Analyze (SQL + Pandas)
```

This follows the **industry-standard ETL pipeline pattern**.

---

## 📁 Project Structure

```
automation_project/
│
├── config/
│   └── config.yaml          # Database & project configuration
│
├── src/
│   ├── extract.py           # Data extraction logic
│   ├── transform.py         # Data cleaning & transformation
│   ├── load.py              # Load data into PostgreSQL
│   ├── analyze.py           # Business analysis queries
│   └── status.py            # End-to-end project status checker
│
├── data/
│   └── orders.csv           # Raw input data
│
└── venv/                    # Virtual environment
```

---

## 🔹 Extract Stage

### What was done:

* Read CSV file using Pandas
* Convert raw file into a DataFrame

### Why:

* Most real systems ingest data from files, APIs, or streams
* This simulates real-world raw data ingestion

### Result:

* Successfully extracted **11 raw rows**

---

## 🔹 Transform Stage

### What was done:

* Cleaned inconsistent product names (e.g., `Charger` vs `charger`)
* Removed invalid / duplicate data
* Created a new computed column:

```python
Total_Amount = price * quantity
```

### Why:

* Raw data is not analysis-ready
* Business metrics require derived columns

### Result:

* Final clean dataset with **10 valid rows**
* Business-ready structure

---

## 🔹 Load Stage (PostgreSQL)

### What was done:

* PostgreSQL database configured
* Transformed data loaded into table: `raw_data`

### Why:

* Databases act as a **single source of truth**
* Required for scalable analytics and reporting

### Result:

```sql
SELECT COUNT(*) FROM raw_data;
→ 10 rows
```

---

## 🔹 Analysis Stage

### What was done:

Using SQL + Pandas:

1. **Total Revenue**

```sql
SUM("Total_Amount") → 324400
```

2. **Product-wise Revenue**
3. **Year-wise Revenue Trend**

### Why:

* This answers real business questions
* Converts raw data into decision-making insights

### Result:

* Total Revenue successfully calculated
* Analytical queries validated

---

## 🧪 Status Checker (`status.py`)

### Purpose:

To automatically verify:

* Config loading
* Extract logic
* Transform logic
* Database connection
* Loaded row count
* Analysis correctness

### Output Example:

```
PROJECT STATUS SUMMARY:
- Extract: ✅
- Transform: ✅
- Load: ✅
- Analyze: ✅
```

### Why this matters:

* Helps understand **where the project currently stands**
* Mimics real-world pipeline health checks

---

## 🧨 Errors Faced & Learnings

This project intentionally surfaced real issues:

* Column name mismatches (`Total_Amount` vs `total_amount`)
* PostgreSQL case sensitivity
* Database URL misconfiguration (`3@localhost` issue)
* Empty table after failed load

### Key Learning:

> Debugging is a **core skill** in data engineering — not an exception.

---

## ✅ What Has Been Achieved So Far

* ✔️ End-to-end ETL pipeline
* ✔️ PostgreSQL integration
* ✔️ Automated analysis
* ✔️ Robust debugging experience
* ✔️ Project health monitoring

This is a **strong foundation project**, not just a script.

---

## 🚀 Next Possible Enhancements (Future Scope)

* User-driven data input (upload CSV / form)
* Dynamic analysis based on user choice
* REST API or CLI interface
* Visualization dashboards
* Automated scheduling

---

## 🏁 Final Note

This project is intentionally kept **simple in features but deep in concepts**.
It focuses on **understanding data flow, system design, and errors**, which are far more valuable than surface-level complexity.

---

✍️ *Project maintained and iterated for deep learning and future expansion.*
