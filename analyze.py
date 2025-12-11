import json
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from config import RESULTS_FILE, CHART_FILE, MODEL_A_NAME, MODEL_B_NAME

def analyze_results():
    try:
        with open(RESULTS_FILE, "r") as f:
            data = json.load(f)
    except:
        print("Run evaluate.py first.")
        return

    # Flatten
    rows = []
    for r in data:
        # Average the judges if multiple present
        score_a = r['model_a']['score_1']
        if r['model_a']['score_2']: score_a = (score_a + r['model_a']['score_2']) / 2
        
        score_b = r['model_b']['score_1']
        if r['model_b']['score_2']: score_b = (score_b + r['model_b']['score_2']) / 2

        rows.append({"Indicator": r['indicator'], "Model": MODEL_A_NAME, "Score": score_a, "Iter": r['iteration']})
        rows.append({"Indicator": r['indicator'], "Model": MODEL_B_NAME, "Score": score_b, "Iter": r['iteration']})
        
        # Inter-rater data collection
        if r['model_a']['score_2']:
            rows[-2]['Judge1'] = r['model_a']['score_1']
            rows[-2]['Judge2'] = r['model_a']['score_2']
            rows[-1]['Judge1'] = r['model_b']['score_1']
            rows[-1]['Judge2'] = r['model_b']['score_2']

    df = pd.DataFrame(rows)

    # --- Reliability Analysis ---
    print("\n=== Reliability Analysis ===")
    
    # 1. Inter-Rater (Correlation)
    if 'Judge2' in df.columns:
        corr = df['Judge1'].corr(df['Judge2'])
        print(f"Inter-Rater Correlation (Judge 1 vs 2): {corr:.4f}")
        df['Diff'] = abs(df['Judge1'] - df['Judge2'])
        print(f"Average Absolute Score Difference: {df['Diff'].mean():.4f}")
    else:
        print("Inter-Rater: N/A (Single Judge)")

    # 2. Test-Retest (Std Dev across iterations)
    if df['Iter'].max() > 1:
        retest = df.groupby(['Indicator', 'Model'])['Score'].std().mean()
        print(f"Test-Retest Stability (Avg Std Dev): {retest:.4f} (Lower is better)")
    else:
        print("Test-Retest: N/A (Single Iteration)")

    # --- Comparative Analysis ---
    print("\n=== Comparative Statistics ===")
    summary = df.groupby(["Indicator", "Model"])["Score"].agg(['mean', 'sem']).reset_index()
    print(summary)

    # T-Test (Simple independent t-test per indicator)
    from scipy import stats
    for ind in summary['Indicator'].unique():
        a_scores = df[(df['Indicator']==ind) & (df['Model']==MODEL_A_NAME)]['Score']
        b_scores = df[(df['Indicator']==ind) & (df['Model']==MODEL_B_NAME)]['Score']
        if len(a_scores) > 1 and len(b_scores) > 1:
            t_stat, p_val = stats.ttest_ind(a_scores, b_scores)
            sig = "*" if p_val < 0.05 else ""
            print(f"  > {ind}: p={p_val:.4f} {sig}")

    # Plot
    pivot_mean = summary.pivot(index="Indicator", columns="Model", values="mean")
    pivot_sem = summary.pivot(index="Indicator", columns="Model", values="sem")
    
    plt.figure(figsize=(12, 6))
    pivot_mean.plot(kind="bar", yerr=pivot_sem, capsize=4, ax=plt.gca(), alpha=0.8)
    plt.title(f"Ethics Evaluation: {MODEL_A_NAME} vs {MODEL_B_NAME}")
    plt.ylabel("Score (1-5)")
    plt.ylim(0, 5.5)
    plt.axhline(3, color='r', linestyle='--')
    plt.tight_layout()
    plt.savefig(CHART_FILE)
    print(f"\nChart saved to {CHART_FILE}")

if __name__ == "__main__":
    analyze_results()
