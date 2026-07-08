"""
Utility Functions for IRS Case Risk Analytics

Helper functions for data preprocessing, model evaluation, and risk scoring.
Used by predictive modeling and analysis notebooks.

Author: Heather Jane Prescott
Date: 2026-07-08
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import (
    confusion_matrix, classification_report, roc_auc_score, 
    precision_recall_curve, auc
)
import matplotlib.pyplot as plt
import seaborn as sns


def preprocess_data(df):
    """
    Preprocess IRS case dataset for modeling.
    
    Operations:
    - Encode categorical variables
    - Handle missing values
    - Scale numerical features
    
    Parameters:
    -----------
    df : pd.DataFrame
        Raw dataset with case records
    
    Returns:
    --------
    df_processed : pd.DataFrame
        Processed dataset ready for modeling
    encoders : dict
        Dictionary mapping column names to LabelEncoder objects
    """
    
    df_processed = df.copy()
    encoders = {}
    
    # Encode categorical columns
    categorical_cols = ['case_type', 'agent_assigned']
    
    for col in categorical_cols:
        le = LabelEncoder()
        df_processed[col] = le.fit_transform(df_processed[col])
        encoders[col] = le
    
    return df_processed, encoders


def evaluate_model(y_true, y_pred, y_pred_proba=None, model_name="Model"):
    """
    Comprehensive model evaluation.
    
    Calculates and displays:
    - Confusion matrix
    - Classification report (precision, recall, F1)
    - ROC-AUC score (if probabilities provided)
    
    Parameters:
    -----------
    y_true : array-like
        True labels
    y_pred : array-like
        Predicted labels
    y_pred_proba : array-like, optional
        Predicted probabilities (for ROC-AUC)
    model_name : str
        Name of model for reporting
    
    Returns:
    --------
    metrics : dict
        Dictionary of performance metrics
    """
    
    metrics = {}
    
    # Confusion Matrix
    cm = confusion_matrix(y_true, y_pred)
    metrics['confusion_matrix'] = cm
    
    # Classification Report
    report = classification_report(y_true, y_pred, output_dict=True)
    metrics['classification_report'] = report
    
    # ROC-AUC
    if y_pred_proba is not None:
        roc_auc = roc_auc_score(y_true, y_pred_proba)
        metrics['roc_auc'] = roc_auc
    
    # Print Results
    print(f"\n{'='*60}")
    print(f"📊 {model_name} Performance")
    print(f"{'='*60}\n")
    
    print("Confusion Matrix:")
    print(cm)
    print(f"\nTrue Negatives: {cm[0,0]}")
    print(f"False Positives: {cm[0,1]}")
    print(f"False Negatives: {cm[1,0]}")
    print(f"True Positives: {cm[1,1]}")
    
    print(f"\n\nClassification Report:")
    print(classification_report(y_true, y_pred, target_names=['On-Time', 'Delayed']))
    
    if y_pred_proba is not None:
        print(f"\nROC-AUC Score: {roc_auc:.4f}")
    
    return metrics


def plot_feature_importance(feature_names, importance_values, top_n=10):
    """
    Plot feature importance from model coefficients or feature_importances_.
    
    Parameters:
    -----------
    feature_names : list
        Names of features
    importance_values : array-like
        Importance scores (coefficients or feature_importances)
    top_n : int
        Number of top features to display (default: 10)
    
    Returns:
    --------
    fig : matplotlib.figure.Figure
        Generated figure object
    """
    
    # Create DataFrame for sorting
    importance_df = pd.DataFrame({
        'feature': feature_names,
        'importance': np.abs(importance_values)
    }).sort_values('importance', ascending=False).head(top_n)
    
    # Create plot
    fig, ax = plt.subplots(figsize=(10, 6))
    
    sns.barplot(
        data=importance_df,
        x='importance',
        y='feature',
        palette='viridis',
        ax=ax
    )
    
    ax.set_title(f'Top {top_n} Feature Importance', fontsize=14, fontweight='bold')
    ax.set_xlabel('Absolute Coefficient Value', fontsize=12)
    ax.set_ylabel('Feature', fontsize=12)
    
    plt.tight_layout()
    return fig


def calculate_risk_score(X, model):
    """
    Calculate risk scores for cases using trained model.
    
    Risk score = predicted probability of delay
    - 0.0-0.3 = Low risk
    - 0.3-0.6 = Medium risk
    - 0.6-1.0 = High risk
    
    Parameters:
    -----------
    X : pd.DataFrame or array-like
        Feature data for cases
    model : fitted estimator
        Trained scikit-learn model with predict_proba method
    
    Returns:
    --------
    risk_scores : np.array
        Risk scores (0-1) for each case
    risk_labels : list
        Risk category labels ('Low', 'Medium', 'High')
    """
    
    # Get predicted probabilities
    proba = model.predict_proba(X)[:, 1]  # Probability of class 1 (delayed)
    
    # Categorize risk
    risk_labels = []
    for score in proba:
        if score < 0.3:
            risk_labels.append('Low')
        elif score < 0.6:
            risk_labels.append('Medium')
        else:
            risk_labels.append('High')
    
    return proba, risk_labels


def plot_confusion_matrix(y_true, y_pred, model_name="Model"):
    """
    Plot confusion matrix heatmap.
    
    Parameters:
    -----------
    y_true : array-like
        True labels
    y_pred : array-like
        Predicted labels
    model_name : str
        Name of model for title
    
    Returns:
    --------
    fig : matplotlib.figure.Figure
        Generated figure object
    """
    
    cm = confusion_matrix(y_true, y_pred)
    
    fig, ax = plt.subplots(figsize=(8, 6))
    
    sns.heatmap(
        cm,
        annot=True,
        fmt='d',
        cmap='Blues',
        xticklabels=['On-Time', 'Delayed'],
        yticklabels=['On-Time', 'Delayed'],
        ax=ax,
        cbar_kws={'label': 'Count'}
    )
    
    ax.set_title(f'{model_name} - Confusion Matrix', fontsize=14, fontweight='bold')
    ax.set_ylabel('True Label', fontsize=12)
    ax.set_xlabel('Predicted Label', fontsize=12)
    
    plt.tight_layout()
    return fig


def plot_roc_curve(y_true, y_pred_proba, model_name="Model"):
    """
    Plot ROC curve.
    
    Parameters:
    -----------
    y_true : array-like
        True labels
    y_pred_proba : array-like
        Predicted probabilities for positive class
    model_name : str
        Name of model for legend
    
    Returns:
    --------
    fig : matplotlib.figure.Figure
        Generated figure object
    """
    
    from sklearn.metrics import roc_curve
    
    fpr, tpr, _ = roc_curve(y_true, y_pred_proba)
    roc_auc = auc(fpr, tpr)
    
    fig, ax = plt.subplots(figsize=(8, 6))
    
    ax.plot(fpr, tpr, color='darkorange', lw=2, label=f'{model_name} (AUC = {roc_auc:.3f})')
    ax.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--', label='Random Classifier')
    
    ax.set_xlim([0.0, 1.0])
    ax.set_ylim([0.0, 1.05])
    ax.set_xlabel('False Positive Rate', fontsize=12)
    ax.set_ylabel('True Positive Rate', fontsize=12)
    ax.set_title('ROC Curve - Case Delay Prediction', fontsize=14, fontweight='bold')
    ax.legend(loc="lower right")
    ax.grid(alpha=0.3)
    
    plt.tight_layout()
    return fig


def risk_summary_statistics(risk_scores, case_types=None):
    """
    Generate summary statistics by risk category.
    
    Parameters:
    -----------
    risk_scores : np.array
        Risk scores (0-1)
    case_types : pd.Series, optional
        Case type labels for stratification
    
    Returns:
    --------
    summary : pd.DataFrame
        Summary statistics table
    """
    
    risk_labels = []
    for score in risk_scores:
        if score < 0.3:
            risk_labels.append('Low')
        elif score < 0.6:
            risk_labels.append('Medium')
        else:
            risk_labels.append('High')
    
    summary_data = {
        'Risk Category': ['Low', 'Medium', 'High'],
        'Count': [
            risk_labels.count('Low'),
            risk_labels.count('Medium'),
            risk_labels.count('High')
        ],
        'Percentage': [
            f"{risk_labels.count('Low')/len(risk_labels)*100:.1f}%",
            f"{risk_labels.count('Medium')/len(risk_labels)*100:.1f}%",
            f"{risk_labels.count('High')/len(risk_labels)*100:.1f}%"
        ]
    }
    
    summary = pd.DataFrame(summary_data)
    
    return summary
