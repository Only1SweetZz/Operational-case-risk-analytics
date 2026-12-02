"""
Operational Case Risk & Backlog Dataset Generator

Generates a realistic, synthetic operational analytics dataset for portfolio use.
This script creates 1,000 simulated casework records with risk-based outcomes.

Author: Heather Jane Prescott
Date: 2026-12-02
"""

import os
import random
import numpy as np
import pandas as pd


def generate_case_dataset(n_cases=1000, seed=42):
    """
    Generate a synthetic operational casework dataset.

    Parameters:
    -----------
    n_cases : int
        Number of cases to generate (default: 1,000)
    seed : int
        Random seed for reproducibility (default: 42)

    Returns:
    --------
    pd.DataFrame
        DataFrame with 1,000 case records
    """

    # Set seed for reproducibility
    np.random.seed(seed)
    random.seed(seed)

    # Define categorical values
    case_types = ["refund", "audit", "inquiry", "identity_verification"]
    agents = [f"A{i}" for i in range(1, 21)]  # A1 through A20

    # Initialize list to store records
    data = []

    # Generate each case
    for i in range(n_cases):
        # Case characteristics
        case_id = f"CASE_{i+1:05d}"
        case_type = random.choice(case_types)
        case_age = np.random.randint(0, 181)
        complexity = np.random.randint(1, 6)
        agent = random.choice(agents)
        prior_contacts = np.random.randint(0, 11)
        docs_complete = np.random.choice([0, 1], p=[0.25, 0.75])

        # Risk-based delay calculation
        risk_score = (
            (complexity / 5.0 * 0.25) +
            (case_age / 180.0 * 0.25) +
            (prior_contacts / 10.0 * 0.10) +
            ((1 - docs_complete) * 0.30)
        )

        delay_probability = min(max(risk_score, 0), 1)
        case_delay = np.random.choice([0, 1], p=[1 - delay_probability, delay_probability])

        data.append([
            case_id,
            case_type,
            case_age,
            complexity,
            agent,
            prior_contacts,
            docs_complete,
            case_delay
        ])

    # Create DataFrame
    df = pd.DataFrame(data, columns=[
        "case_id",
        "case_type",
        "case_age_days",
        "workload_complexity",
        "agent_assigned",
        "prior_contact_count",
        "documentation_complete",
        "case_delay"
    ])

    return df


def main():
    """Main execution: Generate dataset and save to CSV."""

    print("🔄 Generating Operational Case Risk Dataset...")
    print("=" * 60)

    # Generate dataset
    df = generate_case_dataset(n_cases=1000, seed=42)

    # Display summary statistics
    print(f"\n✅ Dataset Created Successfully!")
    print(f"   Total Records: {len(df):,}")
    print(f"   Columns: {len(df.columns)}")

    print(f"\n📊 Dataset Preview:")
    print(df.head(10))

    print(f"\n📈 Summary Statistics:")
    print(df.describe())

    print(f"\n📋 Case Type Distribution:")
    print(df['case_type'].value_counts())

    print(f"\n⚠️  Delay Rate: {df['case_delay'].mean():.1%}")

    # Ensure output directory exists and save to CSV
    os.makedirs("data", exist_ok=True)
    output_path = "data/case_risk_dataset.csv"
    df.to_csv(output_path, index=False)
    print(f"\n💾 Dataset saved to: {output_path}")

    return df


if __name__ == "__main__":
    df = main()
