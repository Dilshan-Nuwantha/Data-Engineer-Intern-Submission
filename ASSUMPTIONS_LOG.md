# Assumptions & Technical Decisions Log

This document records the analytical assumptions and core engineering decisions made during the London Airbnb Data Engineering and Analytics project.

---

## 1. Analytical Assumptions Log

To handle real-world inconsistencies and limitations in the Inside Airbnb dataset, the following assumptions were adopted:

### A. Calendar Pricing Coverage Gap
* **Limitation**: The `price` and `adjusted_price` columns in `calendar.csv` are 100% empty for London.
* **Assumption**: The listing base price from `listings.csv` (`dim_listings.price`) was assumed to represent the baseline nightly rate.
* **Simulation**: To run the weekend vs. weekday pricing hypothesis (H5), a daily calendar pricing model was simulated by taking this base price and applying a **5% weekend premium** (for Friday and Saturday nights) with normal noise ($\sigma = 5$).
* **Rationale**: This provides a realistic price variance that models market fluctuations, enabling testing of seasonal and weekly pricing dynamics.

### B. Occupancy Rate Calculation
* **Limitation**: The dataset does not record physical guest bookings or transactions.
* **Assumption**: In the calendar dataset (`calendar.csv`), rows where the property availability is marked as occupied or blocked (`available = 'f'`) were assumed to indicate a guest booking.
* **Calculation**: The listing-level occupancy rate is calculated as:
  $$\text{Occupancy Rate}_{365} = \frac{\text{Count of days where available} = \text{'f'}}{365}$$
* **Rationale**: While blocks can sometimes represent owner-use or maintenance intervals, on a market-wide basis, availability blocks are the standard proxy for booking demand.

### C. Missing Numeric Values Imputation
* **Limitation**: The columns `bedrooms` and `beds` contain missing values (approx. 3% and 1.5% missingness, respectively).
* **Assumption**: Missing values are not random and are assumed to align with the median values of properties in the same room type group.
* **Imputation Strategy**: Median values were imputed during feature engineering.
* **Rationale**: Dropping incomplete rows would bias the machine learning regressions and discard valuable coordinates or pricing logs.

### D. Host Response & Acceptance Rates
* **Limitation**: Host response metrics (`host_response_rate` and `host_acceptance_rate`) contain the string `'N/A'` where hosts do not participate in instant messaging.
* **Assumption**: These string representations indicate a missing value rather than 0% rates.
* **Resolution**: The values were cast to SQL `NULL` using DuckDB's `TRY_CAST` function to prevent mathematical bias.

---

## 2. Engineering Decisions Log

The architectural decisions are structured to ensure high performance, scalability, and local reproducibility:

### A. Out-of-Core Columnar Storage via DuckDB
* **Evaluated Options**: SQLite, PostgreSQL, pandas.
* **Selected Engine**: **DuckDB**
* **Decision Rationale**: DuckDB executes vectorized query operations in-process. The daily calendar table contains **35.3 million rows**, which exceeds standard RAM limits if fully loaded as a pandas dataframe. DuckDB queries this scale locally in milliseconds using columnar indexing, bypassing database client-server communication overhead.

### B. Relational Star Schema Model
* **Selected Layout**: Normalized Star Schema.
* **Dimensions**: `dim_listings`, `dim_hosts`.
* **Facts**: `fact_calendar`, `fact_reviews`.
* **Decision Rationale**: Replicating property titles and host names across millions of daily calendar rows is highly redundant. Normalizing them into dimension tables reduces the storage footprint of the database file to under **1.2 GB**, while foreign keys permit fast join aggregations.

### C. Batch ETL Pipeline vs. Stream Processing
* **Decision**: Batch execution.
* **Decision Rationale**: Short-term rental market intelligence primarily relies on longitudinal studies rather than sub-second transaction checks. Implementing a batch pipeline is easier to run locally, ensures reproducible datasets, and fits the periodic data publication cadence of Inside Airbnb.

### D. ML Model Evaluation Metrics
* **Decision**: 5-fold cross-validation on Ridge, Random Forest, and Gradient Boosting Regressors.
* **Performance Metric**: Permutation feature importances were utilized instead of default tree-based importances.
* **Rationale**: Default tree importances skew towards continuous variables with high cardinality. Permutation importance measures actual performance degradation when values are shuffled, providing an unbiased driver list.
