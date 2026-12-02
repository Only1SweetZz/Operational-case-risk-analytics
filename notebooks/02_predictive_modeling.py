"""
Operational Case Risk Predictive Modeling

This script demonstrates:
- Logistic Regression model for case delay prediction
- Feature importance analysis
- Model evaluation (precision, recall, F1, ROC-AUC, confusion matrix)
- Risk scoring for operational forecasting

Author: Heather Jane Prescott
Date: 2026-12-02
"""

from pathlib import Path
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
)

# Resolve src directory reliably whether run from repo root or notebooks/
SRC_DIR = Path(__file__).resolve().parent.parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from generate_dataset import generate_case_dataset

# Set visualization style
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (12, 6)


def preprocess_data(df: pd.DataFrame) -> pd.DataFrame:
    """Drop non-predictive identifier and one-hot encode categorical columns."""
    df_clean = df.drop(columns=["case_id"], errors="ignore").copy()
    df_encoded = pd.get_dummies(
        df_clean, columns=["case_type", "agent_assigned"], drop_first=True
    )
    return df_encoded


def evaluate_model(y_true, y_pred, y_proba, label: str) -> dict:
    """Compute and print classification performance metrics."""
    metrics = {
        "Accuracy": accuracy_score(y_true, y_pred),
        "Precision": precision_score(y_true, y_pred, zero_division=0),
        "Recall": recall_score(y_true, y_pred, zero_division=0),
        "F1": f1_score(y_true, y_pred, zero_division=0),
        "ROC_AUC": roc_auc_score(y_true, y_proba),
    }
    print(f"\n{label} Metrics:")
    for k, v in metrics.items():
        print(f"   • {k:10}: {v:.4f}")
    cm = confusion_matrix(y_true, y_pred)
    print(f"   • Confusion Matrix:\n{cm}")
    return metrics


def assign_risk_tier(scores: np.ndarray) -> pd.Series:
    """Categorize predicted delay probabilities into operational risk tiers."""
    return pd.cut(
        scores,
        bins=[-0.01, 0.30, 0.60, 1.01],
        labels=["Low Risk (0.0-0.3)", "Medium Risk (0.3-0.6)", "High Risk (0.6-1.0)"],
    )


def main():
    """Main execution: Generate data, train model, and evaluate."""

    print("\n" + "=" * 70)
    print("🔬 OPERATIONAL CASE RISK PREDICTIVE MODELING")
    print("=" * 70 + "\n")

    # =========================================================================
    # STEP 1: GENERATE DATASET
    # =========================================================================
    print("📊 STEP 1: Generating dataset...")
    df = generate_case_dataset(n_cases=1000, seed=42)
    print(f"   ✅ Generated {len(df):,} case records")
    print(f"   ✅ Columns: {', '.join(df.columns)}\n")

    print("Dataset Summary:")
    print(f"   - Delay Rate: {df['case_delay'].mean():.1%}")
    print(f"   - Avg Case Age: {df['case_age_days'].mean():.1f} days")
    print(f"   - Avg Complexity: {df['workload_complexity'].mean():.2f}/5.0")
    print(f"   - Docs Complete: {df['documentation_complete'].mean():.1%}\n")

    # =========================================================================
    # STEP 2: PREPROCESS DATA
    # =========================================================================
    print("🔄 STEP 2: Preprocessing data...")
    df_processed = preprocess_data(df)
    print("   ✅ Categorical encoding complete")
    print("   ✅ Ready for modeling\n")

    # =========================================================================
    # STEP 3: PREPARE FEATURES AND TARGET
    # =========================================================================
    print("🎯 STEP 3: Preparing features and target...")
    X = df_processed.drop("case_delay", axis=1)
    y = df_processed["case_delay"]

    feature_names = X.columns.tolist()
    print(f"   ✅ Encoded Features ({len(feature_names)}) ready")
    print("   ✅ Target: case_delay (0=On-time, 1=Delayed)\n")

    # =========================================================================
    # STEP 4: TRAIN-TEST SPLIT
    # =========================================================================
    print("📋 STEP 4: Splitting data...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"   ✅ Training set: {len(X_train)} records ({len(X_train)/len(X)*100:.0f}%)")
    print(f"   ✅ Test set: {len(X_test)} records ({len(X_test)/len(X)*100:.0f}%)")
    print(f"   ✅ Train delay rate: {y_train.mean():.1%}")
    print(f"   ✅ Test delay rate: {y_test.mean():.1%}\n")

    # =========================================================================
    # STEP 5: SCALE FEATURES
    # =========================================================================
    print("⚙️  STEP 5: Scaling features...")
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    print("   ✅ StandardScaler applied\n")

    # =========================================================================
    # STEP 6: TRAIN LOGISTIC REGRESSION MODEL
    # =========================================================================
    print("🧠 STEP 6: Training Logistic Regression model...")
    model = LogisticRegression(
        max_iter=1000,
        random_state=42,
        class_weight="balanced",
    )
    model.fit(X_train_scaled, y_train)
    print("   ✅ Model training complete\n")

    # =========================================================================
    # STEP 7: CROSS-VALIDATION
    # =========================================================================
    print("🔁 STEP 7: Cross-validation (5-fold)...")
    cv_scores = cross_val_score(
        model, X_train_scaled, y_train, cv=5, scoring="roc_auc"
    )
    print(f"   ✅ CV AUC Scores: {[f'{s:.3f}' for s in cv_scores]}")
    print(f"   ✅ Mean CV AUC: {cv_scores.mean():.4f} (+/- {cv_scores.std():.4f})\n")

    # =========================================================================
    # STEP 8: MAKE PREDICTIONS
    # =========================================================================
    print("🎯 STEP 8: Making predictions...")
    y_train_pred = model.predict(X_train_scaled)
    y_train_pred_proba = model.predict_proba(X_train_scaled)[:, 1]

    y_test_pred = model.predict(X_test_scaled)
    y_test_pred_proba = model.predict_proba(X_test_scaled)[:, 1]

    print("   ✅ Training predictions generated")
    print("   ✅ Test predictions generated\n")

    # =========================================================================
    # STEP 9: MODEL EVALUATION
    # =========================================================================
    print("\n" + "=" * 70)
    print("📈 MODEL EVALUATION")
    print("=" * 70)

    evaluate_model(
        y_train, y_train_pred, y_train_pred_proba, "Logistic Regression (Training)"
    )
    evaluate_model(
        y_test, y_test_pred, y_test_pred_proba, "Logistic Regression (Test)"
    )

    # =========================================================================
    # STEP 10: FEATURE IMPORTANCE
    # =========================================================================
    print("\n" + "=" * 70)
    print("🔍 FEATURE IMPORTANCE ANALYSIS (Top 10 Drivers)")
    print("=" * 70 + "\n")

    importance_df = pd.DataFrame({
        "Feature": feature_names,
        "Coefficient": model.coef_[0],
        "Abs_Coefficient": np.abs(model.coef_[0]),
    }).sort_values("Abs_Coefficient", ascending=False)

    for _, row in importance_df.head(10).iterrows():
        direction = "↑ increases" if row["Coefficient"] > 0 else "↓ decreases"
        print(f"   {row['Feature']:30} {row['Coefficient']:7.4f}  {direction} delay probability")

    # =========================================================================
    # STEP 11: RISK SCORING
    # =========================================================================
    print("\n" + "=" * 70)
    print("⚠️  RISK SCORING & OPERATIONALIZATION")
    print("=" * 70 + "\n")

    risk_tiers = assign_risk_tier(y_test_pred_proba)
    risk_summary = (
        risk_tiers.value_counts()
        .reindex(["Low Risk (0.0-0.3)", "Medium Risk (0.3-0.6)", "High Risk (0.6-1.0)"], fill_value=0)
        .reset_index()
    )
    risk_summary.columns = ["Risk Category", "Case Count"]
    risk_summary["Share (%)"] = (risk_summary["Case Count"] / len(y_test_pred_proba) * 100).round(1)

    print("Risk Distribution on Test Set:\n")
    print(risk_summary.to_string(index=False))

    # =========================================================================
    # STEP 12: EXAMPLE PREDICTIONS
    # =========================================================================
    print("\n" + "=" * 70)
    print("📝 EXAMPLE PREDICTIONS (Test Set - First 10 Cases)")
    print("=" * 70 + "\n")

    example_df = pd.DataFrame({
        "Actual_Delay": y_test.values[:10],
        "Predicted_Delay": y_test_pred[:10],
        "Risk_Score": np.round(y_test_pred_proba[:10], 3),
        "Risk_Tier": risk_tiers.values[:10],
    })
    print(example_df.to_string(index=False))
    print("\n" + "=" * 70 + "\n")


if __name__ == "__main__":
    main()
