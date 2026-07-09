# US Accidents Deployment Dashboard

Interactive deployment app for the US Accidents PySpark analysis project.

## Run locally

```bash
pip install -r deployment/requirements.txt
streamlit run deployment/app.py
```

## Train the deployment prediction model

The app can make true severity predictions when this model artifact exists:

```text
deployment/models/severity_model.joblib
```

To retrain it from `US_Accidents_March23.csv`:

```bash
python deployment/train_model.py
streamlit run deployment/app.py
```

Current saved model:

- Model: `HistGradientBoostingClassifier`
- Target: accident `Severity`
- Training rows: `300,000`
- Validation accuracy: `0.6026`
- Validation weighted F1: `0.6442`

## Fix VS Code/Pylance imports

If VS Code shows missing imports, install the full development stack and reload the editor:

```bash
pip install -r requirements-dev.txt
```

The workspace settings point VS Code to the same Python interpreter used to run the app.

## What the app includes

- Executive dashboard for the uploaded `US_Accidents_March23.csv` sample, with fallback notebook metrics.
- Interactive severity, geography, temporal, weather, and road-feature charts generated from the CSV.
- Live map page using sampled latitude/longitude records from the CSV.
- Notebook graph gallery using the exported PNG outputs in `notebook_graphs`.
- Model performance comparison for Spark ML baseline and PCA experiments.
- True severity prediction from the saved deployment model, with explainable feature-rule context.

## CSV mode

Place the dataset at the project root:

```text
US_Accidents_March23.csv
```

The sidebar has a `Use uploaded CSV sample` toggle and sample-size selector. The app samples the large 3 GB CSV for fast interactive deployment instead of loading the whole file into memory.

## Important note

The original notebook does not save its Spark ML model artifact. To provide real prediction in the deployment, this project now includes `deployment/train_model.py`, which trains and saves a deployable scikit-learn severity classifier from the CSV. If you later save a Spark `PipelineModel`, the app can be adapted to use that artifact instead.
