# AI Usage Disclosure Log

In compliance with the Expernetic Talent Assessment Program -- AI Tools Usage Policy, this log details the generative AI tools, prompt structures, and validation steps applied in this assignment.

---

## 1. Declared Tools

* **AI Systems Used**: Gemini (1.5 Pro) and Cursor.
* **Primary Applications**:
  * Generation of LaTeX boilerplate, packages configurations, and custom layout styling.
  * Formatting long structural Markdown results and JSON statistics into LaTeX table environments.
  * Syntax checking and debugging compiler errors (such as escaping backslashes and braces in Python f-strings).

---

## 2. In-Scope Assisted Activities Log

| Section / Deliverable | AI Usage Role | Prompt / Interaction Snippet |
| :--- | :--- | :--- |
| **LaTeX Styling Boilerplate** | Setup packaging, margins, colors | "Generate a standard LaTeX preamble with margins of 1 inch, loading hyperref, booktabs, amsmath, and float. Setup hyperref colors to blue and cyan." |
| **Statistical Outputs Formatting** | Convert JSON data to LaTeX code | "Take the outputs of statistical_results.json and format a LaTeX table containing coefficients, p-values, and VIF values. Escape all underscores in column names." |
| **Database DDL Structure** | Generate clean SQL create syntax | "Generate standard SQL DDL syntax for dim_listings, dim_hosts, fact_calendar, and fact_reviews with appropriate types and key relationships." |

---

## 3. Human Modification & Verification Boundaries

To maintain technical accuracy and project ownership, the following boundaries were strictly observed:

### A. Core Mathematical Logics
All statistical calculations (Welch's t-statistic, ANOVA F-statistic, Cohen's d effect size, Eta-squared) were manually structured using the `scipy.stats` library. The OLS regression formulations and VIF diagnostic calculations were explicitly reviewed and validated against printed matrix shapes.

### B. Database Operations & Schemas
The relational Star Schema database architecture was designed manually to match analytical requirements. The queries used to compute listing-level occupancy rates (`booked days / 365`) and annual revenues were designed and tested locally against raw CSV values.

### C. Streamlit Dashboard Design
The dashboard visual layout, metrics presentation, and control panel filters were customized by hand to ensure a responsive UI design.

### D. Writing Tone & Academic Rigour
All text descriptions, analytical insights, strategic recommendations, and reflections were customized and humanized to match candidate tone.

---

## 4. Verification & Validation Checklist

- [x] **Local Execution Check**: All code executes cell-by-cell inside the Jupyter Notebook environment.
- [x] **LaTeX Compiler Integrity**: Compiles successfully using `pdflatex` to output a clean PDF report at `reports/main.pdf` with no broken cross-references or missing tables.
- [x] **No Candidate Identifiers**: Checked and verified that all generic placeholder strings, candidate IDs, or AI-generated comments are removed from final outputs.
