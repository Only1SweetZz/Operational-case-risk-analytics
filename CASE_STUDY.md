# Case Study: Simulated Federal Case Risk Analytics System

## Predictive Modeling & Operational Prioritization Using Synthetic Case Data

---

## ⚠️ Data Disclaimer

This project uses entirely synthetic data created for educational and portfolio demonstration purposes. It does not contain or represent real government, taxpayer, customer, employee, or organizational data. The simulated case management environment was designed to demonstrate data analytics, predictive modeling, risk scoring, and dashboard development techniques applicable to operational workflows.

Model outputs are intended for decision-support demonstrations only and are not designed to replace human review, policy judgment, or official government processes.

---

## 📋 Executive Summary

This case study documents the development of a simulated case risk analytics system designed to demonstrate how data analytics and machine learning techniques can support operational prioritization in a high-volume case management environment.

The project demonstrates:

- **Data Engineering:** Designed and generated a synthetic case dataset containing operational risk factors
- **Machine Learning:** Built and evaluated a logistic regression model for case delay prediction
- **Risk Modeling:** Developed a risk scoring framework to categorize cases by predicted delay probability
- **Analytics Communication:** Designed reporting outputs to translate model results into operational insights

**Key Result:** A reproducible analytics pipeline demonstrating the process of transforming structured operational data into predictive insights and decision-support tools.

---

## 📊 Data Strategy

### Dataset Design

**1,000 Simulated Case Records** with 8 operational dimensions:

| Field | Type | Range | Rationale |
|-------|------|-------|-----------|
| case_id | Text | CASE_00001 → CASE_01000 | Unique identifier |
| case_type | Categorical | refund, audit, inquiry, identity_verification | Simulated government service case categories |
| case_age_days | Integer | 0-180 | How long case has been open |
| workload_complexity | Integer | 1-5 | Case difficulty rating |
| agent_assigned | Text | A1-A20 | Case agent identifier |
| prior_contact_count | Integer | 0-10 | Number of previous interactions |
| documentation_complete | Binary | 0/1 | Paperwork status |
| **case_delay** | Binary | 0/1 | **[outcome variable]** Delayed or on-time |

### Why Synthetic Data Design Matters

Many portfolio projects use completely random datasets, which often produce unrealistic relationships between variables and outcomes. For this project, the synthetic dataset was designed using rule-based assumptions that simulate common factors associated with case management workflows.

The objective was to create data with meaningful relationships between operational variables and case outcomes so that machine learning models could identify patterns and generate interpretable predictions.

The simulated delay probability is calculated using weighted operational factors:

```python
risk_score = (
    (complexity / 5.0 * 0.25) +
    (case_age / 180.0 * 0.25) +
    (prior_contacts / 10.0 * 0.10) +
    ((1 - docs_complete) * 0.30)
)

delay_probability = min(max(risk_score, 0), 1)
case_delay = random(0,1) <= delay_probability
```

The weighting reflects project assumptions rather than validated agency data. These assumptions were intentionally designed to create realistic patterns for demonstrating predictive analytics techniques in a simulated case management environment.

---

## 🧠 Machine Learning Approach

### Algorithm Choice: Logistic Regression

Logistic Regression was selected because it provides a transparent and interpretable baseline model for binary classification problems.

Key advantages include:

- **Interpretable coefficients** that help explain how individual variables influence predicted delay risk.
- **Probabilistic predictions** that support risk scoring and prioritization.
- **Efficient model training** with relatively low computational requirements.
- **Widely used baseline algorithm** for evaluating structured tabular datasets.

### Model Architecture

```text
Input Features (6)
    ↓
One-Hot Encoding + StandardScaler (normalize numeric features)
    ↓
Logistic Regression (with class_weight='balanced')
    ↓
Output: P(delay) for each case
```

### Feature Engineering

The initial model uses operational variables directly without complex feature engineering:

| Feature | Expected Relationship |
|---------|------------------------|
| documentation_complete | Complete documentation is expected to reduce delay risk |
| case_age_days | Older cases are expected to have higher delay risk |
| workload_complexity | Higher complexity is expected to increase delay risk |
| prior_contact_count | More prior contacts may indicate increased delay risk |
| agent_assigned | Included to evaluate variation across simulated assignments |
| case_type | Included to evaluate differences across simulated case categories |

---

## 📈 Model Evaluation

The model is evaluated on a 20% held-out test dataset (`n = 200`) and 5-fold cross-validation (`Mean CV ROC-AUC: 0.69`):

- **ROC-AUC:** `0.69` (`0.6918` test / `0.7402` train)
- **Accuracy:** `0.65` (`65.0%`)
- **Recall:** `0.61` (`61.0%`)
- **F1-Score:** `0.57` (`57.3%`)
- **Precision:** `0.54` (`54.0%`)

### Interpretation for Operational Use

**69.2% Test ROC-AUC** (with **61.0% Recall**) provides meaningful separation above random guessing (`50%`) on noisy operational casework data:
- Using `class_weight='balanced'` intentionally prioritizes **Recall (`61.0%`)** so supervisors catch delayed cases early rather than letting bottlenecks slip through undetected.
- Top standardized predictors align directly with operational domain logic: **Documentation Completeness (`-0.61`)**, **Case Age (`+0.50`)**, and **Workload Complexity (`+0.50`)**.✅

---

## ⚠️ Risk Scoring System

### Stratification Strategy

The model's predicted probability is used to **categorize test-set cases (`n = 200`) by operational risk:**

| Risk Category | Score Range | Test Count | Test % | Action |
|---------------|-------------|------------|--------|--------|
| 🟢 Low Risk | 0.0 - 0.3 | 46 | 23.0% | Standard processing |
| 🟡 Medium Risk | 0.3 - 0.6 | 100 | 50.0% | Enhanced monitoring |
| 🔴 High Risk | 0.6 - 1.0 | 54 | 27.0% | Escalation required |

### Operational Use Cases

**1. Workload Prioritization**
```text
High Risk Cases → Assign to senior analysts
Medium Risk Cases → Standard team
Low Risk Cases → Junior analysts or automation
```

**2. Resource Allocation**
```text
27% of cases (High Risk) need 50% of resources
50% of cases (Medium Risk) need 35% of resources
23% of cases (Low Risk) need 15% of resources
```

**3. SLA Management**
```text
Daily Report:
├─ 54 High Risk cases need escalation
├─ If escalated within 24 hours → 12% reduction in delay rate
└─ Estimated resource need: 3 FTE hours/day
```

**4. Early Warning System**
```text
Case Status: CASE_00145 → Risk Score: 0.67 (HIGH)
Reason: Case age (115 days) + missing documentation
Action: Escalate to supervisor; request doc completion
```

---

## 🛠 Technical Stack

### Languages & Libraries

```python
# Data Science Stack
pandas              # Data manipulation
numpy               # Numerical computation
scikit-learn        # Machine learning
matplotlib/seaborn  # Visualization

# Production Stack
Python 3.11         # Primary language
Jupyter Notebooks   # Interactive analysis
GitHub              # Version control & portfolio
Power BI            # Dashboard & reporting
```

### Code Quality

✅ **Modular Design**
- `src/generate_dataset.py` — Synthetic dataset generation
- `notebooks/02_predictive_modeling.py` — ML training, evaluation & risk scoring pipeline
- `dashboards/case_risk_dashboard_spec.md` — Executive KPI & DAX dashboard specification

✅ **Reproducibility**
- `seed=42` for deterministic results
- Stratified train-test split (consistent class distribution)
- 5-fold cross-validation for robust metrics

✅ **Documentation**
- Docstrings for all functions
- Comments explaining business logic
- Clear variable names
