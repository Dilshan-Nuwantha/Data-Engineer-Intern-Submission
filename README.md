# Talent Assessment Program -- Technical Assignment Submission
**Role**: Data Engineer Intern  
**Company**: Experne c (Pvt) Ltd  
**Candidate**: **Dilshan Wickramasingha**  
**Dataset**: Inside Airbnb London (Public)

---

## 1. Project Overview

This repository contains my submission for the Data Engineering and Analytics Project on London's short-term rental market. The project transforms raw rental listings, calendars, and review records (totaling over **37 million rows**) into a relational star schema database, performs statistical hypothesis testing, trains predictive machine learning models, executes guest reviews NLP sentiment profiling, and hosts an interactive Streamlit dashboard.

---

## 2. Deliverables Mapping Log

Below is the mapping checklist linking each required deliverable from the assignment guidelines to its location within this repository:

### A. Mandatory Deliverables
* **Source Code**:
  * Organized in notebooks (`notebooks/`) and clean modules (`src/`). Detailed in the **Directory Structure** section below.
* **Reproducibility Instructions**:
  * Step-by-step virtual environment setup, package installations, data download steps, and execution sequence. Located in the **Reproducibility Guide** section below.
* **Professional PDF Report**:
  * Compiled publication-grade PDF report (36 pages long). Located at [reports/main.pdf](file:///d:/Acadamic/Data-Engineering-Intern-Assignment/reports/main.pdf).
* **Assumptions & Decisions Log**:
  * Log detailing data cleaning, weekend price simulations, and engineering choices. Located at [ASSUMPTIONS_LOG.md](file:///d:/Acadamic/Data-Engineering-Intern-Assignment/ASSUMPTIONS_LOG.md).
* **Summary of Completed & Incomplete Work**:
  * Completed features (ETL, statistics, ML, clustering, NLP, dashboard) and incomplete cloud details with prioritization rationale. Located at [SUMMARY_WORK.md](file:///d:/Acadamic/Data-Engineering-Intern-Assignment/SUMMARY_WORK.md).
* **AI Usage Disclosure**:
  * Transparency log of generative tools, prompt details, and verification checklist. Located at [AI_DISCLOSURE.md](file:///d:/Acadamic/Data-Engineering-Intern-Assignment/AI_DISCLOSURE.md).

### B. Optional High-Value Deliverables
* **Jupyter Notebooks**:
  * Annotated notebooks detailing analytical pipelines. Located at `notebooks/02_dataset_familiarization.ipynb`, `notebooks/03_data_engineering.ipynb`, `notebooks/04_05_analysis.ipynb`, and `notebooks/06_07_machine_learning.ipynb`.
* **Interactive Dashboard**:
  * Streamlit web application showing KPI cards, pricing distributions, occupancy scatter plots, room type distributions, and geospatial maps. Code located at `src/dashboard.py`.

---

## 3. Directory Structure

The project files are organized as follows:

```text
Data-Engineering-Intern-Assignment/
│
├── ASSUMPTIONS_LOG.md        # Documented assumptions and database decisions
├── SUMMARY_WORK.md           # Summary of completed/incomplete work
├── AI_DISCLOSURE.md          # AI tools usage log and validation checklist
├── README.md                 # Project README and reproducibility guide
├── requirements.txt         # Project package requirements
│
├── data/
│   ├── raw/                 # Raw source CSV files (listings, calendar, reviews)
│   └── processed/           # Processed DuckDB relational database (airbnb_london.db)
│
├── notebooks/
│   ├── 02_dataset_familiarization.ipynb    # Ingestion profiles & metadata profiling
│   ├── 03_data_engineering.ipynb           # ETL cleaning and Star Schema loading
│   ├── 04_05_analysis.ipynb                # Hypothesis testing (H1-H5) & OLS regression
│   └── 06_07_machine_learning.ipynb        # Pricing models, K-Means & NLP sentiment
│
├── src/
│   └── dashboard.py         # Streamlit dashboard application source code
│
├── outputs/
│   ├── schema_report.csv    # Schema profile reports
│   ├── missing_values.csv   # Missing values summary
│   ├── statistical_results.json            # Hypothesis metrics & OLS coefficients
│   └── ml_results.json      # Model MAE/RMSE metrics & clustering profiles
│
└── reports/
    ├── main.tex             # LaTeX source code
    └── main.pdf             # Compiled 36-page PDF report
```

---

## 4. Reproducibility Guide

Follow these steps to run the ingestion pipeline, run analytics, open the dashboard, and compile the report.

### Step 1: Initialize Virtual Environment
Open a terminal in the project root directory and run the commands for your operating system:

**Windows PowerShell**:
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux / macOS**:
```bash
python -m venv venv
source venv/bin/activate
```

### Step 2: Install Libraries
Ensure your virtual environment is active, then install dependencies:
```bash
pip install -r requirements.txt
```

### Step 3: Position the Source Datasets
Place the Inside Airbnb London dataset files in the `data/raw/` directory:
1. `listings.csv`
2. `calendar.csv`
3. `reviews.csv`

### Step 4: Execute the Pipelines (Execution Order)
Execute the notebooks in sequence to run data ingestion, statistical testing, and machine learning models. You can execute them cell-by-cell inside Jupyter or run them directly from the command line using `nbconvert`:

```bash
# 1. Clean raw CSVs and build the Star Schema inside airbnb_london.db
jupyter nbconvert --to notebook --execute --inplace notebooks/02_dataset_familiarization.ipynb
jupyter nbconvert --to notebook --execute --inplace notebooks/03_data_engineering.ipynb

# 2. Run Welch's t-tests (H1, H2, H3, H5), ANOVA (H4), and OLS regression
jupyter nbconvert --to notebook --execute --inplace notebooks/04_05_analysis.ipynb

# 3. Train ML price predictors, segment with K-Means, and run review NLP sentiment
jupyter nbconvert --to notebook --execute --inplace notebooks/06_07_machine_learning.ipynb
```

### Step 5: Launch the Interactive Dashboard
To host the Streamlit dashboard app locally, run:
```bash
streamlit run src/dashboard.py
```
Open your browser and navigate to `http://localhost:8501` (or the port shown in the console) to explore metrics, price histograms, occupancy scatter plots, and maps.

### Step 6: Compile the LaTeX PDF Report
The report compiles using a Python compilation wrapper. Run the script followed by `pdflatex`:
```bash
# 1. Generate reports/main.tex using the outputs folder JSON values
python scratch/compile_report.py

# 2. Compile reports/main.tex twice to update the Table of Contents and links
pdflatex -output-directory=reports reports/main.tex
pdflatex -output-directory=reports reports/main.tex
```
The final PDF report will be written to `reports/main.pdf`.
