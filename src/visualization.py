import os

import numpy as np
import matplotlib
matplotlib.use("Agg") # writing in the file (without opening a window)
import matplotlib.pyplot as plt
from scipy import stats

FIG_DIR = os.path.join("results", "figures")

def save(name):
    os.makedirs(FIG_DIR, exist_ok=True)
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, name), dpi=150)
    plt.close()


def plot_histograms(df):
    fig, axes = plt.subplots(3, 4, figsize=(15, 9))
    for ax, c in zip(axes.ravel(), df.columns):
        ax.hist(df[c], bins=30)
        ax.set_title(c)
    save("01_histograms.png")


def plot_qq(df):
    fig, axes = plt.subplots(3, 4, figsize=(15, 9))
    for ax, c in zip(axes.ravel(), df.columns):
        stats.probplot(df[c], dist="norm", plot=ax)  
        ax.set_title(c)
        ax.set_xlabel("")
        ax.set_ylabel("")
    save("02_qq_plots.png")


def plot_correlation_with_quality(corr):
    t = corr.iloc[::-1]
    plt.figure(figsize=(8, 5))
    plt.barh(t.index, t["r"])
    plt.axvline(0, color="black", lw=0.8)
    plt.xlabel("Pearson r with quality")
    save("03_correlation_with_quality.png")


def plot_group_means(table, features):
    fig, axes = plt.subplots(3, 4, figsize=(14, 9))
    for ax, f in zip(axes.ravel(), features):
        r = table.loc[f]
        ax.errorbar([0, 1], [r["mean_low"], r["mean_high"]],
                    yerr=[2 * r["se_low"], 2 * r["se_high"]], fmt="o", capsize=6)
        ax.set_xticks([0, 1])
        ax.set_xticklabels(["quality<=5", "quality>=6"])
        ax.set_xlim(-0.5, 1.5)
        ax.set_title(f"{f} (p={r['p']:.2g})", fontsize=9)
    for ax in axes.ravel()[len(features):]:
        ax.axis("off")
    save("04_group_means_errorbars.png")


def plot_confounder(table, confounder):
    x = np.arange(len(table))
    plt.figure(figsize=(9, 5))
    plt.bar(x - 0.2, table["r_all"], 0.4, label="all wines")
    plt.bar(x + 0.2, table["r_band"], 0.4, label=f"narrow {confounder} band")
    plt.xticks(x, table.index, rotation=45, ha="right")
    plt.axhline(0, color="black", lw=0.8)
    plt.ylabel("Pearson r with quality")
    plt.legend()
    save("05_confounder.png")