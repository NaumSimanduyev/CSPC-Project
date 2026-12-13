# White Wine Quality

## Dataset Overview

The dataset contains physicochemical measurements and sensory quality scores of white wine samples from the Portuguese 'Vinho Verde' region.
It includes 11 input variables describing the chemical and physical properties of wine and 1 output variable representing its sensory quality score. 
The dataset used in this project also contains an id column, which identifies individual observations.

## Description of Variables

| Variable | Description | Unit
|---|---|---|
| id | A unique identifier assigned to each wine sample. It is used to distinguish observations and doesn't represent a physicochemical property of wine. | --
| fixed.acidity | Measures the concentration of non-volatile acids(that don't readily vaporize or escape as a gas) in wine, mainly tartaric acid(C4H6O6). These acids contribute to the overall acidity and chemical composition of wine. | g/dm³
| volatile.acidity | Measures the concentration of volatile acids(that readily vaporize or can be separated by distillation), mainly acetic acid(CH3COOH). Higher concentrations can affect the taste and aroma of wine.	| g/dm³
| citric.acid	| Represents the concentration of citric acid in wine. It is one of the organic acids contributing to the wine’s acidity and chemical composition. | g/dm³
| residual.sugar | Measures the amount of sugar remaining in wine after the fermentation process(alcoholic fermentation of glucose C6H12O6). It is related to the sweetness of the final product. | g/dm³
| chlorides | Represents the concentration of chlorides in wine, expressed as sodium chloride(NaCl). It provides information about the salt content of the sample. | g/dm³
| free.sulfur.dioxide | Measures the concentration of free sulfur dioxide(SO2) in wine. It is part of the sulfur dioxide(SO2) content present in an unbound form. | mg/dm³
| total.sulfur.dioxide | Represents the total concentration of sulfur dioxide(SO2), including both free and bound forms. It provides information about the overall sulfur dioxide(SO2) content of wine. | mg/dm³
| density | Measures the mass of wine per unit of volume. It is a physical property influenced by the composition of the wine, including its sugar and alcohol content. | g/cm³
| pH | Indicates the acidity level of wine. Lower pH values correspond to higher acidity, while higher values indicate lower acidity. | Dimensionless
| sulphates | Measures the sulphate content, expressed as potassium sulphate(K2SO4). It represents one of the chemical components measured in the wine samples. | g/dm³
| alcohol | Represents the alcohol concentration in wine, expressed as a percentage of volume. | % vol.
| quality | Represents the sensory quality score assigned to the wine based on sensory evaluation. It is the output variable used to investigate the relationship between physicochemical properties and wine quality. | score(0–10)

## Variable Classification

The variables can be divided into three main groups:

Identifier:
* id - used to identify individual wine samples.

Input Variables (Features):
* fixed.acidity
* volatile.acidity
* citric.acid
* residual.sugar
* chlorides
* free.sulfur.dioxide
* total.sulfur.dioxide
* density
* pH
* sulphates
* alcohol

These 11 variables describe the physicochemical properties of the wine samples.

Output Variable (Target):
* quality - represents the sensory quality score.

## Important Notes

* The id column is an identifier and should not be treated as a physicochemical feature during statistical analysis.
* The 11 input variables are numerical measurements.
* The quality variable is an integer-valued ordered score.
* The dataset contains measurements of white wine samples only.
* The physicochemical variables are based on laboratory tests, while the quality variable is based on sensory evaluation.

## How to Run

Run all commands from the repository root.

```bash
conda env create -f environment.yml
conda activate cspc_pj
snakemake -c1 --forceall  
python -m pytest        
```

## Project Structure

| Path | Content |
|---|---|
| `src/data_processing.py` | Data loading, checks and cleaning |
| `src/analysis.py` | Descriptive statistics, correlations, outliers, regression |
| `src/stats_analysis.py` | Normality tests, group comparisons, confounder check, entropy |
| `src/visualization.py` | Figures |
| `tests/` | Unit tests |
| `results/` | Generated reports, tables and figures |

## Method

* **Duplicates:** 620 of the 3918 rows are identical to another row in all 11 measurements and in quality, differing only in `id`. We treat them as repeated entries and remove them, leaving 3298 observations. The data cannot prove that they are not separate wines.
* **Outliers:** they are counted with the IQR rule and kept.
* **Quality groups:** `analysis.py` describes three groups (low <=4, medium 5-6, high >=7). The hypothesis tests use two larger groups (<=5 and >=6), because the low group is small (143 wines).
* **Hypothesis tests:** Shapiro-Wilk decides between the t-test and the Mann-Whitney test. A difference is significant if p < 0.05.

## Findings

* **Alcohol** has the strongest linear relationship with quality (r = 0.47).
* **Alcohol as a confounder:** among wines with 10.0-10.8% alcohol, the correlation of density with quality drops from -0.34 to -0.04, and that of chlorides from -0.22 to -0.06. Much of their relationship with quality appears to be shared with alcohol.
* **Volatile acidity** behaves differently: its negative correlation becomes stronger inside the same band (-0.19 to -0.33).
* **Group comparison:** 9 of the 11 variables differ significantly between the two quality groups (p < 0.05). Citric acid and free sulfur dioxide do not.
* **Regression:** the 11 variables together explain about 30% of the variance in quality (R² = 0.30).

## Limitations

* The data is observational, so these relationships do not show causation.
* Quality is an ordered integer score, and linear regression treats it as continuous.
* We run 11 tests at the 0.05 level, so one or two significant results can appear by chance; the borderline one is sulphates (p = 0.035).
* Several features are strongly correlated (for example density and alcohol), so individual regression coefficients are unstable.
* R² is measured on the same data used to fit the model.

## Contribution Table

| Author | Role | Contributions
|---|---|---|
| Narmin Gasimova | Project Coordinator & Dataset Curator. | Analysed data (including data types and handling of missing data). Collaboratively developed the research topic. Set up and divided up work to support research. Developed data preprocessing. Processed data. Conducted preliminary analysis.
| Aylin Batiyeva | Literature Review. | Performed a detailed literature review, wrote ‘References’, and gave reasons to support our selected research approach. Also helped to check the science behind our findings. Created a LaTeX list of references.
| Naum Simanduyev | Main Data Analysis. | Carried out statistical analysis and hypothesis testing (where applicable); created all plots, figures, and result tables; interpreted the visualizations.
| Timofey Yarkovoy | Statistics & Visualization. | Developed the core Python analysis code; applied appropriate analytical methods from the course; executed all required computations; archived the numerical results.
| Zahra Ahmadzada | Reproducibility & Testing. | Set up the project environment (environment.yml / requirements.txt); created the Snakefile; integrated individual scripts into a unified pipeline; wrote pytest tests; verified that the project runs cleanly from a fresh GitHub checkout.
| Javid Asadov | Scientific Paper & Integration. | Designed the LaTeX paper structure; assembled Introduction, Methodology, Results, and Conclusions from team materials; ensured compliance with the 5-6 page limit; prepared the contribution table; jointly reviewed the README; performed final checks of the ZIP archive and overall formatting.

## Data Source

P. Cortez, A. Cerdeira, F. Almeida, T. Matos, J. Reis. *Modeling wine preferences by data mining from physicochemical properties.* Decision Support Systems, 47(4), 547-553, 2009.