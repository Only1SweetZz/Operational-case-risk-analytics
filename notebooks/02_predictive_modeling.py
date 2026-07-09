"""
Operational Case Risk Predictive Modeling

This script demonstrates:
- Logistic Regression model for case delay prediction
- Feature importance analysis
- Model evaluation (precision, recall, F1, ROC-AUC)
- Risk scoring for operational forecasting

Author: Heather Jane Prescott
Date: 2026-07-08
"""

import pandas as pd
import numpy as np
import sys
sys.path.append('../src')

from generate_dataset import generate_irs_case_dataset
from utils import (
    preprocess_data, evaluate_model, plot_feature_importance,
    calculate_risk_score, plot_confusion_matrix, plot_roc_curve,
    risk_summary_statistics
)

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)


def main():
    """Main execution: Generate data, train model, and evaluate."""
    
    print("\n" + "="*70)
    print("🔬 IRS CASE RISK PREDICTIVE MODELING")
    print("="*70 + "\n")
    
    # =========================================================================
    # STEP 1: GENERATE DATASET
    # =========================================================================
    print("📊 STEP 1: Generating dataset...")
    df = generate_irs_case_dataset(n_cases=1000, seed=42)
    print(f"   ✅ Generated {len(df):,} case records")
    print(f"   ✅ Columns: {', '.join(df.columns)}\n")
    
    # Display dataset statistics
    print("Dataset Summary:")
    print(f"   - Delay Rate: {df['case_delay'].mean():.1%}")
    print(f"   - Avg Case Age: {df['case_age_days'].mean():.1f} days")
    print(f"   - Avg Complexity: {df['workload_complexity'].mean():.2f}/5.0")
    print(f"   - Docs Complete: {df['documentation_complete'].mean():.1%}\n")
    
    # =========================================================================
    # STEP 2: PREPROCESS DATA
    # =========================================================================
    print("🔄 STEP 2: Preprocessing data...")
    df_processed, encoders = preprocess_data(df)
    print("   ✅ Categorical encoding complete")
    print("   ✅ Ready for modeling\n")
    
    # =========================================================================
    # STEP 3: PREPARE FEATURES AND TARGET
    # =========================================================================
    print("🎯 STEP 3: Preparing features and target...")
    
    X = df_processed.drop('case_delay', axis=1)
    y = df_processed['case_delay']
    
    feature_names = X.columns.tolist()
    print(f"   ✅ Features ({len(feature_names)}): {', '.join(feature_names)}")
    print(f"   ✅ Target: case_delay (0=On-time, 1=Delayed)\n")
    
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
        class_weight='balanced'  # Handle class imbalance
    )
    model.fit(X_train_scaled, y_train)
    print("   ✅ Model training complete\n")
    
    # =========================================================================
    # STEP 7: CROSS-VALIDATION
    # =========================================================================
    print("🔁 STEP 7: Cross-validation (5-fold)...")
    cv_scores = cross_val_score(
        model, X_train_scaled, y_train, cv=5, scoring='roc_auc'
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
    print("\n" + "="*70)
    print("📈 MODEL EVALUATION")
    print("="*70)
    
    # Training metrics
    train_metrics = evaluate_model(
        y_train, y_train_pred, y_train_pred_proba, "Logistic Regression (Training)"
    )
    
    # Test metrics
    test_metrics = evaluate_model(
        y_test, y_test_pred, y_test_pred_proba, "Logistic Regression (Test)"
    )
    
    # =========================================================================
    # STEP 10: FEATURE IMPORTANCE
    # =========================================================================
    print("\n" + "="*70)
    print("🔍 FEATURE IMPORTANCE ANALYSIS")
    print("="*70 + "\n")
    
    importance_df = pd.DataFrame({
        'Feature': feature_names,
        'Coefficient': model.coef_[0],
        'Abs_Coefficient': np.abs(model.coef_[0])
    }).sort_values('Abs_Coefficient', ascending=False)
    
    print("Feature Coefficients (Logistic Regression):\n")
    for idx, row in importance_df.iterrows():
        direction = "↑ increases" if row['Coefficient'] > 0 else "↓ decreases"
        print(f"   {row['Feature']:30} {row['Coefficient']:7.4f}  {direction} delay probability")
    
    print("\n   ✨ Key Insights:")
    print(f"      • documentation_complete: {importance_df.iloc[0]['Coefficient']:.4f} (strongest)")
    print(f"      • Most important features reduce delay probability (negative coefficients)")
    
    # =========================================================================
    # STEP 11: RISK SCORING
    # =========================================================================
    print("\n" + "="*70)
    print("⚠️  RISK SCORING & OPERATIONALIZATION")
    print("="*70 + "\n")
    
    risk_scores, risk_labels = calculate_risk_score(X_test_scaled, model)
    
    risk_summary = risk_summary_statistics(risk_scores)
    print("Risk Distribution on Test Set:\n")
    print(risk_summary.to_string(index=False))
    
    print("\n   Risk Categories:")
    print("      • Low Risk (0.0-0.3):   Cases likely to be resolved on time")
    print("      • Medium Risk (0.3-0.6): Cases requiring monitoring")
    print("      • High Risk (0.6-1.0):   Cases at high risk of delay")
    
    # =========================================================================
    # STEP 12: EXAMPLE PREDICTIONS
    # =========================================================================
    print("\n" + "="*70)
    print("📝 EXAMPLE PREDICTIONS (Test Set - First 10 Cases)")
    print("="*70 + "\n")
    
    example_df = pd.DataFrame({
        'Case_ID': range(1, 11),
        'Actual': y_test.iloc[:10].values,
        'Predicted': y_test_pred[:10],
        'Risk_Score': np.round(risk_scores[:10], 3),
        'Risk_Category': risk_labels[:10]
    })
    
    print(example_df.to_string(index=False))
    
    # =========================================================================
    # STEP 13: MODEL SUMMARY
    # =========================================================================
    print("\n" + "="*70)
    print("✅ MODEL SUMMARY")
    print("="*70 + "\n")
    
    print(f"Algorithm: Logistic Regression")
    print(f"Training Samples: {len(X_train):,}")
    print(f"Test Samples: {len(X_test):,}")
    print(f"Features: {len(feature_names)}")
    print(f"\nTest Set Performance:")
    print(f"   • Precision (Delayed): {test_metrics['classification_report']['1']['precision']:.3f}")
    print(f"   • Recall (Delayed): {test_metrics['classification_report']['1']['recall']:.3f}")
    print(f"   • F1-Score (Delayed): {test_metrics['classification_report']['1']['f1-score']:.3f}")
    print(f"   • ROC-AUC: {test_metrics['roc_auc']:.4f}")
    
    print("\n" + "="*70)
    print("🎉 PHASE 2 COMPLETE")
    print("="*70 + "\n")
    
    return {
        'model': model,
        'scaler': scaler,
        'X_train': X_train_scaled,
        'X_test': X_test_scaled,
        'y_train': y_train,
        'y_test': y_test,
        'feature_names': feature_names,
        'importance_df': importance_df,
        'risk_scores': risk_scores
    }


if __name__ == "__main__":
    results = main()
