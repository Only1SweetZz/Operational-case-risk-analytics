# Operational Case Risk Analytics — Power BI Dashboard Specification

**Complete design specification for federal-grade analytics dashboard.**

---

## 📊 Dashboard Overview

This Power BI dashboard provides real-time operational visibility into IRS casework analytics, enabling managers to:
- Monitor case aging and backlog trends
- Track risk stratification and delay predictions
- Evaluate agent productivity and performance
- Manage SLAs and escalation thresholds

**Target Users:** IRS Operations Managers, Case Analysts, Performance Reviewers

---

## 📋 Data Sources

**Primary Table:** `irs_case_risk_dataset.csv` (1,000 case records)

| Field | Data Type | Role | Aggregation |
|-------|-----------|------|-------------|
| case_id | Text | Dimension | Count (Distinct) |
| case_type | Text | Dimension | Filter, Grouping |
| case_age_days | Integer | Measure | Average, Max |
| workload_complexity | Integer | Dimension | Filter |
| agent_assigned | Text | Dimension | Grouping, Filtering |
| prior_contact_count | Integer | Measure | Average |
| documentation_complete | Binary | Dimension | Filter |
| case_delay | Binary | Measure/Dimension | Count, % |
| **risk_score** | Decimal | Measure | Average, Distribution |
| **risk_category** | Text | Dimension | Filter, Grouping |

**Note:** risk_score and risk_category are derived from the ML model predictions.

---

## 🎨 Dashboard Pages (4 Total)

### **PAGE 1: EXECUTIVE SUMMARY**

**Layout:** 4 KPI cards + 2 large visualizations

#### **KPI Cards (Top Row)**
```
┌─────────────────┬─────────────────┬─────────────────┬─────────────────┐
│  Total Cases    │  Delay Rate     │  Avg Case Age   │  High Risk %    │
│   1,000         │   42.3%         │    72 days      │    25.4%        │
│                 │   ↑ 2.1% ↑      │   (from 68)     │   ⚠️ ALERT      │
└─────────────────┴─────────────────┴─────────────────┴─────────────────┘
```

**Visualizations:**
1. **Risk Distribution (Donut Chart)**
   - Dimensions: Risk Category (Low, Medium, High)
   - Values: Count of Cases
   - Colors: Green (Low), Yellow (Medium), Red (High)
   - Goal: Show % of cases in each risk tier

2. **Case Status Trend (Line Chart)**
   - X-axis: Case Age Bins (0-30, 31-60, 61-90, 91-120, 121-180 days)
   - Y-axis: Count of Cases
   - Series: Delayed vs. On-Time
   - Legend: Color-coded
   - Goal: Show aging patterns

---

### **PAGE 2: RISK ANALYSIS**

**Layout:** 3 visualizations + filters

**Filters (Top):**
- Case Type (Refund, Audit, Inquiry, Identity Verification)
- Agent Assigned (A1-A20)
- Documentation Complete (Yes/No)
- Complexity (1-5 slider)

**Visualizations:**

1. **Risk Matrix (Scatter Plot)**
   - X-axis: Case Age (Days)
   - Y-axis: Workload Complexity (1-5)
   - Size: Prior Contact Count
   - Color: Risk Category (Green/Yellow/Red)
   - Goal: Identify high-risk combinations

2. **Delay Probability Distribution (Histogram)**
   - X-axis: Risk Score (0.0-1.0, binned by 0.1)
   - Y-axis: Count of Cases
   - Color: Risk Category
   - Overlaid: Expected Distribution line
   - Goal: Show model prediction accuracy

3. **Risk by Case Type (Bar Chart)**
   - Categories: Case Type
   - Values: % High Risk, % Medium Risk, % Low Risk
   - Stacked bars
   - Goal: Identify problematic case types

---

### **PAGE 3: AGENT PERFORMANCE**

**Layout:** 3 visualizations + filters

**Filters (Top):**
- Agent Assigned (A1-A20, multi-select)
- Case Age Range (slider)

**Visualizations:**

1. **Agent Performance Table**
   - Columns:
     - Agent ID
     - Cases Assigned (count)
     - Delay Rate (%)
     - Avg Case Age (days)
     - Avg Complexity
     - High Risk Cases (%)
   - Sorting: By Delay Rate (descending)
   - Conditional formatting: Red (>50%), Yellow (30-50%), Green (<30%)
   - Goal: Ranking for performance reviews

2. **Agent Delay Rate Comparison (Horizontal Bar Chart)**
   - Agents (Y-axis)
   - Delay Rate % (X-axis)
   - Color: Performance tier (Red/Yellow/Green)
   - Target line: 35% (SLA benchmark)
   - Goal: Quick identification of underperformers

3. **Agent Workload Vs. Risk (Bubble Chart)**
   - X-axis: Cases Assigned (count)
   - Y-axis: Avg Risk Score
   - Size: Avg Case Age
   - Color: Delay Rate %
   - Goal: Identify workload/quality tradeoffs

---

### **PAGE 4: OPERATIONAL FORECAST**

**Layout:** 2 visualizations + KPIs

**KPIs (Top):**
```
┌─────────────────────┬─────────────────────┬─────────────────────┐
│ Cases at Risk       │ Escalation Required │ SLA Violations      │
│ 254 (25.4%)         │ 45 cases            │ 423 (42.3%)         │
│ Trend: ↑ 8 cases    │ ⚠️ Immediate Action │ Trend: → Stable     │
└─────────────────────┴─────────────────────┴─────────────────────┘
```

**Visualizations:**

1. **Risk Category Trend Over Case Age (Area Chart)**
   - X-axis: Case Age Bins
   - Y-axis: Count of Cases
   - Series: Low Risk, Medium Risk, High Risk
   - Stacked area
   - Goal: Show how cases move through risk tiers

2. **Recommended Actions Matrix (Table)**
   - Columns:
     - Risk Category
     - Case Count
     - Recommended Action
     - Estimated SLA Impact
     - Resource Requirement
   - Example rows:
     ```
     High Risk    | 254 | Escalate to Supervisor | -12% delay rate | 3 FTE hours
     Medium Risk  | 402 | Enhanced Monitoring    | -6% delay rate  | 1.5 FTE hours
     Low Risk     | 344 | Standard Processing    | No change       | 0.5 FTE hours
     ```
   - Goal: Operational decision support

---

## 🎯 Key Measures (Calculated Fields)

**In Power BI, create these measures using DAX:**

```dax
// Basic Counts
Total Cases = COUNTA(Data[case_id])

Delayed Cases = CALCULATE(COUNTA(Data[case_id]), Data[case_delay] = 1)

On-Time Cases = CALCULATE(COUNTA(Data[case_id]), Data[case_delay] = 0)

// Percentages
Delay Rate % = DIVIDE([Delayed Cases], [Total Cases], 0) * 100

High Risk % = CALCULATE(
    DIVIDE(COUNTA(Data[case_id]), [Total Cases], 0),
    Data[risk_category] = "High"
) * 100

// Averages
Avg Case Age = AVERAGE(Data[case_age_days])

Avg Complexity = AVERAGE(Data[workload_complexity])

Avg Risk Score = AVERAGE(Data[risk_score])

// Agent Metrics
Cases per Agent = DIVIDE([Total Cases], DISTINCTCOUNT(Data[agent_assigned]), 0)

Agent Delay Rate = CALCULATE(
    DIVIDE(
        CALCULATE(COUNTA(Data[case_id]), Data[case_delay] = 1),
        COUNTA(Data[case_id]),
        0
    )
)
```

---

## 🎨 Color Scheme

**Risk Categories:**
- 🟢 **Low Risk (0.0-0.3):** #2ECC71 (Green)
- 🟡 **Medium Risk (0.3-0.6):** #F39C12 (Amber)
- 🔴 **High Risk (0.6-1.0):** #E74C3C (Red)

**Performance Tiers:**
- 🟢 Green (Good): <35% delay rate
- 🟡 Yellow (Caution): 35-50% delay rate
- 🔴 Red (Alert): >50% delay rate

**Status Indicators:**
- ✅ On-Time: #27AE60
- ⚠️ At Risk: #F39C12
- ❌ Delayed: #E74C3C

---

## 📱 Interaction & Filtering

**Slicer Controls (on each page):**
- Case Type (dropdown, multi-select)
- Agent Assigned (dropdown, multi-select)
- Date Range (for historical data integration)
- Complexity Level (slider, 1-5)
- Documentation Status (toggle)

**Cross-Filtering:**
- Selecting an agent on Page 3 filters all visuals on Pages 2 & 4
- Selecting a risk category on Page 1 filters Pages 2-4
- Time-based filters apply across all pages

---

## 📈 Sample Data Insights (Expected Results)

Based on 1,000 cases:

| Metric | Value | Insight |
|--------|-------|---------|
| Total Delay Rate | ~42% | ~420 cases delayed |
| Avg Case Age | 72 days | Wide range (0-180 days) |
| Documentation Impact | -0.8 coefficient | Missing docs strongly increase delay risk |
| High Risk Cases | ~254 (25.4%) | ~1 in 4 cases need escalation |
| Agent Variance | A1-A20 | Some agents outperform others by 20%+ |
| Complexity Correlation | 0.25 weight | Moderate impact on delay |

---

## 🚀 Implementation Steps

1. **Export Dataset**
   ```bash
   python src/generate_dataset.py
   # Creates: irs_case_risk_dataset.csv
   ```

2. **Load into Power BI**
   - Get Data → CSV
   - Verify column types
   - Create calculated columns for risk_score & risk_category

3. **Build Measures**
   - Use DAX formulas above
   - Create calculated tables for reference data

4. **Design Pages**
   - Follow layouts specified above
   - Apply color scheme
   - Add slicers and filters

5. **Format & Polish**
   - Add titles and descriptions
   - Format numbers (1,000 | 42.3% | 72 days)
   - Add data labels to charts
   - Enable tooltips

6. **Publish**
   - Save as `irs_case_risk_dashboard.pbix`
   - Publish to Power BI Service
   - Set up auto-refresh (daily)

---

## 📊 Accessibility & Best Practices

✅ **Color Blind Friendly:**
- Use patterns in addition to colors
- Add value labels to all charts
- Use distinct hue shifts (Green/Amber/Red are distinguishable)

✅ **Performance:**
- Use aggregated tables for large datasets
- Create relationships between tables
- Use DirectQuery for real-time data

✅ **Mobile Support:**
- Designs work on mobile (auto-responsive)
- Key KPIs visible at small screen sizes
- Touch-friendly button sizing

---

## 🔄 Future Enhancements

1. **Time Series Integration**
   - Add date dimension for trend analysis
   - Track delay rate over time
   - Forecast future bottlenecks

2. **Advanced Analytics**
   - R/Python script integration for advanced ML
   - What-if scenarios (resource allocation)
   - Predictive alerts

3. **Mobile App**
   - Power BI Mobile optimized views
   - Push notifications for alerts
   - On-the-go case management

4. **Integration**
   - Connect to actual IRS systems
   - Real-time case data feeds
   - Automated escalation workflows

---

## 📖 Dashboard User Guide

**For Operations Managers:**
- Check Executive Summary daily
- Review Risk Analysis for escalation candidates
- Monitor Agent Performance for SLA compliance

**For Case Analysts:**
- Use Risk Analysis to prioritize cases
- Check Operational Forecast for workload planning
- Reference agent performance for team meetings

**For Leadership:**
- Executive Summary for status updates
- Operational Forecast for resource planning
- Agent Performance for performance reviews

---

**Dashboard Version:** 1.0  
**Last Updated:** 2026-07-08  
**Author:** Heather Jane Prescott  
**Status:** Ready for Implementation ✅
