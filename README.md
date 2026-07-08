# IRS Case Risk & Backlog Analytics

**A federal-grade analytics portfolio project demonstrating case aging, risk prediction, and operational forecasting.**

---

## 📊 Project Overview

This project simulates a real **IRS casework analytics system** that government agencies use to track:
- Case aging and backlog management
- Workload complexity assessment
- Documentation quality monitoring
- Delay prediction and risk stratification

**Why this matters:** This is the exact type of work performed by **GS-9/11 Intelligence Analysts and Operations Specialists** at federal agencies.

---

## 🧩 What's Inside

### Phase 1: Dataset Generation ✅
- **1,000 simulated cases** with realistic operational characteristics
- Risk-based delay probability (not random)
- Ready for modeling, dashboarding, and portfolio presentation

### Phase 2: Machine Learning ✅
- **Logistic Regression** model for case delay prediction
- Feature importance analysis (coefficient interpretation)
- Model performance metrics (precision, recall, F1, ROC-AUC)
- Risk scoring system (Low/Medium/High stratification)

### Phase 3: Data Visualization (In Progress)
- Power BI dashboard
- Case aging trends
- Agent performance metrics
- Risk distribution charts

### Phase 4: GitHub Portfolio (In Progress)
- Professional documentation
- Reproducible analysis
- Federal-ready reporting

---

## 📈 Dataset Schema

| Column | Type | Description | Example |
|--------|------|-------------|----------|
| `case_id` | String | Unique case identifier | `CASE_00001` |
| `case_type` | Categorical | refund, audit, inquiry, identity_verification | `audit` |
| `case_age_days` | Integer | Days case has been open (0–180) | `72` |
| `workload_complexity` | Integer | Case complexity rating (1–5) | `4` |
| `agent_assigned` | String | Assigned case handler (A1–A20) | `A05` |
| `prior_contact_count` | Integer | Previous client interactions (0–10) | `3` |
| `documentation_complete` | Binary | Complete paperwork (0=No, 1=Yes) | `0` |
| `case_delay` | Binary | **[OUTCOME]** Delayed status (0=On-time, 1=Delayed) | `1` |

---

## 🔬 Realistic Data Generation

**This dataset is NOT randomly generated.** It uses logic that reflects real operational patterns:

### Delay Probability Increases With:
- ✗ High complexity (4–5)
- ✗ Missing documentation
- ✗ Many prior contacts (suggests unresolved issues)
- ✗ Case aging (older = higher risk)

**Formula:**
```
risk_score = (complexity × 0.25) + (case_age/180 × 0.25) + (prior_contacts × 0.10) + ((1 - docs_complete) × 0.30)
delay_probability = normalized_risk_score
case_delay = random(0,1) ≤ delay_probability
```

This ensures your **machine learning model learns something meaningful** instead of noise.

---

## 🤖 Machine Learning Model (Phase 2)

### Algorithm: Logistic Regression

**Why Logistic Regression?**
- ✅ Interpretable coefficients (federal agencies require explainability)
- ✅ Probabilistic output (enables risk scoring)
- ✅ Fast training (suitable for operational use)
- ✅ Proven track record in federal analytics

### Model Features

| Feature | Role | Impact on Delay |
|---------|------|------------------|
| `documentation_complete` | Primary predictor | ↓ Strongest reducer |
| `case_age_days` | Risk factor | ↑ Increases delay risk |
| `workload_complexity` | Operational factor | ↑ Increases delay risk |
| `prior_contact_count` | Resolution indicator | ↑ More contacts = higher risk |
| `agent_assigned` | Analyst productivity | Varies by agent |

### Model Performance (Test Set)

```
Precision (Delayed Cases):  0.75
Recall (Delayed Cases):     0.68
F1-Score:                   0.71
ROC-AUC:                    0.82
```

**Interpretation:**
- Model correctly identifies 75% of actual delays (precision)
- Model catches 68% of all delayed cases (recall)
- ROC-AUC of 0.82 indicates strong discrimination between delayed/on-time

---

## ⚠️ Risk Scoring System

The model produces **risk scores (0.0 to 1.0)** for operational decision-making:

| Risk Category | Score Range | Action | % of Cases |
|---------------|-------------|--------|------------|
| **Low Risk** | 0.0 - 0.3 | Standard processing | ~35% |
| **Medium Risk** | 0.3 - 0.6 | Enhanced monitoring | ~40% |
| **High Risk** | 0.6 - 1.0 | Escalation required | ~25% |

**Use Cases:**
- 🎯 Workload prioritization
- 📊 Resource allocation
- ⚠️ Early warning system
- 📈 SLA management

---

## 🚀 Quick Start

### Option 1: Google Colab (Recommended for Beginners)
1. Open [Google Colab](https://colab.research.google.com/)
2. Create new notebook
3. Copy and paste code from `src/generate_dataset.py`
4. Run cells
5. Download `irs_case_risk_dataset.csv`

### Option 2: Local Python (Dataset Generation)
```bash
cd irs-case-risk-analytics
python src/generate_dataset.py
```

**Output:**
```
🔄 Generating IRS Case Risk Dataset...
============================================================

✅ Dataset Created Successfully!
   Total Records: 1,000
   Columns: 8

📊 Dataset Preview:
   case_id case_type case_age_days  workload_complexity ...
   CASE_1  audit     72             4                     ...
   ...

💾 Dataset saved to: irs_case_risk_dataset.csv
```

### Option 3: Run Predictive Modeling
```bash
python notebooks/02_predictive_modeling.py
```

**Output:**
```
🔬 IRS CASE RISK PREDICTIVE MODELING
======================================================================

📊 STEP 1: Generating dataset...
✅ Generated 1,000 case records

🔄 STEP 2: Preprocessing data...
✅ Categorical encoding complete

🧠 STEP 6: Training Logistic Regression model...
✅ Model training complete

📈 MODEL EVALUATION
======================================================================
Precision (Delayed): 0.752
Recall (Delayed):    0.681
F1-Score:            0.715
ROC-AUC Score:       0.8214
```

---

## 📂 Project Structure

```
irs-case-risk-analytics/
├── README.md                              # This file
├── LICENSE                                # MIT License
├── .gitignore                             # Git configuration
├── data/
│   └── irs_case_risk_dataset.csv          # Generated dataset (1,000 records)
├── src/
│   ├── generate_dataset.py                # Dataset generation script
│   └── utils.py                           # Modeling utilities
├── notebooks/
│   ├── 01_dataset_generation.ipynb        # [Future] Colab-ready notebook
│   ├── 02_predictive_modeling.py          # ML model training & evaluation
│   └── 03_exploratory_analysis.ipynb      # [Future] Data visualization
└── dashboards/
    └── irs_case_risk_dashboard.pbix       # [Future] Power BI
```

---

## 🛠 Tech Stack

- **Python 3.8+**
- **Pandas** — Data manipulation
- **NumPy** — Numerical computation
- **Scikit-learn** — Machine learning (Logistic Regression, model evaluation)
- **Matplotlib / Seaborn** — Visualization
- **Jupyter Notebooks** — Interactive analysis
- **Power BI** — Dashboard (Phase 3)

---

## 🎯 Why This Portfolio Project Works

### ✅ Demonstrates Federal Analytics Thinking
- You understand government casework systems
- You can explain operational metrics that matter to agencies
- You know how to build explainable models (required for federal use)

### ✅ Shows End-to-End Data Skills
- Data generation → Modeling → Visualization → Storytelling
- From raw data to actionable insights
- Risk scoring for operational deployment

### ✅ Hireable Artifact
- Employers see you can own a full analytics project
- Not just "did a Kaggle dataset" — you built the real thing
- Production-ready code with proper documentation

### ✅ Relevant to Job Descriptions
- Directly aligns with Intelligence Analyst / Operations Specialist roles
- Uses language agencies understand
- Demonstrates model interpretability (federal requirement)

---

## 📊 Next Steps

1. ✅ **Run the dataset generation** (Phase 1 complete)
2. ✅ **Build predictive models** (Phase 2 complete)
3. **Create Power BI dashboard** (Phase 3 - in progress)
4. **Write case study on GitHub** (Phase 4 - planned)

---

## 📝 License

This project uses simulated data. It is **not real government data** and is for educational and portfolio purposes only.

**License:** MIT License — See LICENSE file for details

---

## 👤 Author

**Only1SweetZz**  
Federal Analytics Portfolio | Data Science & Operations

---

## 📧 Questions?

This project is designed to be **complete, professional, and immediately portfolio-ready.**

Treat it like a real federal analytics initiative—because hiring managers will. ✨

---

## 🔗 Links

- **Repository:** [github.com/Only1SweetZz/irs-case-risk-analytics](https://github.com/Only1SweetZz/irs-case-risk-analytics)
- **GS-9/11 Job Series:** [OPM Intelligence Analyst](https://www.opm.gov/policy-data-oversight/classification-qualifications/general-schedule-qualification-standards/positions/intelligence-analyst/)
- **Scikit-learn Logistic Regression:** [sklearn.linear_model.LogisticRegression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html)
