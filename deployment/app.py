from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

import joblib
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


ROOT = Path(__file__).resolve().parents[1]
GRAPH_DIR = ROOT / "notebook_graphs"
CSV_CANDIDATES = [
    ROOT / "US_Accidents_March23.csv",
    ROOT / "US_Accidents_March23" / "US_Accidents_March23.csv",
]
CSV_PATH = next((path for path in CSV_CANDIDATES if path.exists()), CSV_CANDIDATES[0])
MODELS_DIR = ROOT / "deployment" / "models"
MODELS_CONFIG_PATH = MODELS_DIR / "models_config.json"
MODEL_PATH = ROOT / "deployment" / "models" / "severity_model.joblib"
MODEL_METADATA_PATH = ROOT / "deployment" / "models" / "severity_model_metadata.json"
MONTH_ORDER = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DAY_ORDER = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
MODEL_FEATURE_COLUMNS = [
    "Hour",
    "Month",
    "DayOfWeek",
    "State",
    "Weather_Condition",
    "Temperature(F)",
    "Humidity(%)",
    "Pressure(in)",
    "Visibility(mi)",
    "Wind_Speed(mph)",
    "Precipitation(in)",
    "Distance(mi)",
    "Amenity",
    "Bump",
    "Crossing",
    "Give_Way",
    "Junction",
    "Railway",
    "Roundabout",
    "Station",
    "Stop",
    "Traffic_Calming",
    "Traffic_Signal",
    "Is_Night",
    "Is_Weekend",
    "Rush_Hour",
    "Weather_Risk_Score",
    "Infrastructure_Count",
]


st.set_page_config(
    page_title="US Accidents ML Deployment",
    page_icon="US",
    layout="wide",
    initial_sidebar_state="expanded",
)


CSS = """
<style>
    :root {
        --ink: #17202a;
        --muted: #657386;
        --panel: #ffffff;
        --line: #d9e2ec;
        --accent: #146c94;
        --accent-2: #d64f34;
        --soft: #f6f8fb;
    }
    .main .block-container {
        padding-top: 1.25rem;
        max-width: 1420px;
    }
    div[data-testid="stMetric"] {
        background: var(--panel);
        border: 1px solid var(--line);
        border-radius: 8px;
        padding: 14px 16px;
        box-shadow: 0 8px 22px rgba(24, 36, 51, 0.04);
    }
    .hero {
        border-bottom: 1px solid var(--line);
        padding: 8px 0 18px 0;
        margin-bottom: 18px;
    }
    .hero h1 {
        margin: 0 0 6px 0;
        color: var(--ink);
        font-size: 2.2rem;
        line-height: 1.1;
        letter-spacing: 0;
    }
    .hero p {
        margin: 0;
        color: var(--muted);
        font-size: 1.02rem;
    }
    .callout {
        border: 1px solid #f0c36d;
        background: #fff8e8;
        border-radius: 8px;
        padding: 12px 14px;
        color: #60420d;
        margin: 4px 0 14px 0;
    }
    .section-note {
        color: var(--muted);
        font-size: 0.94rem;
        margin-top: -8px;
        margin-bottom: 12px;
    }
    .risk-card {
        background: linear-gradient(135deg, #0f4c5c, #1d3557);
        border-radius: 8px;
        padding: 22px;
        color: white;
    }
    .risk-card h2 {
        margin: 0;
        font-size: 2.25rem;
    }
    .risk-card p {
        margin: 6px 0 0 0;
        color: rgba(255, 255, 255, 0.82);
    }
    .small-label {
        color: var(--muted);
        font-size: 0.86rem;
    }
</style>
"""


@dataclass(frozen=True)
class Scenario:
    hour: int
    day: str
    month: str
    temperature: float
    humidity: int
    visibility: float
    wind_speed: float
    precipitation: float
    weather: str
    junction: bool
    crossing: bool
    traffic_signal: bool
    stop: bool
    railway: bool
    distance: float
    state: str


SEVERITY_DF = pd.DataFrame(
    {
        "Severity": ["1", "2", "3", "4"],
        "Count": [67366, 6156981, 1299337, 204710],
        "Share": [0.87, 79.67, 16.81, 2.65],
    }
)

STATE_DF = pd.DataFrame(
    {
        "State": ["CA", "FL", "TX", "SC", "NY", "NC", "VA", "PA", "MN", "OR"],
        "Accidents": [1741433, 880192, 582837, 382557, 347960, 338199, 303301, 296620, 192084, 179660],
    }
)

CITY_DF = pd.DataFrame(
    {
        "City": ["Miami", "Houston", "Los Angeles", "Charlotte", "Dallas", "Orlando", "Austin", "Raleigh", "Nashville", "Baton Rouge"],
        "State": ["FL", "TX", "CA", "NC", "TX", "FL", "TX", "NC", "TN", "LA"],
        "Accidents": [186768, 169428, 156491, 138345, 130303, 109690, 96604, 86066, 72670, 71588],
    }
)

HOURLY_DF = pd.DataFrame(
    {
        "Hour": [7, 16, 8, 17, 15],
        "Accidents": [587472, 581969, 577576, 576015, 525855],
    }
)

DOW_DF = pd.DataFrame(
    {
        "Day": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
        "Accidents": [562744, 1210921, 1290929, 1312389, 1316229, 1366499, 668683],
    }
)

MONTH_DF = pd.DataFrame(
    {
        "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
        "Accidents": [751946, 658984, 554595, 587300, 558176, 571373, 512335, 599666, 651381, 675130, 760165, 847343],
    }
)

WEATHER_DF = pd.DataFrame(
    {
        "Weather": ["Fair", "Mostly Cloudy", "Cloudy", "Clear", "Partly Cloudy", "Overcast", "Light Rain", "Scattered Clouds", "Missing", "Light Snow"],
        "Accidents": [2560802, 1016195, 817082, 808743, 698972, 382866, 352957, 204829, 173459, 128680],
    }
)

ROAD_DF = pd.DataFrame(
    {
        "Feature": ["Crossing", "Junction", "Railway", "Give Way", "Bump", "Roundabout"],
        "Accidents": [873763, 571342, 66979, 36582, 3514, 249],
    }
)

MODEL_DF = pd.DataFrame(
    [
        {"Model": "RF classifier", "Task": "Multiclass severity", "Features": "Original 45", "Accuracy": 0.8017, "F1": 0.7226, "AUC": None, "RuntimeSec": 62.22},
        {"Model": "RF classifier", "Task": "Multiclass severity", "Features": "PCA 20", "Accuracy": 0.7976, "F1": 0.7098, "AUC": None, "RuntimeSec": 71.73},
        {"Model": "GBT classifier", "Task": "Binary severity", "Features": "Original 45", "Accuracy": 0.8414, "F1": None, "AUC": 0.8628, "RuntimeSec": 121.47},
        {"Model": "GBT classifier", "Task": "Binary severity", "Features": "PCA 20", "Accuracy": 0.8104, "F1": None, "AUC": 0.7705, "RuntimeSec": 123.83},
        {"Model": "RF grid search", "Task": "Multiclass severity", "Features": "Original 45", "Accuracy": 0.8017, "F1": 0.7226, "AUC": None, "RuntimeSec": 182.37},
        {"Model": "RF grid search", "Task": "Multiclass severity", "Features": "PCA 20", "Accuracy": 0.7976, "F1": 0.7098, "AUC": None, "RuntimeSec": 193.51},
    ]
)

IMPORTANCE_DF = pd.DataFrame(
    {
        "Feature": ["Distance(mi)", "Year", "Infrastructure_Count", "Start_Lng", "Traffic_Signal", "Start_Lat", "Crossing", "Pressure(in)", "Junction", "Is_Weekend"],
        "Importance": [0.3191, 0.3110, 0.0450, 0.0449, 0.0368, 0.0295, 0.0291, 0.0270, 0.0207, 0.0181],
    }
)


def format_int(value: int) -> str:
    return f"{value:,}"


def plot_bar(df: pd.DataFrame, x: str, y: str, title: str, color: str = "#146c94", orientation: str = "v"):
    if orientation == "h":
        fig = px.bar(df, x=y, y=x, orientation="h", text=y, color_discrete_sequence=[color])
        fig.update_layout(yaxis={"categoryorder": "total ascending"})
    else:
        fig = px.bar(df, x=x, y=y, text=y, color_discrete_sequence=[color])
    fig.update_traces(texttemplate="%{text:,.0f}", textposition="outside", cliponaxis=False)
    fig.update_layout(
        title=title,
        height=420,
        margin=dict(l=10, r=20, t=58, b=20),
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(color="#17202a"),
    )
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(gridcolor="#edf2f7")
    return fig


def weather_risk_score(s: Scenario) -> int:
    bad_weather_terms = ("rain", "snow", "fog", "sleet", "hail", "storm")
    bad_weather = int(any(term in s.weather.lower() for term in bad_weather_terms))
    low_visibility = int(s.visibility < 2)
    precipitation_present = int(s.precipitation > 0)
    high_wind = int(s.wind_speed > 25)
    high_humidity = int(s.humidity > 80)
    return bad_weather + low_visibility + precipitation_present + high_wind + high_humidity


def estimate_scenario(s: Scenario) -> dict[str, float | int | str | list[str]]:
    risk = weather_risk_score(s)
    is_weekend = s.day in {"Saturday", "Sunday"}
    is_night = s.hour >= 18 or s.hour < 6
    rush_hour = 6 <= s.hour <= 9 or 16 <= s.hour <= 19
    winter = s.month in {"Dec", "Jan", "Feb"}
    freezing = s.temperature < 32
    infrastructure_count = sum([s.junction, s.crossing, s.traffic_signal, s.stop, s.railway])
    complex_intersection = infrastructure_count >= 3

    points = 18.0
    reasons: list[str] = []

    if risk >= 4:
        points += 22
        reasons.append("High weather risk")
    elif risk >= 2:
        points += 12
        reasons.append("Medium weather risk")

    if is_night:
        points += 8
        reasons.append("Night-time driving")
    if rush_hour:
        points += 7
        reasons.append("Rush-hour period")
    if complex_intersection:
        points += 13
        reasons.append("Complex intersection")
    elif infrastructure_count >= 2:
        points += 7
        reasons.append("Multiple road features")
    if s.distance >= 2:
        points += 12
        reasons.append("Longer impact distance")
    elif s.distance >= 0.75:
        points += 6
        reasons.append("Moderate impact distance")
    if winter and freezing:
        points += 9
        reasons.append("Winter freezing condition")
    if is_weekend and is_night:
        points += 6
        reasons.append("Weekend night interaction")
    if s.state in {"CA", "FL", "TX"}:
        points += 3
        reasons.append("High-volume state")

    high_severity_probability = min(max(points, 5), 92)
    if high_severity_probability >= 65:
        label = "High"
        severity = 4 if high_severity_probability >= 78 else 3
    elif high_severity_probability >= 38:
        label = "Elevated"
        severity = 3
    else:
        label = "Lower"
        severity = 2

    return {
        "probability": round(high_severity_probability, 1),
        "label": label,
        "severity": severity,
        "weather_risk": risk,
        "infrastructure_count": infrastructure_count,
        "reasons": reasons or ["Mostly normal operating conditions"],
    }


@st.cache_resource(show_spinner=False)
def load_models_configuration() -> dict | None:
    """Load models configuration from JSON file"""
    try:
        if not MODELS_CONFIG_PATH.exists():
            return None
        return json.loads(MODELS_CONFIG_PATH.read_text(encoding="utf-8"))
    except Exception as e:
        st.warning(f"⚠️ Error loading models configuration: {e}")
        return None


def get_active_model_path() -> Path | None:
    """Get the active model file path from configuration"""
    config = load_models_configuration()
    if not config:
        return MODEL_PATH  # Fallback to default
    
    active_model_id = config.get('active_model', 'severity_model')
    
    # Find the model by ID
    for model in config.get('models', []):
        if model['id'] == active_model_id and model['is_active']:
            model_path = MODELS_DIR / model['file']
            if model_path.exists():
                return model_path
    
    # Fallback to default
    return MODEL_PATH


@st.cache_resource(show_spinner=False)
def load_severity_model():
    """Load the active severity model from configuration"""
    active_model_path = get_active_model_path()
    if not active_model_path or not active_model_path.exists():
        return None
    try:
        return joblib.load(active_model_path)
    except Exception as e:
        st.error(f"❌ Error loading model: {e}")
        return None


@st.cache_data(show_spinner=False)
def load_model_metadata() -> dict:
    """Load metadata for the active model"""
    config = load_models_configuration()
    if not config:
        # Fallback to default severity model metadata
        if not MODEL_METADATA_PATH.exists():
            return {}
        return json.loads(MODEL_METADATA_PATH.read_text(encoding="utf-8"))
    
    active_model_id = config.get('active_model', 'severity_model')
    
    # Find the model and load its metadata
    for model in config.get('models', []):
        if model['id'] == active_model_id:
            metadata_path = MODELS_DIR / model['metadata_file']
            if metadata_path.exists():
                try:
                    return json.loads(metadata_path.read_text(encoding="utf-8"))
                except Exception:
                    pass
    
    # Fallback to default
    if not MODEL_METADATA_PATH.exists():
        return {}
    return json.loads(MODEL_METADATA_PATH.read_text(encoding="utf-8"))


def scenario_to_model_frame(s: Scenario) -> pd.DataFrame:
    day_to_index = {
        "Monday": 0,
        "Tuesday": 1,
        "Wednesday": 2,
        "Thursday": 3,
        "Friday": 4,
        "Saturday": 5,
        "Sunday": 6,
    }
    month_to_number = {name: idx + 1 for idx, name in enumerate(MONTH_ORDER)}
    road_values = {
        "Amenity": 0,
        "Bump": 0,
        "Crossing": int(s.crossing),
        "Give_Way": 0,
        "Junction": int(s.junction),
        "Railway": int(s.railway),
        "Roundabout": 0,
        "Station": 0,
        "Stop": int(s.stop),
        "Traffic_Calming": 0,
        "Traffic_Signal": int(s.traffic_signal),
    }
    infrastructure_count = sum(road_values.values())
    data = {
        "Hour": s.hour,
        "Month": month_to_number[s.month],
        "DayOfWeek": day_to_index[s.day],
        "State": s.state,
        "Weather_Condition": s.weather,
        "Temperature(F)": s.temperature,
        "Humidity(%)": s.humidity,
        "Pressure(in)": 29.8,
        "Visibility(mi)": s.visibility,
        "Wind_Speed(mph)": s.wind_speed,
        "Precipitation(in)": s.precipitation,
        "Distance(mi)": s.distance,
        "Is_Night": int(s.hour >= 18 or s.hour < 6),
        "Is_Weekend": int(s.day in {"Saturday", "Sunday"}),
        "Rush_Hour": int(6 <= s.hour <= 9 or 16 <= s.hour <= 19),
        "Weather_Risk_Score": weather_risk_score(s),
        "Infrastructure_Count": infrastructure_count,
        **road_values,
    }
    return pd.DataFrame([data], columns=MODEL_FEATURE_COLUMNS)


def predict_scenario_with_model(s: Scenario) -> dict[str, object] | None:
    model = load_severity_model()
    if model is None:
        return None
    frame = scenario_to_model_frame(s)
    prediction = int(model.predict(frame)[0])
    classes = [int(value) for value in model.classes_]
    probabilities = model.predict_proba(frame)[0]
    probability_df = pd.DataFrame(
        {
            "Severity": [str(cls) for cls in classes],
            "Probability": [float(prob) for prob in probabilities],
        }
    )
    confidence = float(probabilities[classes.index(prediction)])
    high_severity_probability = float(
        sum(prob for cls, prob in zip(classes, probabilities, strict=True) if cls >= 3)
    )
    return {
        "prediction": prediction,
        "confidence": confidence,
        "high_severity_probability": high_severity_probability,
        "probability_df": probability_df,
    }


def graph_gallery() -> list[tuple[str, Path]]:
    items = [
        ("Severity distribution", GRAPH_DIR / "01_severity_distribution.png"),
        ("Top states", GRAPH_DIR / "02_top_15_states_by_accident_count.png"),
        ("Top cities", GRAPH_DIR / "03_top_20_cities_by_accident_count.png"),
        ("Hourly rush-hour pattern", GRAPH_DIR / "04_hourly_accident_distribution_rush_hour.png"),
        ("Monthly trend", GRAPH_DIR / "06_monthly_accident_trends_2016_2023.png"),
        ("Weather conditions", GRAPH_DIR / "07_top_weather_conditions_during_accidents.png"),
        ("Severity by weather", GRAPH_DIR / "11_severity_by_weather_condition_heatmap.png"),
        ("Missing values", GRAPH_DIR / "14_missing_values_by_column.png"),
        ("Weather risk analysis", GRAPH_DIR / "19_weather_risk_feature_analysis.png"),
        ("Model comparison", GRAPH_DIR / "21_automl_baseline_model_comparison.png"),
    ]
    return [(title, path) for title, path in items if path.exists()]


@st.cache_data(show_spinner="Loading accident sample from CSV...")
def load_accident_sample(csv_path: str, nrows: int) -> pd.DataFrame:
    usecols = [
        "Severity",
        "Start_Time",
        "Start_Lat",
        "Start_Lng",
        "Distance(mi)",
        "City",
        "State",
        "Weather_Condition",
        "Temperature(F)",
        "Humidity(%)",
        "Visibility(mi)",
        "Wind_Speed(mph)",
        "Precipitation(in)",
        "Amenity",
        "Bump",
        "Crossing",
        "Give_Way",
        "Junction",
        "Railway",
        "Roundabout",
        "Station",
        "Stop",
        "Traffic_Calming",
        "Traffic_Signal",
    ]
    dtype = {
        "Severity": "int8",
        "Start_Lat": "float32",
        "Start_Lng": "float32",
        "Distance(mi)": "float32",
        "Temperature(F)": "float32",
        "Humidity(%)": "float32",
        "Visibility(mi)": "float32",
        "Wind_Speed(mph)": "float32",
        "Precipitation(in)": "float32",
        "City": "string",
        "State": "category",
        "Weather_Condition": "string",
    }
    df = pd.read_csv(csv_path, usecols=usecols, nrows=nrows, dtype=dtype, low_memory=False)
    df["Start_Time"] = pd.to_datetime(df["Start_Time"], errors="coerce")
    df["Hour"] = df["Start_Time"].dt.hour
    df["Month"] = pd.Categorical(df["Start_Time"].dt.strftime("%b"), categories=MONTH_ORDER, ordered=True)
    df["Day"] = pd.Categorical(df["Start_Time"].dt.day_name(), categories=DAY_ORDER, ordered=True)
    return df


def summarize_accidents(df: pd.DataFrame) -> dict[str, pd.DataFrame | int | float]:
    total = int(len(df))
    severity = (
        df["Severity"].value_counts(dropna=False).sort_index().rename_axis("Severity").reset_index(name="Count")
    )
    severity["Severity"] = severity["Severity"].astype(str)
    severity["Share"] = severity["Count"] / max(total, 1) * 100

    states = df["State"].value_counts().head(15).rename_axis("State").reset_index(name="Accidents")
    cities = (
        df.dropna(subset=["City", "State"])
        .groupby(["City", "State"], observed=True)
        .size()
        .sort_values(ascending=False)
        .head(25)
        .reset_index(name="Accidents")
    )
    hourly = df["Hour"].value_counts().sort_index().rename_axis("Hour").reset_index(name="Accidents")
    dow = df["Day"].value_counts().reindex(DAY_ORDER).fillna(0).astype(int).rename_axis("Day").reset_index(name="Accidents")
    monthly = (
        df["Month"].value_counts().reindex(MONTH_ORDER).fillna(0).astype(int).rename_axis("Month").reset_index(name="Accidents")
    )
    weather = (
        df["Weather_Condition"]
        .fillna("Missing")
        .value_counts()
        .head(15)
        .rename_axis("Weather")
        .reset_index(name="Accidents")
    )

    road_cols = ["Amenity", "Bump", "Crossing", "Give_Way", "Junction", "Railway", "Roundabout", "Station", "Stop", "Traffic_Calming", "Traffic_Signal"]
    road = pd.DataFrame(
        {
            "Feature": [col.replace("_", " ") for col in road_cols],
            "Accidents": [int(df[col].fillna(False).sum()) for col in road_cols],
        }
    ).sort_values("Accidents", ascending=False)

    map_sample = (
        df.dropna(subset=["Start_Lat", "Start_Lng", "Severity"])
        .sample(n=min(7000, len(df.dropna(subset=["Start_Lat", "Start_Lng"]))), random_state=42)
        [["Start_Lat", "Start_Lng", "Severity", "State", "City", "Weather_Condition"]]
    )

    return {
        "total": total,
        "severity": severity,
        "states": states,
        "cities": cities,
        "hourly": hourly,
        "dow": dow,
        "monthly": monthly,
        "weather": weather,
        "road": road,
        "map_sample": map_sample,
    }


st.markdown(CSS, unsafe_allow_html=True)

st.sidebar.title("US Accidents")
st.sidebar.caption("Interactive deployment dashboard")
csv_available = CSV_PATH.exists()
use_live_data = st.sidebar.toggle("Use uploaded CSV sample", value=csv_available, disabled=not csv_available)
sample_size = st.sidebar.select_slider(
    "CSV sample size",
    options=[50000, 100000, 250000, 500000, 1000000],
    value=250000,
    disabled=not use_live_data,
)
page = st.sidebar.radio(
    "Navigate",
    ["Executive Overview", "Explore Data", "Live Map", "Live Severity Prediction", "Model Performance", "Notebook Gallery"],
)
st.sidebar.divider()

live_df: pd.DataFrame | None = None
live_summary: dict[str, pd.DataFrame | int | float] | None = None
if use_live_data and csv_available:
    live_df = load_accident_sample(str(CSV_PATH), int(sample_size))
    live_summary = summarize_accidents(live_df)
    active_severity_df = live_summary["severity"]
    active_state_df = live_summary["states"]
    active_city_df = live_summary["cities"]
    active_hourly_df = live_summary["hourly"]
    active_dow_df = live_summary["dow"]
    active_month_df = live_summary["monthly"]
    active_weather_df = live_summary["weather"]
    active_road_df = live_summary["road"]
    active_total = int(live_summary["total"])
    data_label = f"Live CSV sample: {active_total:,} rows"
else:
    active_severity_df = SEVERITY_DF
    active_state_df = STATE_DF
    active_city_df = CITY_DF
    active_hourly_df = HOURLY_DF
    active_dow_df = DOW_DF
    active_month_df = MONTH_DF
    active_weather_df = WEATHER_DF
    active_road_df = ROAD_DF
    active_total = 7_728_394
    data_label = "Saved notebook summary"

state_options = active_state_df["State"].astype(str).tolist()
weather_options = active_weather_df["Weather"].astype(str).tolist()
selected_state = st.sidebar.selectbox("Focus state", state_options, index=0)
selected_weather = st.sidebar.selectbox("Weather focus", weather_options, index=0)
st.sidebar.caption(data_label)

# Display model information
st.sidebar.divider()
st.sidebar.subheader("🤖 Model Status")

models_config = load_models_configuration()
if models_config:
    active_model_id = models_config.get('active_model', 'severity_model')
    active_model_info = None
    
    # Find active model info
    for model in models_config.get('models', []):
        if model['id'] == active_model_id:
            active_model_info = model
            break
    
    if active_model_info:
        st.sidebar.metric(
            "Active Model",
            active_model_info['name'],
            f"Accuracy: {active_model_info['accuracy']:.2%}"
        )
        
        # Show model details
        with st.sidebar.expander("📋 Model Details"):
            st.write(f"**Task:** {active_model_info.get('task', 'Severity prediction')}")
            st.write(f"**Type:** {active_model_info['model_type']}")
            st.write(f"**Version:** {active_model_info.get('version', '1.0')}")
            st.write(f"**File:** {active_model_info['file']}")
            st.write(f"**Status:** {'✅ Active' if active_model_info['is_active'] else '⏸️ Inactive'}")
            st.write(f"**Description:** {active_model_info['description']}")
            if active_model_info.get('notes'):
                st.write(f"**Notes:** {active_model_info['notes']}")
        
        # Show available models
        active_models = [m for m in models_config.get('models', []) if m['is_active']]
        st.sidebar.caption(f"Active models: {len(active_models)}/{len(models_config.get('models', []))}")
    
    model_available = get_active_model_path() and get_active_model_path().exists()
    if model_available:
        st.sidebar.success("✅ Model loaded and ready")
    else:
        st.sidebar.warning("⚠️ Model not available")
else:
    model_available = MODEL_PATH.exists()
    if model_available:
        st.sidebar.success("✅ Default model loaded")
    else:
        st.sidebar.warning("⚠️ No model available")

# Load model metadata
model_metadata = load_model_metadata()

st.markdown(
    """
    <div class="hero">
        <h1>US Accidents ML Deployment</h1>
        <p>Professional interactive interface for PySpark preprocessing, feature engineering, EDA, and model results.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

if page == "Executive Overview":
    c1, c2, c3, c4 = st.columns(4)
    severity2_share = active_severity_df.loc[active_severity_df["Severity"].eq("2"), "Share"]
    severity2_value = float(severity2_share.iloc[0]) if not severity2_share.empty else 0.0
    c1.metric("Rows in view", format_int(active_total))
    c2.metric("ML features", "45")
    c3.metric("Severity 2 share", f"{severity2_value:.2f}%")
    c4.metric("Best binary AUC", "0.8628")

    callout_text = "Charts are generated from the uploaded CSV sample." if use_live_data else "This deployment uses saved notebook outputs and exported figures."
    prediction_text = (
        f"Live prediction uses a saved trained classifier artifact. Weighted F1: {model_metadata.get('weighted_f1', 0):.4f}."
        if model_available
        else "No trained model artifact was found, so live prediction falls back to the scenario simulator."
    )
    st.markdown(
        f"""
        <div class="callout">
        {callout_text} {prediction_text}
        </div>
        """,
        unsafe_allow_html=True,
    )

    left, right = st.columns([1.15, 0.85])
    with left:
        fig = px.pie(
            active_severity_df,
            names="Severity",
            values="Count",
            hole=0.55,
            color_discrete_sequence=["#5dade2", "#146c94", "#f0a202", "#d64f34"],
        )
        fig.update_layout(title="Severity Distribution", height=430, margin=dict(l=10, r=10, t=58, b=20))
        st.plotly_chart(fig, width="stretch")
    with right:
        st.plotly_chart(plot_bar(IMPORTANCE_DF, "Feature", "Importance", "Top Random Forest Features", "#d64f34", "h"), width="stretch")

    a, b, c = st.columns(3)
    a.info("California, Florida, and Texas dominate the accident volume.")
    b.info("Morning and evening commute windows contain the strongest hourly peaks.")
    c.info("Accuracy should be interpreted carefully because severity classes are imbalanced.")

elif page == "Explore Data":
    st.subheader("Interactive Data Exploration")
    st.markdown(f'<p class="section-note">Filter and compare accident patterns. Source: {data_label}.</p>', unsafe_allow_html=True)

    tab_geo, tab_time, tab_weather, tab_road = st.tabs(["Geography", "Time", "Weather", "Road Features"])

    with tab_geo:
        col1, col2 = st.columns(2)
        with col1:
            st.plotly_chart(plot_bar(active_state_df, "State", "Accidents", "Top States by Accident Count"), width="stretch")
        with col2:
            filtered_cities = active_city_df[active_city_df["State"].astype(str).eq(selected_state)]
            if filtered_cities.empty:
                filtered_cities = active_city_df
            st.plotly_chart(plot_bar(filtered_cities, "City", "Accidents", f"City Focus: {selected_state}", "#d64f34"), width="stretch")

    with tab_time:
        col1, col2 = st.columns(2)
        with col1:
            st.plotly_chart(plot_bar(active_hourly_df, "Hour", "Accidents", "Accidents by Hour", "#146c94"), width="stretch")
        with col2:
            st.plotly_chart(plot_bar(active_dow_df, "Day", "Accidents", "Day-of-Week Distribution", "#5a7d3a"), width="stretch")
        fig = px.line(active_month_df, x="Month", y="Accidents", markers=True, title="Monthly Accident Totals", color_discrete_sequence=["#d64f34"])
        fig.update_layout(height=360, plot_bgcolor="white", margin=dict(l=10, r=20, t=58, b=20))
        st.plotly_chart(fig, width="stretch")

    with tab_weather:
        filtered_weather = active_weather_df.copy()
        filtered_weather["Selected"] = filtered_weather["Weather"].eq(selected_weather)
        fig = px.bar(
            filtered_weather.sort_values("Accidents"),
            x="Accidents",
            y="Weather",
            orientation="h",
            color="Selected",
            color_discrete_map={True: "#d64f34", False: "#146c94"},
            title="Top Weather Conditions During Accidents",
        )
        fig.update_layout(height=460, plot_bgcolor="white", showlegend=False, margin=dict(l=10, r=20, t=58, b=20))
        st.plotly_chart(fig, width="stretch")
        st.caption("Bad weather records are about 10.51% of the dataset, while normal weather records are 89.49%.")

    with tab_road:
        st.plotly_chart(plot_bar(active_road_df, "Feature", "Accidents", "Selected Road Feature Accident Counts", "#5a7d3a"), width="stretch")

elif page == "Live Map":
    st.subheader("Live Accident Map")
    st.markdown(f'<p class="section-note">Sampled map points from the uploaded CSV. Source: {data_label}.</p>', unsafe_allow_html=True)
    if not use_live_data or live_summary is None:
        st.info("Turn on 'Use uploaded CSV sample' in the sidebar to render the live map.")
    else:
        map_df = live_summary["map_sample"].copy()
        map_df = map_df[map_df["State"].astype(str).eq(selected_state)]
        if map_df.empty:
            map_df = live_summary["map_sample"].copy()
            st.caption(f"No sampled map points for {selected_state}; showing all sampled states.")
        fig = px.scatter_map(
            map_df,
            lat="Start_Lat",
            lon="Start_Lng",
            color="Severity",
            hover_data=["State", "City", "Weather_Condition"],
            zoom=3,
            height=650,
            color_continuous_scale=["#5dade2", "#146c94", "#f0a202", "#d64f34"],
        )
        fig.update_layout(margin=dict(l=0, r=0, t=0, b=0))
        st.plotly_chart(fig, width="stretch")
        st.dataframe(map_df.head(200), width="stretch", hide_index=True)

elif page == "Live Severity Prediction":
    st.subheader("Live Severity Prediction")
    st.markdown('<p class="section-note">This page uses the saved trained severity classifier when available, with the rule-based simulator kept as a transparent fallback.</p>', unsafe_allow_html=True)

    left, right = st.columns([0.92, 1.08])
    with left:
        state = st.selectbox("State", state_options, index=state_options.index(selected_state))
        day = st.selectbox("Day", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], index=4)
        month = st.selectbox("Month", MONTH_ORDER, index=11)
        hour = st.slider("Hour of day", 0, 23, 17)
        weather = st.selectbox("Weather condition", ["Fair", "Cloudy", "Light Rain", "Heavy Rain", "Fog", "Light Snow", "Thunderstorm"], index=2)
        temperature = st.slider("Temperature (F)", -10, 115, 48)
        humidity = st.slider("Humidity (%)", 0, 100, 82)
        visibility = st.slider("Visibility (mi)", 0.0, 20.0, 4.0, 0.5)
        wind_speed = st.slider("Wind speed (mph)", 0.0, 60.0, 18.0, 1.0)
        precipitation = st.slider("Precipitation (in)", 0.0, 3.0, 0.2, 0.05)
        distance = st.slider("Impact distance (mi)", 0.0, 10.0, 1.2, 0.1)
        st.write("Road context")
        c1, c2, c3 = st.columns(3)
        junction = c1.checkbox("Junction", value=True)
        crossing = c2.checkbox("Crossing", value=True)
        traffic_signal = c3.checkbox("Traffic signal", value=True)
        stop = c1.checkbox("Stop")
        railway = c2.checkbox("Railway")

    scenario = Scenario(
        hour=hour,
        day=day,
        month=month,
        temperature=temperature,
        humidity=humidity,
        visibility=visibility,
        wind_speed=wind_speed,
        precipitation=precipitation,
        weather=weather,
        junction=junction,
        crossing=crossing,
        traffic_signal=traffic_signal,
        stop=stop,
        railway=railway,
        distance=distance,
        state=state,
    )
    estimate = estimate_scenario(scenario)
    model_prediction = predict_scenario_with_model(scenario)

    with right:
        if model_prediction is not None:
            high_probability = float(model_prediction["high_severity_probability"]) * 100
            confidence = float(model_prediction["confidence"]) * 100
            predicted_severity = int(model_prediction["prediction"])
            st.markdown(
                f"""
                <div class="risk-card">
                    <div>Model prediction</div>
                    <h2>Severity {predicted_severity}</h2>
                    <p>Confidence: {confidence:.1f}% | High-severity probability: {high_probability:.1f}%</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            probability_df = model_prediction["probability_df"]
            fig = px.bar(
                probability_df,
                x="Severity",
                y="Probability",
                title="Predicted Probability by Severity Class",
                text="Probability",
                color="Severity",
                color_discrete_sequence=["#5dade2", "#146c94", "#f0a202", "#d64f34"],
            )
            fig.update_traces(texttemplate="%{text:.1%}", textposition="outside", cliponaxis=False)
            fig.update_layout(height=330, yaxis_tickformat=".0%", plot_bgcolor="white", showlegend=False, margin=dict(l=10, r=20, t=58, b=20))
            st.plotly_chart(fig, width="stretch")

            c1, c2, c3 = st.columns(3)
            c1.metric("Predicted severity", predicted_severity)
            c2.metric("Model confidence", f"{confidence:.1f}%")
            c3.metric("High severity", f"{high_probability:.1f}%")

            if model_metadata:
                st.caption(
                    f"Model artifact: HistGradientBoostingClassifier trained on {model_metadata.get('training_rows', 0):,} rows. "
                    f"Validation weighted F1: {model_metadata.get('weighted_f1', 0):.4f}; macro F1: {model_metadata.get('macro_f1', 0):.4f}."
                )
        else:
            st.markdown(
                f"""
                <div class="risk-card">
                    <div>Estimated high-severity probability</div>
                    <h2>{estimate["probability"]}%</h2>
                    <p>Risk level: {estimate["label"]} | Expected severity class: {estimate["severity"]}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            gauge = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=float(estimate["probability"]),
                    number={"suffix": "%"},
                    gauge={
                        "axis": {"range": [0, 100]},
                        "bar": {"color": "#d64f34"},
                        "steps": [
                            {"range": [0, 38], "color": "#d8ead3"},
                            {"range": [38, 65], "color": "#fff0c2"},
                            {"range": [65, 100], "color": "#f7c3b8"},
                        ],
                    },
                )
            )
            gauge.update_layout(height=300, margin=dict(l=10, r=10, t=20, b=10))
            st.plotly_chart(gauge, width="stretch")

        c1, c2, c3 = st.columns(3)
        c1.metric("Weather risk score", int(estimate["weather_risk"]), "0 to 5")
        c2.metric("Road feature count", int(estimate["infrastructure_count"]))
        c3.metric("Scenario state", state)
        st.write("Main drivers")
        for reason in estimate["reasons"]:
            st.write(f"- {reason}")
        if model_prediction is not None:
            st.caption("These results come from the saved deployment model artifact. The driver list below remains the explainable feature-rule context.")
        else:
            st.caption("No saved model artifact was found, so this is the fallback explainable simulator.")

elif page == "Model Performance":
    st.subheader("Spark ML Model Performance")
    st.markdown('<p class="section-note">Baseline models, PCA variants, and grid-search tuning outputs from the notebook.</p>', unsafe_allow_html=True)

    if model_metadata:
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Deployment model", model_metadata.get("model_type", "Classifier"))
        m2.metric("Training rows", f"{model_metadata.get('training_rows', 0):,}")
        m3.metric("Accuracy", f"{model_metadata.get('accuracy', 0):.4f}")
        m4.metric("Weighted F1", f"{model_metadata.get('weighted_f1', 0):.4f}")
        st.success("The Live Severity Prediction page is connected to this saved model artifact.")

    st.dataframe(MODEL_DF, width="stretch", hide_index=True)
    col1, col2 = st.columns(2)
    with col1:
        fig = px.bar(
            MODEL_DF,
            x="Accuracy",
            y="Model",
            color="Features",
            orientation="h",
            facet_row="Task",
            title="Accuracy by Model",
            text="Accuracy",
            color_discrete_sequence=["#146c94", "#d64f34"],
        )
        fig.update_traces(texttemplate="%{text:.4f}", textposition="outside")
        fig.update_layout(height=520, plot_bgcolor="white", margin=dict(l=10, r=20, t=58, b=20))
        st.plotly_chart(fig, width="stretch")
    with col2:
        st.plotly_chart(plot_bar(IMPORTANCE_DF, "Feature", "Importance", "Feature Importance: RF Severity", "#d64f34", "h"), width="stretch")

    st.warning(
        "Regression results in the notebook include Distance(mi) as both feature and target. Treat regression metrics as leakage-contaminated until the feature set is corrected and rerun."
    )

elif page == "Notebook Gallery":
    st.subheader("Notebook Graph Gallery")
    st.markdown('<p class="section-note">The images below are the exported PNG outputs saved from the notebook.</p>', unsafe_allow_html=True)
    gallery = graph_gallery()
    if not gallery:
        st.error("No graph files were found in notebook_graphs.")
    else:
        selected = st.selectbox("Select figure", [title for title, _ in gallery])
        path = dict(gallery)[selected]
        st.image(str(path), caption=selected, width="stretch")

        with st.expander("Show all figures"):
            cols = st.columns(2)
            for idx, (title, image_path) in enumerate(gallery):
                with cols[idx % 2]:
                    st.image(str(image_path), caption=title, width="stretch")
