import os
import numpy as np
import pandas as pd
from scipy import stats
import visualization as viz #our python file
from data_processing import prepare_data #func from our python file

TABLE_DIR = os.path.join("results", "tables")
ALPHA = 0.05

def normality_table(df):
    rows = []
    for c in df.columns:
        W, p = stats.shapiro(df[c])
        rows.append({"variable": c, "W": W, "p": p, "verdict": "NOT normal" if p < ALPHA else "normal"})
    return pd.DataFrame(rows).set_index("variable")

def pearson_table(df, features, target="quality"):
    rows = []
    for f in features:
        r, p = stats.pearsonr(df[f], df[target])
        rows.append({"feature": f, "r": r, "p": p})
    table = pd.DataFrame(rows).set_index("feature")
    return table.sort_values("r", key=abs, ascending=False)


def standard_error(x):
    return x.std(ddof=1)/np.sqrt(len(x)) 


def confidence_interval(x): # ~95%
    se = standard_error(x)
    return x.mean() - 2*se, x.mean() + 2*se  


def compare_groups(df, features, threshold=5):
    low = df[df["quality"] <= threshold]
    high = df[df["quality"] > threshold]
    rows = []
    for f in features:
        a, b = low[f], high[f]
        normal = stats.shapiro(a)[1] >= ALPHA and stats.shapiro(b)[1] >= ALPHA
        if normal:
            test, p = "t-test", stats.ttest_ind(b, a)[1]
        else:
            test, p = "Mann-Whitney", stats.mannwhitneyu(b, a)[1]
        rows.append({
            "feature": f,
            "mean_low": a.mean(), "se_low": standard_error(a),
            "mean_high": b.mean(), "se_high": standard_error(b),
            "diff": b.mean() - a.mean(),
            "test": test, "p": p,
            "decision": "reject H0" if p < ALPHA else "fail to reject H0",
        })
    table = pd.DataFrame(rows).set_index("feature")
    table.attrs["n_low"], table.attrs["n_high"] = len(low), len(high)
    return table.sort_values("p")

def confounder_table(df, features, confounder="alcohol", low=0.4, high=0.6):
    lo, hi = df[confounder].quantile(low), df[confounder].quantile(high)
    band = df[(df[confounder] >= lo) & (df[confounder] <= hi)]
    rows = []
    for f in features:
        if f == confounder:
            continue
        r_all, p_all = stats.pearsonr(df[f], df["quality"])
        r_band, p_band = stats.pearsonr(band[f], band["quality"])
        rows.append({"feature": f, "r_all": r_all, "p_all": p_all, "r_band": r_band, "p_band": p_band})
    table = pd.DataFrame(rows).set_index("feature")
    table.attrs["band"] = f"{confounder} from {lo:.2f} to {hi:.2f}, n={len(band)}"
    return table.sort_values("r_all", key=abs, ascending=False)


def entropy(values):
    p = pd.Series(values).value_counts(normalize=True)
    return float(-(p * np.log2(p)).sum())


def entropy_table(df, confounder="alcohol"):
    median = df[confounder].median()
    rows = {
        "all wines": entropy(df["quality"]),
        f"{confounder} <= median": entropy(df.loc[df[confounder] <= median, "quality"]),
        f"{confounder} > median": entropy(df.loc[df[confounder] > median, "quality"]),
    }
    return pd.DataFrame({"entropy_bits": rows})



def main():
    os.makedirs(TABLE_DIR, exist_ok=True)
    df = prepare_data()
    features = [c for c in df.columns if c != "quality"]
    report = ["WINE QUALITY: STATISTICS\n"]

    def emit(title, table, name):
        text = f"\n{title}\n{table.to_string(float_format=lambda x: f'{x:.4g}')}"
        print(text)
        report.append(text)
        table.to_csv(os.path.join(TABLE_DIR, name + ".csv"))

    viz.plot_histograms(df)
    viz.plot_qq(df)
    emit("1. Normality (Shapiro-Wilk, H0: data is normal)", normality_table(df), "normality")

    corr = pearson_table(df, features)
    emit("2. Pearson correlation with quality", corr, "pearson_correlation")
    viz.plot_correlation_with_quality(corr)

    groups = compare_groups(df, features)
    emit(f"3. Low (quality<=5, n={groups.attrs['n_low']}) vs good (quality>=6, n={groups.attrs['n_high']}); "
         "test chosen by Shapiro-Wilk", groups, "group_comparison")
    viz.plot_group_means(groups, features)

    ctrl = confounder_table(df, features)
    emit(f"4. Confounder check: r with quality overall vs inside a narrow band ({ctrl.attrs['band']})",
         ctrl, "confounder_alcohol")
    viz.plot_confounder(ctrl, "alcohol")

    emit("5. Entropy of quality scores", entropy_table(df), "entropy")

    with open(os.path.join(TABLE_DIR, "statistics_report.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(report))


if __name__ == "__main__":
    main()