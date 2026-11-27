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