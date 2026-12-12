rule all:
    input:
        "results/tables/statistics_report.txt",
        "results/tables/entropy.csv",
        "results/tables/normality.csv",
        "results/tables/group_comparison.csv",
        "results/tables/confounder_alcohol.csv",
        "results/tables/pearson_correlation.csv",
        "results/analysis_results.txt",
        "results/figures/04_group_means_errorbars.png",
        "results/figures/02_qq_plots.png",
        "results/figures/05_confounder.png",
        "results/figures/03_correlation_with_quality.png",
        "results/figures/01_histograms.png"


rule analysis:
    input:
        "data/winequality-data.csv",
        "src/analysis.py",
        "src/data_processing.py"
    output:
        "results/analysis_results.txt"
    shell:
        "python src/analysis.py"


rule statistics:
    input:
        "data/winequality-data.csv",
        "src/stats_analysis.py",
        "src/data_processing.py",
        "src/visualization.py"
    output:
        tables=[
            "results/tables/statistics_report.txt",
            "results/tables/entropy.csv",
            "results/tables/normality.csv",
            "results/tables/group_comparison.csv",
            "results/tables/confounder_alcohol.csv",
            "results/tables/pearson_correlation.csv"
        ],
        figures=[
            "results/figures/04_group_means_errorbars.png",
            "results/figures/02_qq_plots.png",
            "results/figures/05_confounder.png",
            "results/figures/03_correlation_with_quality.png",
            "results/figures/01_histograms.png"
        ]
    shell:
        "python src/stats_analysis.py"
