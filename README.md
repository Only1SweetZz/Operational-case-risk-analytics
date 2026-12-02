![Python](https://shields.io/badge/Python-3.11-blue)
![Scikit-Learn](https://shields.io/badge/Scikit--Learn-ML-orange)
![PowerBI](https://shields.io/badge/PowerBI-Dashboard-yellow)
![License](https://shields.io/badge/License-MIT-green)

# Operational Case Risk & Backlog Analytics

An end-to-end analytics project demonstrating synthetic data generation, predictive modeling, risk scoring, and operational reporting for a case management environment. The project illustrates how predictive analytics can help organizations identify high-risk cases, prioritize workloads, and support data-driven operational decision-making.

> **Disclaimer:** This project uses entirely synthetic data created for educational and portfolio purposes. It does not contain or represent any real government, taxpayer, customer, or organizational data.

---

## Project Overview

Organizations that manage large volumes of operational cases need to identify which cases are most likely to experience processing delays so they can allocate resources efficiently and reduce backlogs.

This project demonstrates an end-to-end analytics workflow by creating a realistic synthetic dataset, building a predictive machine learning model, and generating actionable insights that support operational decision-making.

The project demonstrates practical data analytics skills including:

* Synthetic data generation
* Exploratory data analysis
* Feature engineering
* Predictive modeling
* Risk scoring
* Data visualization
* Business reporting

## Contents

- [Project Overview](#project-overview)
- [Dashboard Preview](#dashboard-preview)
- [Business Problem](#business-problem)
- [Project Objectives](#project-objectives)
- [Project Status](#project-status)
- [Dataset Overview](#dataset-overview)
- [Synthetic Data Generation](#synthetic-data-generation)
- [Machine Learning Approach](#machine-learning-approach)
- [Model Evaluation](#model-evaluation)
- [Key Findings](#key-findings)
- [Risk Scoring Framework](#risk-scoring-framework)
- [Getting Started](#getting-started)
- [Repository Structure](#repository-structure)
- [Technology Stack](#technology-stack)
- [Skills Demonstrated](#skills-demonstrated)
- [Future Enhancements](#future-enhancements)
- [License](#license)

---

### Dashboard Preview

* **Dashboard Specification:** See [`dashboards/case_risk_dashboard_spec.md`](dashboards/case_risk_dashboard_spec.md) for the KPI layout, DAX measures, and visual wireframes.

> Screenshots of the Power BI dashboard, ROC curve, confusion matrix, and feature importance visualizations will be added as development progresses.

---

## Business Problem

Operational teams often process hundreds or thousands of active cases simultaneously. As workloads increase, organizations need a systematic way to identify high-risk cases before service levels are affected.

This project builds a predictive model that estimates the likelihood of case delays based on operational characteristics, allowing managers to prioritize resources, monitor workload trends, and improve overall efficiency.

---

## Project Objectives

The primary objectives of this project are to:

* Simulate realistic operational case management data
* Identify factors that contribute to processing delays
* Build an interpretable machine learning model
* Generate probability-based risk scores
* Support workload prioritization using data-driven insights
* Demonstrate an end-to-end analytics workflow suitable for portfolio presentation

---

## Project Status

### Completed

* Synthetic dataset generation
* Data preprocessing
* Logistic Regression model
* Model evaluation
* Risk score classification
* Power BI dashboard specification & DAX measures

### In Progress

* Power BI visual dashboard rendering
* Additional exploratory analysis

---

## Dataset Overview

The synthetic dataset contains **1,000 operational cases** with characteristics commonly found in case management environments.

| Column                 | Type     | Description                                   |
| ---------------------- | -------- | --------------------------------------------- |
| case_id                | String   | Unique case identifier                        |
| case_type              | Category | Case classification                           |
| case_age_days          | Integer  | Number of days the case has been open         |
| workload_complexity    | Integer  | Complexity rating (1–5)                       |
| agent_assigned         | Category | Assigned case handler                         |
| prior_contact_count    | Integer  | Previous customer interactions                |
| documentation_complete | Binary   | Whether required documentation is complete    |
| case_delay             | Binary   | Target variable indicating delayed processing |

---

## Synthetic Data Generation

Rather than generating completely random observations, the dataset is created using a transparent rule-based approach that models realistic operational behavior.

The probability of a delayed case increases when:

* Workload complexity is high
* Documentation is incomplete
* The case has remained open for a longer period
* Multiple previous contacts suggest unresolved issues

This approach creates meaningful relationships between variables while ensuring the dataset remains entirely synthetic.

Example scoring logic:

```text
risk_score =
(complexity × 0.25)
+ (case_age / 180 × 0.25)
+ (prior_contacts × 0.10)
+ ((1 - documentation_complete) × 0.30)
```

The resulting risk score is normalized into a probability that determines whether a case is classified as delayed, allowing the predictive model to learn interpretable relationships instead of fitting random noise.

---

## Machine Learning Approach

### Algorithm

**Logistic Regression**

Logistic Regression was selected because it is widely used for binary classification problems and produces interpretable probability estimates.

Advantages include:

* Interpretable coefficients
* Probability-based predictions
* Fast model training
* Strong baseline performance
* Suitable for operational decision support

### Features Used

| Feature                | Purpose                           |
| ---------------------- | --------------------------------- |
| documentation_complete | Measures documentation quality    |
| case_age_days          | Captures backlog aging            |
| workload_complexity    | Represents operational difficulty |
| prior_contact_count    | Indicates unresolved case history |
| agent_assigned         | Captures workload distribution    |

---

## Model Evaluation

The model is evaluated on a 20% held-out test split (`n = 200`, stratified) alongside 5-fold cross-validation (`Mean CV ROC-AUC: 0.69`):

* **Accuracy:** `0.65` (`65.0%`)
* **Precision:** `0.54` (`54.0%`)
* **Recall:** `0.61` (`61.0%`)
* **F1 Score:** `0.57` (`57.3%`)
* **ROC-AUC:** `0.69` (`69.2%` test / `74.0%` train)

These metrics reflect realistic, probabilistic operational casework behavior while prioritizing recall (`61.0%`) to catch high-risk delayed cases early.

---

## Key Findings

* **Documentation Completeness:** Strongest predictor of timely case resolution.
* **Backlog Aging:** Older cases consistently showed higher predicted delay risk.
* **Workload Complexity:** Higher complexity ratings significantly increased delay likelihood.
* **Repeat Contacts:** Cases requiring multiple previous contacts were more likely to remain unresolved.

---

## Risk Scoring Framework

Each case receives a predicted probability between **0.00** and **1.00**, grouped into actionable operational risk tiers:

| Risk Level | Score Range | Recommended Action             |
| ---------- | ----------- | ------------------------------ |
| Low        | 0.00 – 0.30 | Standard processing            |
| Medium     | 0.31 – 0.60 | Increased monitoring           |
| High       | 0.61 – 1.00 | Priority review and escalation |

---

## Getting Started

### Prerequisites

* Python 3.10+
* Git
* Jupyter Notebook or Google Colab
* Power BI Desktop (optional for dashboard development)

Install the required Python libraries:

```bash
pip install pandas numpy scikit-learn matplotlib seaborn jupyter
```

### Generate the Dataset

Clone the repository:

```bash
git clone https://github.com/Only1SweetZz/Operational-case-risk-analytics.git
cd Operational-case-risk-analytics
```
Generate the synthetic dataset:

```bash
python src/generate_dataset.py
```

### Train the Machine Learning Model

```bash
python notebooks/02_predictive_modeling.py
```

---

## Repository Structure

```text
Operational-case-risk-analytics/
├── dashboards/
│   └── case_risk_dashboard_spec.md   # Power BI KPI, DAX & layout specification
├── notebooks/
│   └── 02_predictive_modeling.py         # Logistic Regression training, evaluation & risk scoring
├── src/
│   └── generate_dataset.py               # Synthetic operational case dataset generator
├── CASE_STUDY.md                         # Executive business case study & operational narrative
├── LICENSE                               # MIT License
└── README.md                             # Project documentation
```

---

## Technology Stack

* **Languages & Libraries:** Python 3.11, Pandas, NumPy, Scikit-Learn, Matplotlib, Seaborn
* **BI & Reporting:** Power BI (DAX, KPI Wireframing)
* **Version Control:** Git, GitHub

---

## Skills Demonstrated
* Predictive Modeling (Logistic Regression), Feature Engineering, Risk Scoring & Thresholding, Synthetic Data Simulation, Executive KPI & DAX Design

---

## Future Enhancements

* Publish interactive Power BI `.pbix` report and dashboard screenshots
* Benchmark Logistic Regression against Random Forest and Gradient Boosted Trees
* Add automated unit tests for data generation and model pipeline validation

---

## License

This project is licensed under the MIT License — see the [`LICENSE`](LICENSE) file for details.
