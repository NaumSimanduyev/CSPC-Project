import os
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from data_processing import prepare_data

def calculate_means(df):
    mean_quality = df["quality"].mean()
    mean_alcohol = df["alcohol"].mean()

    print("\nAverage values:")
    print(f"Average quality: {mean_quality:.3f}")
    print(f"Average alcohol: {mean_alcohol:.3f}")
    return mean_quality, mean_alcohol


def calculate_descriptive(df):
    columns = [c for c in df.columns if c != "id"]
    descriptive = df[columns].agg(["mean", "median", "std", "min", "max"]).T

    print("\nDescriptive statistics:")
    print(descriptive)
    return descriptive


def quality_distribution(df):
    distribution = df["quality"].value_counts().sort_index()

    print("\nNumber of wines for each quality score:")
    print(distribution)
    return distribution


def correlation_all_features(df):
    features = [c for c in df.columns if c not in ("quality", "id")]
    correlations = pd.DataFrame({
        "pearson": df[features].corrwith(df["quality"], method="pearson"),
        "spearman": df[features].corrwith(df["quality"], method="spearman"),
    })
    correlations = correlations.sort_values("pearson", key=abs, ascending=False)

    print("\nCorrelation of each feature with quality (strongest first):")
    print(correlations)
    return correlations


def correlated_feature_pairs(df):
    features = [c for c in df.columns if c not in ("quality", "id")]
    matrix = df[features].corr()
    pairs = []
    for i in range(len(features)):
        for j in range(i + 1, len(features)):
            r = matrix.iloc[i, j]
            if abs(r) >= 0.5:
                pairs.append((features[i], features[j], r))
    pairs.sort(key=lambda pair: abs(pair[2]), reverse=True)

    print("\nStrongly correlated pairs of features (|r| >= 0.5):")
    for first, second, r in pairs:
        print(f"{first} and {second}: {r:.3f}")
    return pairs


def group_means_by_quality(df):
    features = [c for c in df.columns if c not in ("quality", "id")]
    groups = pd.cut(df["quality"], bins=[0, 4, 6, 10],
                    labels=["low (<=4)", "medium (5-6)", "high (>=7)"])

    group_means = df.groupby(groups, observed=True)[features].mean()
    group_means["count"] = df.groupby(groups, observed=True).size()

    print("\nAverage values by quality group:")
    print(group_means)
    return group_means


def count_outliers(df):
    columns = [c for c in df.columns if c != "id"]
    outliers = {}
    for column in columns:
        q1 = df[column].quantile(0.25)
        q3 = df[column].quantile(0.75)
        iqr = q3 - q1 
        is_outlier = (df[column] < q1 - 1.5 * iqr) | (df[column] > q3 + 1.5 * iqr)
        outliers[column] = int(is_outlier.sum())

    outliers = pd.Series(outliers)

    print("\nNumber of outliers in each column (IQR rule):")
    print(outliers)
    return outliers


def multiple_regression(df):
    features = [c for c in df.columns if c not in ("quality", "id")]
    X = StandardScaler().fit_transform(df[features])
    y = df["quality"]
    model = LinearRegression()
    model.fit(X, y)
    coefficients = pd.Series(model.coef_, index=features)
    coefficients = coefficients.sort_values(key=abs, ascending=False)
    r_squared = model.score(X, y)

    print("\nMultiple regression (standardized coefficients):")
    print(coefficients)
    print(f"R-squared: {r_squared:.4f}")
    return coefficients, r_squared



def save_results(df, results):
    os.makedirs("results", exist_ok=True)

    with open("results/analysis_results.txt", "w", encoding="utf-8") as f:
        f.write("MAIN ANALYSIS RESULTS\n\n")
        f.write(f"Number of observations: {len(df)}\n\n")

        f.write("1. Average values\n")
        f.write(f"Average quality: {results['mean_quality']:.3f}\n")
        f.write(f"Average alcohol: {results['mean_alcohol']:.3f}\n\n")

        f.write("2. Descriptive statistics\n")
        f.write(results["descriptive"].to_string() + "\n\n")

        f.write("3. Number of wines for each quality score\n")
        f.write(results["distribution"].to_string() + "\n\n")

        f.write("4. Correlation of each feature with quality\n")
        f.write(results["correlations"].to_string() + "\n\n")

        f.write("5. Strongly correlated pairs of features\n")
        for first, second, r in results["pairs"]:
            f.write(f"{first} and {second}: {r:.3f}\n")
        f.write("\n")

        f.write("6. Average values by quality group\n")
        f.write(results["group_means"].to_string() + "\n\n")

        f.write("7. Number of outliers in each column\n")
        f.write(results["outliers"].to_string() + "\n\n")

        f.write("8. Multiple regression (standardized coefficients)\n")
        f.write(results["coefficients"].to_string() + "\n")
        f.write(f"R-squared: {results['r_squared']:.4f}\n")
        
    print("\nResults saved to 'results/analysis_results.txt'")


def main():
    df = prepare_data()
    mean_quality, mean_alcohol = calculate_means(df)
    coefficients, r_squared = multiple_regression(df)
    save_results(df, {
        "mean_quality": mean_quality,
        "mean_alcohol": mean_alcohol,
        "descriptive": calculate_descriptive(df),
        "distribution": quality_distribution(df),
        "correlations": correlation_all_features(df),
        "pairs": correlated_feature_pairs(df),
        "group_means": group_means_by_quality(df),
        "outliers": count_outliers(df),
        "coefficients": coefficients,
        "r_squared": r_squared,
    })


if __name__ == "__main__":
    main()
