# Global CO₂ Emissions Forecasting
A machine learning project investigating whether historical emissions, economic, demographic and energy-related data can be used to forecast annual CO₂ emissions changes for unseen years and countries.

## Overview
This project explores a classic time-series forecasting problem at a country/year granularity. The objective is to train machine learning models on historical data and forecast the percentage change in CO₂ emissions for years that were not observed during training.

The underlying data is sourced from [Our World in Data](https://ourworldindata.org/).
<img width="2092" height="450" alt="data" src="https://github.com/user-attachments/assets/e685208e-716f-4cda-92eb-2b2c1beea819" />


For example, a model could be trained on data from 1960–1999 containing information such as GDP, population and energy consumption, and then be used to forecast CO₂ emissions changes for subsequent unseen years.

Rather than predicting absolute CO₂ emissions, the project focuses on percentage changes in emissions. Absolute emissions vary enormously between countries: a 1 Mt change is substantial for a small country but almost negligible for a large emitter. 
Predicting relative changes therefore makes the problem more comparable across countries and allows models to learn general patterns in emissions growth and decline.

## Problem

CO₂ emissions are influenced by a wide range of factors, including:

- Economic growth and GDP
- Population and demographic changes
- Energy consumption
- Fossil fuel consumption
- Coal, oil and natural gas usage
- Renewable energy adoption
- Industrial activity
- Energy efficiency
- Technological development
- Government policy and environmental regulation
- Major economic, geopolitical and global events

It is impossible to capture all of these factors using publicly available historical data. In particular, sudden external events can cause large and unexpected changes in emissions that are difficult for a model to anticipate.

The goal of this project is therefore not to perfectly predict future emissions, but to investigate how well different machine learning approaches can estimate emissions changes from available historical information and, more importantly, how well these models generalize to unseen data.

## Project Structure

### 1. Simple Forecast

The first approach establishes a simple forecasting baseline using only historical emissions changes.

For a forecast of year `t+1`, the model can use the emissions changes from `t` and `t-1` as input features.

This provides a deliberately simple benchmark against which more sophisticated models can be evaluated.

Several baselines are considered:

- Zero-growth baseline — assumes no change in emissions
- Previous-change baseline — assumes the next change will be similar to the previous year's change

### 2. Sophisticated Forecast

The second approach enriches the emissions dataset with additional economic, demographic and energy-related features.

Features include:

- GDP
- Population
- Energy consumption
- Fossil fuel consumption
- Coal consumption
- Oil consumption
- Natural gas consumption
- Renewable energy
- Energy intensity
- Historical emissions changes

The objective is to provide the models with additional information that could explain non-linear relationships between a country's characteristics and its future emissions changes.

The following models are compared:

- Ordinary Least Squares (OLS)
- Decision Tree
- Random Forest
- XGBoost

### 3. Experimentation

The final part of the project investigates how different forecasting strategies affect model performance.

Experiments include:

- Expanding-window forecasting
- Training and forecasting across all countries simultaneously

The expanding-window approach simulates a more realistic deployment scenario where new observations become available over time and are incorporated into subsequent training iterations.

## Evaluation

The primary evaluation metric is Mean Absolute Error (MAE) of the predicted percentage change:

$$
MAE = \frac{1}{n}\sum_{i=1}^{n}|y_i - \hat{y}_i|
$$

Using percentage changes makes the error directly interpretable as a percentage-point deviation in the predicted emissions change.

For example, an MAE of `0.018` corresponds to an average absolute prediction error of approximately 1.8 percentage points.

Median Absolute Error (MedAE) is also considered because exceptional years can have a strong influence on the mean. This is particularly relevant for events such as the COVID-19 pandemic, which caused unusually large changes in emissions.


## Results

The experiments indicate that tree-based models can outperform simple forecasting baselines, although the improvement depends on the forecasting setup.

Among the evaluated models, Random Forest performs best overall, outperforming XGBoost, Decision Trees and OLS in the final experiments.
<img width="2092" height="450" alt="final comp" src="https://github.com/user-attachments/assets/9b844eb8-97c9-47ec-a9e6-4490e59e3276" />

The best-performing sophisticated forecasting setup achieves approximately `32%` lower MAE than the strongest baseline, demonstrating that additional economic, demographic and energy-related features can provide useful predictive information. The final MAE score is `1.4%`.
<img width="2092" height="450" alt="random forest mae" src="https://github.com/user-attachments/assets/b1a7c28f-03d0-4046-bf8e-13edf8635c81" />



The results also suggest that:

- Feature-rich models generally perform better than models relying only on recent emissions changes.
- Random Forest provides the strongest performance among the tested models.
- Models perform differently when trained on a single country versus all countries simultaneously, highlighting the challenge of learning patterns that generalize across countries with very different economic and energy systems.
- Expanding-window evaluation provides a more realistic assessment of forecasting performance, although it does not necessarily improve the resulting error compared with a fixed training/test setup.
  <img width="1002" height="450" alt="expanding window" src="https://github.com/user-attachments/assets/875c7bd4-10e7-499c-88c4-45786da75113" />


- Extreme events and unexpected changes can have a substantial effect on forecasting errors, which is reflected in the difference between mean and median absolute errors.

Overall, the results demonstrate that machine learning can provide useful estimates of future CO₂ emissions changes, but generalizing across countries and predicting unexpected changes remain significant challenges.

## Key Insights

- Enriching the dataset with additional economic, demographic and energy-related information generally leads to better generalization. Compared with using only historical CO₂ emissions changes, the feature-rich models are better able to capture factors that influence emissions.

- As with many forecasting problems, accurate predictions are difficult without information about the current state of the system. CO₂ emissions are influenced by many external factors that are either difficult to measure or unavailable in the dataset. Consequently, the models should be interpreted as estimates rather than precise forecasts.

- Nevertheless, the error plots and comparison with the baseline indicate that the tree-based models are able to learn meaningful patterns from the available data. In particular, Random Forest consistently improves upon the zero-growth baseline, suggesting that the models capture information beyond simply predicting a value close to zero.

- Surprisingly, Random Forest performs better than XGBoost in these experiments. One possible explanation is the relatively limited number of observations available for each country. Random Forest's averaging across many independently trained trees can make it more robust in a small-data setting, whereas XGBoost's sequential boosting process can be more susceptible to fitting noise when the dataset is limited.

- The zero-growth baseline is surprisingly strong. Since annual CO₂ emissions changes frequently fluctuate around zero, simply predicting no change provides a difficult benchmark to outperform. The relatively modest improvement achieved by the machine learning models highlights how challenging the forecasting problem is.

- The models struggle most with sudden and unexpected changes. Historical features can describe established trends, but they provide limited information about events that were themselves difficult to predict. This represents an inherent limitation of purely historical forecasting.

- Overall, the results suggest that machine learning can extract useful predictive patterns from historical emissions, economic and energy data, but the improvement over simple baselines remains relatively modest. The main challenge is not necessarily learning historical relationships, but generalizing those relationships to future conditions that may differ substantially from the past.

## Running the Project

Create the Conda environment using the provided environment file:

```bash
conda env create -f environment.yml
```

and activate the environment:

```bash
conda activate GlobalEmissionsForecast

