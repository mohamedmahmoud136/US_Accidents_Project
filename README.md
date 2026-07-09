<p align="center">
  <img src="notebook_graphs/01_severity_distribution.png" alt="US Accidents Severity Distribution" width="600"/>
</p>

<h1 align="center">🚗 US Accidents — Big Data Analysis & ML Prediction</h1>

<p align="center">
  <strong>Comprehensive analysis of 7.7 million US traffic accidents (2016–2023) using PySpark, scikit-learn, and Streamlit</strong>
</p>

<p align="center">
  <a href="#features">Features</a> •
  <a href="#tech-stack">Tech Stack</a> •
  <a href="#installation">Installation</a> •
  <a href="#usage">Usage</a> •
  <a href="#project-structure">Structure</a> •
  <a href="#model-performance">Model</a> •
  <a href="#contributing">Contributing</a>
</p>

---

## 📖 Description

This project performs an end-to-end big data analysis on the [US Accidents dataset](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents) — one of the largest publicly available traffic accident datasets, covering **7.7 million records** across 49 US states from February 2016 to March 2023.

The project pipeline includes:

1. **Exploratory Data Analysis (EDA)** using PySpark on Databricks
2. **Feature Engineering** — 45 features including weather risk scores, temporal features, and infrastructure counts
3. **Machine Learning** — Random Forest, Gradient Boosted Trees, and AutoML model comparisons
4. **Interactive Deployment Dashboard** — A Streamlit web app with live severity prediction

---

## ✨ Features

- 📊 **21 publication-ready visualizations** — severity distribution, geographic hotspots, temporal patterns, weather analysis
- 🗺️ **Interactive live map** — scatter map of sampled accident locations with severity color-coding
- 🤖 **Real-time severity prediction** — enter road conditions and get an instant severity forecast
- 📈 **Model performance dashboard** — compare Random Forest, GBT, and PCA variant results
- 🔄 **Model management system** — switch between trained models via JSON configuration
- 📓 **Comprehensive Jupyter notebook** — 87 cells of PySpark analysis with embedded outputs
- ⚡ **CSV sampling mode** — efficiently sample from the 3 GB dataset for fast interactive exploration

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|-----------|
| Big Data Processing | PySpark 3.5+ (Databricks) |
| ML Training (Notebook) | Spark MLlib — Random Forest, GBT |
| ML Deployment | scikit-learn — HistGradientBoostingClassifier |
| Dashboard | Streamlit 1.35+ |
| Visualization | Plotly 5.20+, Matplotlib, Seaborn |
| Data Manipulation | Pandas 2.0+, NumPy |
| Model Serialization | joblib |
| Language | Python 3.12+ |

---

## 📁 Project Structure

```
US_Accidents_Project/
│
├── US Accidents Comprehensive Visual Analysis.ipynb  # PySpark notebook (87 cells)
│
├── deployment/                      # Streamlit deployment app
│   ├── app.py                       # Main dashboard (1018 lines, 6 pages)
│   ├── train_model.py               # scikit-learn model training script
│   ├── requirements.txt             # Runtime dependencies
│   ├── README.md                    # Deployment-specific docs
│   └── models/
│       ├── severity_model.joblib    # Trained model artifact
│       ├── severity_model_metadata.json
│       ├── models_config.json       # Model management config
│       └── EXAMPLE_ADVANCED_CONFIG.jsonc
│
├── notebook_graphs/                 # 21 exported PNG visualizations
│   ├── 01_severity_distribution.png
│   ├── 02_top_15_states_by_accident_count.png
│   ├── ...
│   └── 21_automl_baseline_model_comparison.png
│
├── requirements-dev.txt             # Development dependencies
├── US_Accidents_Project_Context.md  # Detailed project audit & context
├── MODELS_MANAGEMENT.md             # Model management guide
├── QUICKSTART.md                    # Quick start guide
├── VISUAL_GUIDE.md                  # Step-by-step visual instructions
├── IMPLEMENTATION_SUMMARY.md        # Implementation notes
├── .gitignore
├── LICENSE
└── README.md                        # ← You are here
```

---

## ⚙️ Installation

### Prerequisites

- **Python 3.12+**
- **pip** (Python package manager)
- The [US Accidents dataset](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents) CSV file (optional, for live data mode)

### Setup

```bash
# Clone the repository
git clone https://github.com/mohamedmahmoud136/US_Accidents_Project.git
cd US_Accidents_Project

# Create a virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate        # Linux/macOS
# .venv\Scripts\activate         # Windows

# Install runtime dependencies
pip install -r deployment/requirements.txt

# (Optional) Install full development stack including PySpark
pip install -r requirements-dev.txt
```

---

## 🔧 Environment Variables

This project does **not** require any API keys or environment variables. All configuration is file-based.

| Config File | Purpose |
|------------|---------|
| `deployment/models/models_config.json` | Active model selection |
| `deployment/models/severity_model_metadata.json` | Model performance metadata |

---

## 🚀 Usage

### Run the Streamlit Dashboard

```bash
streamlit run deployment/app.py
```

The dashboard will open at `http://localhost:8501` with 6 interactive pages:

| Page | Description |
|------|-------------|
| **Executive Overview** | Key metrics, severity pie chart, feature importance |
| **Explore Data** | Interactive geography, time, weather, and road feature tabs |
| **Live Map** | Scatter map of sampled accident locations |
| **Live Severity Prediction** | Enter conditions → get severity forecast |
| **Model Performance** | Spark ML model comparison table and charts |
| **Notebook Gallery** | Browse all 21 exported notebook visualizations |

### Retrain the Model

If you have the dataset CSV at the project root:

```bash
python deployment/train_model.py
```

This trains a `HistGradientBoostingClassifier` on 300,000 rows and saves the model to `deployment/models/`.

### Dataset Setup (Optional)

Download the dataset from [Kaggle](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents) and place it at:

```
US_Accidents_March23.csv    # at the project root
```

The dashboard works **without** the CSV using pre-computed notebook metrics, but enabling the CSV unlocks live data mode with interactive sampling.

---

## 📸 Screenshots

<details>
<summary><strong>📊 Severity Distribution</strong></summary>
<br>
<img src="notebook_graphs/01_severity_distribution.png" alt="Severity Distribution" width="700"/>
<p><em>Severity level 2 dominates with 79.67% of all 7.7M records</em></p>
</details>

<details>
<summary><strong>🗺️ Top States by Accident Count</strong></summary>
<br>
<img src="notebook_graphs/02_top_15_states_by_accident_count.png" alt="Top 15 States" width="700"/>
<p><em>California leads with 1.74M accidents, followed by Florida (880K) and Texas (583K)</em></p>
</details>

<details>
<summary><strong>⏰ Hourly Rush Hour Pattern</strong></summary>
<br>
<img src="notebook_graphs/04_hourly_accident_distribution_rush_hour.png" alt="Hourly Distribution" width="700"/>
<p><em>Clear bimodal peaks during morning (7–8 AM) and evening (4–5 PM) rush hours</em></p>
</details>

<details>
<summary><strong>🌦️ Weather Risk Analysis</strong></summary>
<br>
<img src="notebook_graphs/19_weather_risk_feature_analysis.png" alt="Weather Risk Analysis" width="700"/>
<p><em>Multi-panel weather risk feature analysis showing impact on accident severity</em></p>
</details>

<details>
<summary><strong>🤖 Model Comparison</strong></summary>
<br>
<img src="notebook_graphs/21_automl_baseline_model_comparison.png" alt="Model Comparison" width="700"/>
<p><em>Comprehensive baseline vs AutoML model performance comparison</em></p>
</details>

---

## 📊 Model Performance

### Deployment Model (scikit-learn)

| Metric | Value |
|--------|-------|
| Model | HistGradientBoostingClassifier |
| Training Rows | 300,000 |
| Accuracy | 60.26% |
| Weighted F1 | 0.6442 |
| Macro F1 | 0.3236 |

### Spark ML Models (from Notebook)

| Model | Task | Features | Accuracy | F1 / AUC |
|-------|------|----------|----------|----------|
| Random Forest | Multiclass | Original 45 | 80.17% | F1: 0.7226 |
| Random Forest | Multiclass | PCA 20 | 79.76% | F1: 0.7098 |
| GBT | Binary | Original 45 | 84.14% | AUC: 0.8628 |
| GBT | Binary | PCA 20 | 81.04% | AUC: 0.7705 |

> ⚠️ **Note:** Accuracy should be interpreted carefully due to severe class imbalance (severity 2 = 79.67% of data). Regression results in the notebook include `Distance(mi)` as both feature and target — treat regression metrics as leakage-contaminated.

---

## 🔮 Future Improvements

- [ ] **Address class imbalance** — implement SMOTE or weighted sampling for minority severity classes
- [ ] **Fix feature leakage** — remove `Distance(mi)` from regression target/feature overlap
- [ ] **Save Spark ML artifacts** — export `PipelineModel` for production use instead of retraining with scikit-learn
- [ ] **Add CI/CD pipeline** — automated testing and deployment via GitHub Actions
- [ ] **Docker containerization** — package the Streamlit app for portable deployment
- [ ] **Real-time data ingestion** — connect to live accident data APIs
- [ ] **Advanced feature engineering** — add geospatial clustering, road network features
- [ ] **Model monitoring** — implement drift detection and automated retraining

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'feat: add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Guidelines

- Follow [Conventional Commits](https://www.conventionalcommits.org/) for commit messages
- Ensure code runs without errors before submitting
- Update documentation for any new features
- Add tests where applicable

---

## 📜 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Mohamed Mahmoud**

- GitHub: [@mohamedmahmoud136](https://github.com/mohamedmahmoud136)

---

## 📚 Dataset Citation

> Moosavi, Sobhan, Mohammad Hossein Samavatian, Srinivasan Parthasarathy, and Rajiv Ramnath.
> *"A Countrywide Traffic Accident Dataset."*, 2019.

---

<p align="center">
  <sub>Built with ❤️ using PySpark, scikit-learn, and Streamlit</sub>
</p>
