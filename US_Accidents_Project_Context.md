# US Accidents Notebook Audit, Graph Export, and Project Context

Date prepared: 2026-05-07  
Workspace: `c:\Users\Moe\Desktop\bigdata`  
Notebook reviewed: `US Accidents Comprehensive Visual Analysis.ipynb`  
Graph output folder: `notebook_graphs`

This document is intended as detailed context for an AI-assisted project report. It records what was done in this workspace, what the notebook appears to do, what tools and methods it uses, what results are visible in the saved outputs, and what issues must not be hidden.

## 1. What We Did In This Workspace

We inspected the root notebook as a saved Jupyter/Databricks notebook file. The notebook contains 87 cells and is stored as `nbformat` 4.0. It has no standard `kernelspec` metadata in the saved notebook metadata.

We did not rerun the Spark notebook locally. The data source path is a Databricks volume path, and the notebook depends on a Spark/Databricks runtime with `spark`, `display`, and DBFS/Volumes access. Instead, we verified the saved notebook structure, code, cell outputs, embedded HTML tables, stream outputs, and embedded image outputs.

We exported every embedded PNG graph found in notebook cell outputs. The export was done directly from the saved `image/png` output payloads in the notebook JSON. That means the exported images are the exact rendered plot outputs stored in the notebook, not regenerated plots.

We used:

- PowerShell for local file inspection.
- Python standard library modules `json`, `base64`, `pathlib`, and `struct` to parse the notebook, decode embedded PNG data, write image files, and verify PNG dimensions.
- Read-only notebook inspection to extract metrics and visible findings.
- A read-only sub-agent audit to independently summarize the notebook outputs and flag inconsistencies.

## 2. Artifacts Created

Created folder:

`notebook_graphs`

Created markdown document:

`US_Accidents_Project_Context.md`

The notebook itself was not edited.

## 3. Graph Export Manifest

All 21 embedded PNG graph outputs were exported and verified as PNG files with readable dimensions.

| No. | Notebook cell/output | Exported file | Dimensions | What it represents |
|---:|---|---|---|---|
| 1 | Cell 6 output 1 | `notebook_graphs/01_severity_distribution.png` | 989x590 | Accident severity distribution across severity levels 1-4. |
| 2 | Cell 7 output 1 | `notebook_graphs/02_top_15_states_by_accident_count.png` | 1182x690 | Top 15 US states by accident count. |
| 3 | Cell 8 output 1 | `notebook_graphs/03_top_20_cities_by_accident_count.png` | 1186x790 | Top 20 city/state combinations by accident count. |
| 4 | Cell 9 output 1 | `notebook_graphs/04_hourly_accident_distribution_rush_hour.png` | 1389x590 | Accident counts by hour of day with rush-hour periods highlighted. |
| 5 | Cell 10 output 1 | `notebook_graphs/05_day_of_week_accident_distribution.png` | 1189x590 | Accident counts by day of week. |
| 6 | Cell 11 output 1 | `notebook_graphs/06_monthly_accident_trends_2016_2023.png` | 1589x690 | Monthly accident trend from 2016 to 2023. |
| 7 | Cell 12 output 1 | `notebook_graphs/07_top_weather_conditions_during_accidents.png` | 1186x690 | Top 15 weather conditions during accidents. |
| 8 | Cell 13 output 1 | `notebook_graphs/08_temperature_range_accident_distribution.png` | 1189x590 | Accident distribution by temperature ranges. |
| 9 | Cell 14 output 1 | `notebook_graphs/09_visibility_condition_accident_distribution.png` | 989x590 | Accident distribution by visibility ranges. |
| 10 | Cell 15 output 1 | `notebook_graphs/10_road_feature_accident_counts.png` | 1184x590 | Counts of accidents where selected road features are present. |
| 11 | Cell 16 output 1 | `notebook_graphs/11_severity_by_weather_condition_heatmap.png` | 962x790 | Heatmap of accident severity by weather condition. |
| 12 | Cell 29 output 1 | `notebook_graphs/12_street_type_accident_distribution.png` | 1383x790 | Distribution of extracted street types. |
| 13 | Cell 30 output 1 | `notebook_graphs/13_top_10_street_types_pie_chart.png` | 1189x789 | Pie chart for the top 10 extracted street types. |
| 14 | Cell 39 output 1 | `notebook_graphs/14_missing_values_by_column.png` | 1785x790 | Missing-value visualization by column. |
| 15 | Cell 41 output 2 | `notebook_graphs/15_data_type_distribution.png` | 989x590 | Dataset column count by Spark data type. |
| 16 | Cell 44 output 1 | `notebook_graphs/16_comprehensive_severity_analysis.png` | 1583x1190 | Multi-panel severity analysis. |
| 17 | Cell 48 output 1 | `notebook_graphs/17_rush_hour_temporal_analysis.png` | 1585x1189 | Multi-panel rush-hour and temporal accident analysis. |
| 18 | Cell 50 output 1 | `notebook_graphs/18_seasonal_accident_patterns.png` | 1590x1189 | Multi-panel seasonal and monthly accident pattern analysis. |
| 19 | Cell 54 output 1 | `notebook_graphs/19_weather_risk_feature_analysis.png` | 1787x1189 | Multi-panel weather risk feature analysis. |
| 20 | Cell 77 output 1 | `notebook_graphs/20_original_vs_pca_model_comparison.png` | 1589x1190 | Model comparison between original features and PCA features. |
| 21 | Cell 87 output 2 | `notebook_graphs/21_automl_baseline_model_comparison.png` | 1813x1126 | Comprehensive baseline and AutoML model comparison. |

### Figure Reference Gallery

The figures below are linked directly to the exported graph files. These same figure numbers are referenced throughout the analysis sections.

![Figure 1: Severity distribution](notebook_graphs/01_severity_distribution.png)

_Figure 1. Severity distribution across the 7.7M accident records. This graph is the first visual evidence that severity level 2 dominates the dataset._

![Figure 2: Top 15 states by accident count](notebook_graphs/02_top_15_states_by_accident_count.png)

_Figure 2. Top 15 states by accident count. California is visually separated from the rest of the states, followed by Florida and Texas._

![Figure 3: Top 20 cities by accident count](notebook_graphs/03_top_20_cities_by_accident_count.png)

_Figure 3. Top 20 city/state accident counts. Miami, Houston, Los Angeles, Charlotte, and Dallas form the leading group in the saved output._

![Figure 4: Hourly accident distribution](notebook_graphs/04_hourly_accident_distribution_rush_hour.png)

_Figure 4. Accident distribution by hour of day. Morning and evening commute periods are highlighted and align with the largest hourly counts._

![Figure 5: Day-of-week accident distribution](notebook_graphs/05_day_of_week_accident_distribution.png)

_Figure 5. Accident distribution by day of week. Weekday accident totals are much higher than Sunday and Saturday in the saved output._

![Figure 6: Monthly accident trends](notebook_graphs/06_monthly_accident_trends_2016_2023.png)

_Figure 6. Monthly accident trend from 2016 to 2023. This line chart gives the long-range time-series view that supports the monthly and seasonal discussion._

![Figure 7: Top weather conditions](notebook_graphs/07_top_weather_conditions_during_accidents.png)

_Figure 7. Top weather conditions during accidents. The largest categories are common conditions such as Fair, Mostly Cloudy, Cloudy, and Clear._

![Figure 8: Temperature range distribution](notebook_graphs/08_temperature_range_accident_distribution.png)

_Figure 8. Accident distribution by temperature range. Moderate and warm ranges account for the largest visible portions of accident records._

![Figure 9: Visibility condition distribution](notebook_graphs/09_visibility_condition_accident_distribution.png)

_Figure 9. Accident distribution by visibility range. Most records fall under good visibility, so poor visibility is not the most common accident context._

![Figure 10: Road feature accident counts](notebook_graphs/10_road_feature_accident_counts.png)

_Figure 10. Counts of accidents with selected road features present. Crossing and junction are the largest of the displayed road-feature counts._

![Figure 11: Severity by weather heatmap](notebook_graphs/11_severity_by_weather_condition_heatmap.png)

_Figure 11. Severity by weather condition heatmap. This figure links the weather analysis to severity distribution and helps show whether high-volume weather categories also dominate severity counts._

![Figure 12: Street type distribution](notebook_graphs/12_street_type_accident_distribution.png)

_Figure 12. Accident distribution by extracted street type. Interstate and Road are the largest extracted street-type categories._

![Figure 13: Top 10 street types pie chart](notebook_graphs/13_top_10_street_types_pie_chart.png)

_Figure 13. Top 10 street-type shares. This complements Figure 12 by showing proportional contribution among the leading street categories._

![Figure 14: Missing values by column](notebook_graphs/14_missing_values_by_column.png)

_Figure 14. Missing-value visualization. Precipitation and wind chill have the highest missingness and should be discussed in data-quality limitations._

![Figure 15: Data type distribution](notebook_graphs/15_data_type_distribution.png)

_Figure 15. Spark data type distribution. The dataset mixes boolean, string, double, timestamp, and integer fields, which motivates type-aware feature engineering._

![Figure 16: Comprehensive severity analysis](notebook_graphs/16_comprehensive_severity_analysis.png)

_Figure 16. Multi-panel severity analysis. This figure expands Figure 1 with multiple views of severity counts, shares, cumulative distribution, and imbalance._

![Figure 17: Rush-hour temporal analysis](notebook_graphs/17_rush_hour_temporal_analysis.png)

_Figure 17. Multi-panel rush-hour analysis. This figure is useful for report discussion about commuting periods, rush-hour grouping, and severity behavior by time._

![Figure 18: Seasonal accident patterns](notebook_graphs/18_seasonal_accident_patterns.png)

_Figure 18. Multi-panel seasonal pattern analysis. Winter and fall stand out as the leading seasons in the saved output._

![Figure 19: Weather risk feature analysis](notebook_graphs/19_weather_risk_feature_analysis.png)

_Figure 19. Multi-panel weather risk analysis. This figure documents the engineered weather risk score and the dominance of low-risk weather records._

![Figure 20: Original versus PCA model comparison](notebook_graphs/20_original_vs_pca_model_comparison.png)

_Figure 20. Comparison between original-feature models and PCA-feature models. This figure supports the dimensionality-reduction section, while the leakage caveat still applies to regression results._

![Figure 21: AutoML and baseline model comparison](notebook_graphs/21_automl_baseline_model_comparison.png)

_Figure 21. Comprehensive comparison of baseline and tuned model outputs. This graph should be interpreted as Spark ML grid-search comparison, not full AutoML._

Verification performed:

- Counted image outputs in the notebook: 21.
- Exported image files: 21.
- Verified PNG headers and dimensions for all 21 images.
- Listed exported files and byte sizes after writing.

## 4. Dataset Source And Runtime Assumptions

The notebook loads the dataset with Spark:

```python
df = spark.read.csv(
    "/Volumes/ideaspace_trining/default/myvol/US_Accidents_March23.csv",
    header=True,
    inferSchema=True
)
display(df)
```

The dataset is the US Accidents March 2023 CSV, stored in a Databricks volume path:

`/Volumes/ideaspace_trining/default/myvol/US_Accidents_March23.csv`

The notebook uses Databricks-style display output and PySpark DataFrames. It assumes a live Spark session and access to the above volume. The saved cell 1 output contains a `CommandCancelledException` for the initial display, so the first visual display was cancelled. Later cells still contain outputs, meaning the notebook had working state during some previous execution.

Visible dataset size after early preprocessing:

- Rows: 7,728,394
- Columns after early dropping: 36, according to cell 3 output
- Columns after `Street_Type` is added: 37, according to cell 35 output

## 5. Preprocessing And Data Quality Work

The notebook performs an early column drop to remove fields considered unnecessary for the analysis. The saved output says 10 columns were dropped and 36 columns remained.

Columns shown as dropped in the saved output:

- `Source`
- `Description`
- `Country`
- `Zipcode`
- `Airport_Code`
- `End_Lat`
- `End_Lng`
- `Civil_Twilight`
- `Nautical_Twilight`
- `Astronomical_Twilight`

Important reproducibility problem: the current saved source code for the drop cell lists 13 columns, not 10. It additionally includes:

- `Precipitation(in)`
- `Wind_Chill(F)`
- `End_Time`

This matters because later executed outputs and later source code still depend on `Precipitation(in)`, `Wind_Chill(F)`, and `End_Time`. If the current notebook source is rerun top-to-bottom exactly as saved, later cells may fail or produce different results because the current source no longer matches the executed output state.

Data quality outputs:

- Total records: 7,728,394
- Total features after `Street_Type`: 37
- Duplicate records by `ID`: 0
- Unique IDs: 7,728,394
- Total missing values: 5,940,681

Figure 14 is the main visual reference for missingness. It makes the data-quality problem easy to see because `Precipitation(in)` and `Wind_Chill(F)` stand out far above the other missing-value columns. Figure 15 supports the schema discussion by showing the mixed Spark data types used by the later feature engineering steps.

Columns with highest missingness:

| Column | Missing count | Missing percentage |
|---|---:|---:|
| `Precipitation(in)` | 2,203,586 | 28.512858% |
| `Wind_Chill(F)` | 1,999,019 | 25.865904% |
| `Wind_Speed(mph)` | 571,233 | 7.391355% |
| `Visibility(mi)` | 177,098 | 2.291524% |
| `Wind_Direction` | 175,206 | 2.267043% |
| `Humidity(%)` | 174,144 | 2.253301% |
| `Weather_Condition` | 173,459 | 2.244438% |
| `Temperature(F)` | 163,853 | 2.120143% |
| `Pressure(in)` | 140,679 | 1.820288% |
| `Weather_Timestamp` | 120,228 | 1.555666% |

Data type distribution after `Street_Type`:

| Spark data type | Column count |
|---|---:|
| `BooleanType()` | 13 |
| `StringType()` | 10 |
| `DoubleType()` | 10 |
| `TimestampType()` | 3 |
| `IntegerType()` | 1 |

## 6. Exploratory Data Analysis Findings

### Severity Distribution

The dataset is heavily imbalanced toward severity level 2.

Use Figure 1 as the simple severity-distribution graphic and Figure 16 as the more complete severity-analysis graphic. Figure 1 is useful for a report overview because it communicates the imbalance quickly. Figure 16 is better when discussing class share, cumulative distribution, and the need for imbalance-aware modeling.

| Severity | Count | Percentage |
|---:|---:|---:|
| 1 | 67,366 | 0.87% |
| 2 | 6,156,981 | 79.67% |
| 3 | 1,299,337 | 16.81% |
| 4 | 204,710 | 2.65% |

The visible output reports a class imbalance ratio of 91.40:1. Any severity prediction report should discuss this imbalance because accuracy alone can be misleading.

### Geographic Distribution

Figures 2 and 3 are the geographic references. Figure 2 shows the state-level concentration, where California is the dominant state in the saved output. Figure 3 moves the same discussion to city/state level and shows that accident concentration is not only a state-level pattern; specific metro areas such as Miami, Houston, and Los Angeles lead the city ranking.

Top states by accident count:

| State | Count |
|---|---:|
| CA | 1,741,433 |
| FL | 880,192 |
| TX | 582,837 |
| SC | 382,557 |
| NY | 347,960 |
| NC | 338,199 |
| VA | 303,301 |
| PA | 296,620 |
| MN | 192,084 |
| OR | 179,660 |

Top city/state combinations:

| City | State | Count |
|---|---|---:|
| Miami | FL | 186,768 |
| Houston | TX | 169,428 |
| Los Angeles | CA | 156,491 |
| Charlotte | NC | 138,345 |
| Dallas | TX | 130,303 |
| Orlando | FL | 109,690 |
| Austin | TX | 96,604 |
| Raleigh | NC | 86,066 |
| Nashville | TN | 72,670 |
| Baton Rouge | LA | 71,588 |

### Temporal Patterns

Figures 4, 5, 6, 17, and 18 support the temporal analysis. Figure 4 shows hour-of-day behavior and makes the morning and evening rush-hour peaks visible. Figure 5 summarizes weekday versus weekend behavior. Figure 6 provides the long monthly trend. Figure 17 expands the rush-hour analysis into multiple views, while Figure 18 connects the monthly results to seasonality.

Hourly accident distribution shows rush-hour peaks. The highest visible hourly counts are:

| Hour | Count |
|---:|---:|
| 7 | 587,472 |
| 16 | 581,969 |
| 8 | 577,576 |
| 17 | 576,015 |
| 15 | 525,855 |

Day-of-week counts, using Spark `dayofweek` numbering where 1 is Sunday and 7 is Saturday:

| DayOfWeek | Count |
|---:|---:|
| 1 | 562,744 |
| 2 | 1,210,921 |
| 3 | 1,290,929 |
| 4 | 1,312,389 |
| 5 | 1,316,229 |
| 6 | 1,366,499 |
| 7 | 668,683 |

Seasonal pattern:

| Season | Count | Percentage |
|---|---:|---:|
| Winter | 2,258,273 | 29.22% |
| Fall | 2,086,676 | 27.00% |
| Spring | 1,700,071 | 22.00% |
| Summer | 1,683,374 | 21.78% |

Monthly totals:

| Month | Count | Percentage |
|---|---:|---:|
| Jan | 751,946 | 9.73% |
| Feb | 658,984 | 8.53% |
| Mar | 554,595 | 7.18% |
| Apr | 587,300 | 7.60% |
| May | 558,176 | 7.22% |
| Jun | 571,373 | 7.39% |
| Jul | 512,335 | 6.63% |
| Aug | 599,666 | 7.76% |
| Sep | 651,381 | 8.43% |
| Oct | 675,130 | 8.74% |
| Nov | 760,165 | 9.84% |
| Dec | 847,343 | 10.96% |

### Weather And Environment

Figures 7, 8, 9, 11, and 19 are the weather and environment references. Figure 7 shows that most accident records occur under common weather labels, not extreme weather labels. Figures 8 and 9 show that moderate/warm temperatures and good visibility dominate the saved records. Figure 11 connects weather conditions back to severity. Figure 19 is the main reference for the engineered weather risk score.

Top weather conditions:

| Weather condition | Count |
|---|---:|
| Fair | 2,560,802 |
| Mostly Cloudy | 1,016,195 |
| Cloudy | 817,082 |
| Clear | 808,743 |
| Partly Cloudy | 698,972 |
| Overcast | 382,866 |
| Light Rain | 352,957 |
| Scattered Clouds | 204,829 |
| null | 173,459 |
| Light Snow | 128,680 |

Temperature ranges:

| Temperature range | Count |
|---|---:|
| Moderate, 50-70 F | 2,705,163 |
| Warm, 70-85 F | 2,222,542 |
| Cold, 32-50 F | 1,370,114 |
| Hot, greater than 85 F | 723,482 |
| Below freezing, less than 32 F | 543,240 |

Visibility ranges:

| Visibility range | Count |
|---|---:|
| Good, greater than 10 mi | 6,101,076 |
| Moderate, 5-10 mi | 826,296 |
| Poor, 1-5 mi | 506,793 |
| Very poor, less than 1 mi | 117,131 |

Weather risk score distribution:

| Weather risk score | Count | Percentage | Label |
|---:|---:|---:|---|
| 0 | 5,212,479 | 67.45% | Low |
| 1 | 1,663,666 | 21.53% | Low |
| 2 | 348,689 | 4.51% | Medium |
| 3 | 420,499 | 5.44% | Medium |
| 4 | 81,712 | 1.06% | High |
| 5 | 1,349 | 0.02% | High |

Bad weather impact:

| Weather grouping | Count | Percentage |
|---|---:|---:|
| Bad weather | 811,976 | 10.51% |
| Normal weather | 6,916,418 | 89.49% |

### Road Features

Figure 10 is the road-feature reference. It shows the relative frequency of selected infrastructure flags in accident records, with crossing and junction counts standing out among the displayed features.

Visible counts for selected road features:

| Feature | Count |
|---|---:|
| Junction | 571,342 |
| Crossing | 873,763 |
| Railway | 66,979 |
| Roundabout | 249 |
| Bump | 3,514 |
| Give_Way | 36,582 |

## 7. Street Type Engineering

Figures 12 and 13 are the street-type references. Figure 12 is best for reading exact relative order among extracted street types. Figure 13 is useful for report narrative because it shows how much the top 10 categories dominate the extracted street-type distribution.

The notebook creates a new `Street_Type` feature from the `Street` column using regular expression rules. Examples of categories include `Street`, `Road`, `Avenue`, `Boulevard`, `Drive`, `Lane`, `Highway`, `Freeway`, `Expressway`, and `Interstate`.

The saved outputs report:

- Total accidents: 7,728,394
- Accidents with identified street type: 6,618,355
- Street type coverage: 85.64%

Street type distribution:

| Street type | Count | Percentage when shown |
|---|---:|---:|
| Interstate | 1,929,713 | 24.97% |
| Road | 1,201,291 | 15.54% |
| Other/Unknown | 1,110,039 | 14.36% |
| Street | 689,460 | 8.92% |
| Avenue | 651,222 | 8.43% |
| Highway | 561,278 | Not shown |
| Boulevard | 345,079 | Not shown |
| Freeway | 331,120 | Not shown |
| Drive | 324,473 | Not shown |
| Parkway | 190,723 | Not shown |

## 8. Feature Engineering Details

### Temporal Features

The notebook creates:

- `Hour`
- `DayOfWeek`
- `Month`
- `Year`
- `Quarter`
- `DayOfMonth`
- `WeekOfYear`
- `DayName`
- `Is_Weekend`
- `Rush_Hour`
- `Time_Block`
- `Season`

Rules visible in source:

- Weekend: `DayOfWeek` in `[1, 7]`
- Morning rush: hour 6 through 9
- Evening rush: hour 16 through 19
- Late night block: hour 0 through 5
- Morning block: hour 6 through 11
- Afternoon block: hour 12 through 17
- Evening block: remaining hours
- Winter: months 12, 1, 2
- Spring: months 3, 4, 5
- Summer: months 6, 7, 8
- Fall: remaining months

Column count after temporal features: 49.

### Weather Features

The notebook creates:

- `Temp_Category`
- `Visibility_Category`
- `Low_Visibility`
- `Bad_Weather`
- `Precipitation_Present`
- `High_Wind`
- `High_Humidity`
- `Weather_Risk_Score`

Rules visible in source:

- Temperature categories: Unknown, Freezing, Cold, Moderate, Warm, Hot.
- Visibility categories: Unknown, Very Poor, Poor, Moderate, Good.
- `Low_Visibility`: visibility less than 2 miles.
- `Bad_Weather`: weather condition matches rain, snow, fog, sleet, hail, or storm.
- `Precipitation_Present`: precipitation is non-null and greater than 0.
- `High_Wind`: wind speed greater than 25 mph.
- `High_Humidity`: humidity greater than 80%.
- `Weather_Risk_Score`: sum of bad weather, low visibility, precipitation present, high wind, and high humidity indicators.

Column count after weather features: 57.

### Infrastructure Features

The notebook creates:

- `Infrastructure_Count`
- `Complex_Intersection`
- `Is_Night`
- `Urban_Area`

Rules visible in source:

- `Infrastructure_Count`: sum of boolean road/infrastructure columns such as amenity, bump, crossing, give way, junction, no exit, railway, roundabout, station, stop, traffic calming, traffic signal, and turning loop.
- `Complex_Intersection`: 1 when infrastructure count is at least 3.
- `Is_Night`: 1 from 6 PM to before 6 AM.
- `Urban_Area`: 1 when infrastructure count is at least 2.

Column count after infrastructure features: 61.

### Interaction Features

The notebook creates:

- `Night_BadWeather`
- `Rush_Rain`
- `Night_LowVisibility`
- `Weekend_Night`
- `Winter_Freezing`
- `Junction_RushHour`
- `Total_Risk_Score`

Rules visible in source:

- `Night_BadWeather`: night plus bad weather.
- `Rush_Rain`: rush hour plus precipitation present.
- `Night_LowVisibility`: night plus low visibility.
- `Weekend_Night`: weekend plus night.
- `Winter_Freezing`: winter season plus freezing temperature category.
- `Junction_RushHour`: junction plus morning/evening rush.
- `Total_Risk_Score`: weather risk score plus complex intersection plus night indicator.

Final engineered column count: 68.

## 9. Machine Learning Preparation

The notebook selects 45 ML features across these categories:

- Temporal: 6 features
- Weather: 12 features
- Geographic: 2 features
- Infrastructure: 5 features
- Road features: 13 features
- Interaction: 7 features

Feature columns listed in source:

- `Hour`
- `DayOfWeek`
- `Month`
- `Year`
- `Quarter`
- `Is_Weekend`
- `Temperature(F)`
- `Humidity(%)`
- `Pressure(in)`
- `Visibility(mi)`
- `Wind_Speed(mph)`
- `Precipitation(in)`
- `Weather_Risk_Score`
- `Low_Visibility`
- `Bad_Weather`
- `Precipitation_Present`
- `High_Wind`
- `High_Humidity`
- `Start_Lat`
- `Start_Lng`
- `Distance(mi)`
- `Infrastructure_Count`
- `Complex_Intersection`
- `Is_Night`
- `Urban_Area`
- `Amenity`
- `Bump`
- `Crossing`
- `Give_Way`
- `Junction`
- `No_Exit`
- `Railway`
- `Roundabout`
- `Station`
- `Stop`
- `Traffic_Calming`
- `Traffic_Signal`
- `Turning_Loop`
- `Night_BadWeather`
- `Rush_Rain`
- `Night_LowVisibility`
- `Weekend_Night`
- `Winter_Freezing`
- `Junction_RushHour`
- `Total_Risk_Score`

Missing values in ML feature columns are filled with 0. The ML-ready dataset output shows:

- Rows: 7,728,394
- Columns: 46, consisting of `Severity` plus 45 feature columns

Sampling and split:

- 10% sampled dataset size: 772,672 rows
- Train set: 618,520 rows
- Test set: 154,152 rows

Feature vectors are assembled using Spark ML `VectorAssembler`, producing a feature vector dimension of 45.

## 10. Models, Parameters, And Metrics

### Random Forest Classifier, Original Features

Purpose:

- Multiclass severity classification.
- Severity is remapped to zero-indexed labels with `label = Severity - 1`.

Parameters visible in source:

- `numTrees=50`
- `maxDepth=10`
- `seed=42`
- `featuresCol='features'`
- `labelCol='label'`

Metrics:

| Metric | Value |
|---|---:|
| Accuracy | 0.8017 |
| F1-score | 0.7226 |
| Training time | 62.22 seconds |

Top feature importances:

| Rank | Feature | Importance |
|---:|---|---:|
| 1 | `Distance(mi)` | 0.3191 |
| 2 | `Year` | 0.3110 |
| 3 | `Infrastructure_Count` | 0.0450 |
| 4 | `Start_Lng` | 0.0449 |
| 5 | `Traffic_Signal` | 0.0368 |
| 6 | `Start_Lat` | 0.0295 |
| 7 | `Crossing` | 0.0291 |
| 8 | `Pressure(in)` | 0.0270 |
| 9 | `Junction` | 0.0207 |
| 10 | `Is_Weekend` | 0.0181 |

### Gradient Boosted Trees Classifier, Original Features

Purpose:

- Binary severity classification.
- Spark GBT supports binary classification, so the notebook converts severity into low versus high:
  - Low severity: severity 1-2
  - High severity: severity 3-4

Parameters visible in source:

- `maxIter=50`
- `maxDepth=5`
- `seed=42`

Metrics:

| Metric | Value |
|---|---:|
| Accuracy | 0.8414 |
| AUC-ROC | 0.8628 |
| AUC-PR | 0.5990 |
| Training time | 121.47 seconds |

Important interpretation issue: this binary GBT result is not directly comparable to the multiclass Random Forest accuracy because they solve different classification tasks.

### Linear Regression, Original Features

Purpose:

- Predict `Distance(mi)`.

Parameters visible in source:

- `maxIter=10`
- `regParam=0.01`
- `elasticNetParam=0.5`

Metrics:

| Metric | Value |
|---|---:|
| RMSE | 0.0096 |
| R-squared | 1.0000 |
| MAE | 0.0042 |
| Training time | 16.86 seconds |

Critical issue: `Distance(mi)` is included in the feature vector and is also used as the regression label. This is target leakage. The near-perfect Linear Regression result should not be presented as a valid predictive result unless the regression feature set is corrected and rerun without `Distance(mi)`.

### Random Forest Regressor, Original Features

Purpose:

- Predict `Distance(mi)`.

Parameters visible in source:

- `numTrees=50`
- `maxDepth=10`
- `seed=42`

Metrics:

| Metric | Value |
|---|---:|
| RMSE | 0.9822 |
| R-squared | 0.6650 |
| MAE | 0.1751 |
| Training time | 54.31 seconds |

Top feature importances:

| Rank | Feature | Importance |
|---:|---|---:|
| 1 | `Distance(mi)` | 0.7860 |
| 2 | `Year` | 0.0270 |
| 3 | `Start_Lat` | 0.0203 |
| 4 | `Start_Lng` | 0.0193 |
| 5 | `Pressure(in)` | 0.0186 |
| 6 | `Temperature(F)` | 0.0154 |
| 7 | `Hour` | 0.0135 |
| 8 | `Humidity(%)` | 0.0126 |
| 9 | `DayOfWeek` | 0.0117 |
| 10 | `Wind_Speed(mph)` | 0.0107 |

The feature importance again confirms the target leakage problem because `Distance(mi)` dominates while also being the label.

### PCA

Figure 20 is the primary visual reference for original-feature versus PCA-feature model comparison. It should be used together with the caveats in section 13 because PCA comparisons involving regression inherit the `Distance(mi)` leakage problem.

The notebook applies standardization and PCA:

- Original feature dimension: 45
- PCA components: 20
- Variance retained: 0.7662, or 76.62%
- Feature reduction: 45 to 20 features, a 55.6% reduction
- PCA runtime: 27.41 seconds

Top component variance outputs:

| Principal component | Variance |
|---|---:|
| PC1 | 0.1247 |
| PC2 | 0.0874 |
| PC3 | 0.0502 |
| PC4 | 0.0458 |
| PC5 | 0.0417 |
| PC6 | 0.0397 |
| PC7 | 0.0378 |
| PC8 | 0.0371 |
| PC9 | 0.0322 |
| PC10 | 0.0309 |

### Random Forest Classifier, PCA Features

Metrics:

| Metric | Value |
|---|---:|
| Accuracy | 0.7976 |
| F1-score | 0.7098 |
| Training time | 71.73 seconds |

The saved comparison says Random Forest classification accuracy decreased by 0.50% with PCA.

### GBT Classifier, PCA Features

Metrics:

| Metric | Value |
|---|---:|
| Accuracy | 0.8104 |
| AUC-ROC | 0.7705 |
| AUC-PR | 0.4284 |
| Training time | 123.83 seconds |

### Random Forest Regressor, PCA Features

Metrics:

| Metric | Value |
|---|---:|
| RMSE | 0.5246 |
| R-squared | 0.9044 |
| MAE | 0.2832 |
| Training time | 57.22 seconds |

The saved comparison says Random Forest regression R-squared improved by 36.00% with PCA. However, because the regression setup includes target leakage, this conclusion should be treated as contaminated until rerun with a corrected feature set.

## 11. AutoML And Hyperparameter Tuning

Figure 21 is the visual reference for the final baseline-versus-tuned comparison. The report should describe this as a Spark ML grid-search/CrossValidator comparison. It should not be described as full AutoML unless the project adds a real AutoML framework.

The notebook includes a section titled AutoML, but technically it is Spark ML cross-validation over a small manual grid, not a full AutoML system.

Before cross-validation, the notebook sets:

`SPARKML_TEMP_DFS_PATH=/Volumes/ideaspace_trining/default/myvol/spark_ml_temp`

It then renames 7 columns with special characters for Delta compatibility.

CrossValidator setup:

- 2-fold cross-validation
- `parallelism=2`
- Random Forest grid:
  - `numTrees`: 30, 50
  - `maxDepth`: 5, 10
- Total parameter combinations per tuning run: 4

AutoML Random Forest Classifier, original features:

| Metric | Value |
|---|---:|
| Accuracy | 0.8017 |
| F1-score | 0.7226 |
| Best numTrees | 50 |
| Best maxDepth | 10 |
| Runtime | 182.37 seconds |

AutoML Random Forest Classifier, PCA features:

| Metric | Value |
|---|---:|
| Accuracy | 0.7976 |
| F1-score | 0.7098 |
| Best numTrees | 50 |
| Best maxDepth | 10 |
| Runtime | 193.51 seconds |

AutoML Random Forest Regressor, original features:

| Metric | Value |
|---|---:|
| R-squared | 0.6650 |
| RMSE | 0.9822 |
| MAE | 0.1751 |
| Best numTrees | 50 |
| Best maxDepth | 10 |
| Runtime | 175.30 seconds |

The best tuned hyperparameters match the manually configured baseline Random Forest settings, so the saved metrics match the baseline outputs.

## 12. What The Notebook Achieved

Based on saved outputs, the notebook achieved the following:

- Loaded and analyzed a large US accidents dataset with 7,728,394 records.
- Performed initial feature pruning and missing-value assessment.
- Verified there are no duplicate IDs in the saved output.
- Added a `Street_Type` feature with 85.64% coverage using regex extraction from street names.
- Built exploratory visualizations for severity, geography, time, weather, visibility, road features, street types, missingness, data types, seasonal patterns, weather risk, PCA, and model comparison.
- Engineered temporal, weather, infrastructure, and interaction features.
- Built a 45-dimensional Spark ML feature vector.
- Sampled approximately 10% of the dataset for model training and testing.
- Trained baseline Spark ML models:
  - Random Forest multiclass classifier for severity.
  - GBT binary classifier for low versus high severity.
  - Linear Regression for distance.
  - Random Forest Regressor for distance.
- Applied PCA to reduce 45 features to 20 components while retaining 76.62% variance.
- Repeated selected models on PCA features.
- Ran small-grid Spark ML cross-validation for Random Forest classifier/regressor variants.
- Produced and saved 21 graph images from notebook outputs.

## 13. Hard Caveats That Must Not Be Smoothed Over

These issues should be included in project-report context or fixed before making strong claims.

### 13.1 The notebook is not cleanly reproducible top-to-bottom

Several cells depend on variables that are either defined later or not visibly defined in the notebook:

- Cells 7-16 use `top_states`, `top_cities`, `accidents_by_hour`, `accidents_by_dow`, `monthly_trends`, `top_weather`, `temp_ranges`, `visibility_ranges`, `feature_data`, and `severity_weather` before the visible cells that define many of those variables.
- Cell 47 uses `df_ml` before cell 60 creates `df_ml`.
- Cell 48 references `rush_analysis` and `rush_severity`, but no visible assignment for these names was found in the notebook source.
- Cell 87 references `df_classification` and `df_regression`, while cell 76 creates `classification_results` and `regression_results`. No visible assignment for `df_classification` or `df_regression` was found.

This means the saved notebook likely relied on previous hidden/intermediate state, out-of-order execution, or stale outputs. A clean rerun may fail.

### 13.2 The column-drop cell source and output disagree

The saved output says 10 columns were dropped, but the current source lists 13 columns. The current source includes `Precipitation(in)`, `Wind_Chill(F)`, and `End_Time` as drops, while later schema and modeling outputs still include or use them.

This is not a cosmetic issue. If rerun as currently saved, downstream weather and ML cells that use `Precipitation(in)` may fail or change.

### 13.3 Regression results have target leakage

The notebook predicts `Distance(mi)` while also including `Distance(mi)` in the input feature vector. This invalidates the regression metrics as real predictive performance.

The Linear Regression result of R-squared 1.0000 should be treated as a leakage artifact until the regression feature list is corrected and the models are rerun.

The Random Forest Regressor feature importance also confirms leakage because `Distance(mi)` is the top feature with importance 0.7860.

### 13.4 Classification model comparisons mix different tasks

The Random Forest classifier is multiclass severity classification. The GBT classifier is binary classification after converting severity 1-2 to low severity and 3-4 to high severity.

The GBT accuracy of 0.8414 should not be described as directly better than the Random Forest multiclass accuracy of 0.8017 unless the report explains that they are different targets.

### 13.5 Accuracy is risky because the severity classes are highly imbalanced

Severity 2 alone represents 79.67% of records. A high accuracy score can hide weak minority-class performance. The report should include F1, class imbalance discussion, and ideally confusion matrices or per-class recall/precision if the notebook is improved.

### 13.6 Some summary text appears stale

Cell 79 says "Original Features: 47 columns", but earlier saved outputs show:

- 36 columns after early dropping.
- 37 columns after adding `Street_Type`.
- 68 columns after all feature engineering.
- 45 ML feature columns selected.

The phrase may be stale, imprecise, or referring to a different stage. It should not be copied into a report without clarification.

### 13.7 The first load display was cancelled

Cell 1 output shows a Databricks `CommandCancelledException`. Later outputs exist, so the dataset was available during prior execution, but the saved notebook does contain a cancelled first output.

### 13.8 Output encoding/glyph issues exist

Some saved stream outputs contain symbol encoding artifacts. The graph in cell 87 also logged a warning about a missing trophy glyph in DejaVu Sans. This does not invalidate the data results, but it is evidence the notebook outputs are not fully clean.

## 14. Recommended Fixes Before A Final Project Report

These are the concrete fixes that would make the project stronger:

1. Reorder the notebook so every variable is defined before use.
2. Fix the column-drop cell so its source matches the intended output.
3. Rerun the notebook from a clean cluster/session and clear stale outputs.
4. Remove `Distance(mi)` from the regression feature set when predicting `Distance(mi)`.
5. Recompute regression metrics after fixing leakage.
6. Compare classification models on the same target type, either all multiclass or all binary.
7. Add confusion matrices and per-class precision/recall for severity classification.
8. Use stratified sampling or class weighting for severity imbalance.
9. Save clean model-comparison DataFrames under consistent names before plotting.
10. Replace the phrase "AutoML" with "Spark ML cross-validation grid search" unless a real AutoML framework is added.

## 15. Safe Report Claims

The following claims are supported by saved notebook outputs:

- The saved analysis uses a 7,728,394-row US accidents dataset from a Databricks volume.
- The dataset has no duplicate IDs in the saved duplicate check.
- Severity is highly imbalanced, with severity 2 making up 79.67% of records.
- California, Florida, and Texas are the top three states by accident count in the saved output.
- Miami, Houston, and Los Angeles are the top three city/state combinations by accident count in the saved output.
- The hourly distribution shows strong commute-period peaks, especially around 7-8 AM and 4-5 PM.
- Winter and fall have the highest seasonal accident totals in the saved output.
- Most accidents occur under common/normal weather labels such as Fair, Mostly Cloudy, Cloudy, and Clear.
- A `Street_Type` feature was engineered from the street name and achieved 85.64% coverage.
- PCA reduced the feature vector from 45 to 20 components and retained 76.62% variance.
- All 21 saved graph outputs were exported to `notebook_graphs`.

## 16. Claims To Avoid Unless The Notebook Is Fixed And Rerun

Avoid these claims in a final report unless the underlying issues are corrected:

- Do not claim the notebook is reproducible top-to-bottom in its current saved state.
- Do not claim Linear Regression truly predicts distance with R-squared 1.0000.
- Do not claim the Random Forest regression or PCA regression improvements are fully valid before removing `Distance(mi)` leakage.
- Do not claim GBT is strictly better than Random Forest without explaining binary versus multiclass classification.
- Do not claim the AutoML section is full AutoML; it is a small Spark ML grid search with cross-validation.
- Do not copy the "Original Features: 47 columns" statement without reconciling it with the other column counts.
