# Summary of Completed & Incomplete Work

This document provides a summary of the completed work items and the prioritization decisions behind incomplete work items for the technical assignment submission.

---

## 1. Summary: Completed Work

All core and advanced specifications of the technical assignment were implemented to a publication-grade standard:

### A. Data Ingestion, Profiling & Engineering (Standard: Production-Ready)
* **Ingestion**: Scalable load scripts using DuckDB. Loaded over **37.5 million records** (96k listings, 80k hosts, 35M availability calendars, 2M reviews) locally.
* **Cleaning**: Curated prices by stripping string symbols, standardized dates, and parsed host response rates.
* **Star Schema**: Normalized dimension tables (`dim_listings`, `dim_hosts`) and fact tables (`fact_calendar`, `fact_reviews`) linked by explicit primary and foreign keys.
* **Enrichment**: Formed a denormalized master view `enriched_listings` incorporating computed metrics: listing occupancy rates, host tenure, neighbourhood properties density, and estimated annual listing revenue.

### B. Analytical & Statistical Storytelling (Standard: High Rigour)
* **Descriptive EDA**: Profiling price distribution (skewness, median vs. mean pricing), room type shares, and host portfolio centralization tiers.
* **Hypothesis Testing**: Executed Welch's t-tests with Cohen's d effect sizes for H1, H2, H3, H5, and One-way ANOVA with Eta-squared ($\eta^2$) for H4. All results are checked for normality and heteroscedasticity.
* **Driver Analysis**: Fitted a log-linear OLS regression model ($\log(\text{price}) = \beta_0 + \sum \beta_j X_j + \epsilon$) to evaluate relative coefficient impacts alongside Variance Inflation Factor (VIF) collinearity diagnostics.

### C. Data Science & Machine Learning (Standard: Validation-Grade)
* **Regressors**: Trained and compared three regression families (L2 Regularized Ridge, Random Forest, Gradient Boosting) using 5-fold cross-validation.
* **Feature Importances**: Shuffled features in validation sets to calculate unbiased permutation feature importances.
* **Clustering**: Segmented listings into 4 distinct groups using K-Means and profiled profiles to establish stakeholder personas.
* **NLP Review Sentiment**: Standardized comment strings, matched positive/negative sentiment lexicons, calculated listing sentiment scores, and correlated scores with overall scores to confirm guest reviews align with numerical scores.

### D. Interface & Submission Reporting (Standard: Executive-Grade)
* **Dashboard**: Built a Streamlit application running on **port 8508** showing KPIs (listings count, average price, average rating, occupancy rate) along with interactive filters, histograms, scatter plots, and geospatial maps.
* **PDF Report**: Wrote an expanded 36-page report including relational schema diagrams, statistical test tables, regression diagnostics, and strategic suggestions.

---

## 2. Summary: Incomplete Work

The following items were intentionally left out to prioritize analytical depth, database speed, and local environment reproducibility:

### A. Cloud Ingestion & Data Warehousing (AWS Glue / S3 / Athena)
* **Omission**: Ingestion and warehousing pipelines were kept local (using a local database file) rather than deploying to cloud data nodes.
* **Prioritization Rationale**: Cloud platforms require active API credentials and cloud instance spending. Keeping the pipeline local using DuckDB ensures that the assessor can run the code instantly on a personal workstation without sharing AWS credentials or incurring costs.

### B. CI/CD Pipelines & Dockerization (GitHub Actions / Docker Compose)
* **Omission**: Kept setup to standard virtual environment activation rather than containerizing in Docker or writing GitHub Actions scripts.
* **Prioritization Rationale**: Given the scale of the calendar dataset (35 million rows), building a Docker image and copying raw CSVs inside a container increases setup time and storage footprint. Prioritizing clear setup steps in a virtual environment is simpler for a local evaluator.

### C. Advanced Sentiment Transformer Models (BERT / RoBERTa)
* **Omission**: Selected a rule-based lexicon sentiment scoring model instead of training a neural Transformer network.
* **Prioritization Rationale**: Standard deep-learning Transformer models require GPU acceleration to process 2 million guest comments in a reasonable timeframe. A lexicon matching approach runs on standard CPUs in seconds, providing a reliable proxy for guest feedback without hardware overhead.
