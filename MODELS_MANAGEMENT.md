# 🤖 Models Management Guide

## Overview

The US Accidents ML project now includes an interactive **Models Management System** that allows you to:

- 📋 View all available ML models with their performance metrics
- ✅ Toggle models between Active/Inactive status
- 🎯 Select which model to use for predictions
- 💾 Persist configuration across sessions

---

## 📱 Using the Notebook Interface

### Accessing the Models Manager

1. Open the notebook: **`US Accidents Comprehensive Visual Analysis.ipynb`**
2. Scroll to the bottom to find the **"🚀 MODEL DEPLOYMENT & MANAGEMENT"** section
3. Run the cell titled **"🤖 MODEL MANAGEMENT INTERFACE"**

### Features

#### 🔍 View Models

- Model name and type
- Model accuracy score
- File path and ID
- Description

#### ✅ Toggle Models Active/Inactive

- Click the toggle button for each model
- **Green (✅ Active)**: Model is available for deployment
- **Red (⏸️ Inactive)**: Model is disabled
- Multiple models can be active simultaneously

#### 🎯 Select Active Model for Deployment

- Use the dropdown menu to select which model to use
- The selected model will be loaded by the deployment app
- Shows: "Active Model for Deployment"

#### 💾 Save Configuration

- Click **"💾 Save Configuration"** button
- Settings are persisted to `deployment/models/models_config.json`
- Deployment app automatically loads these settings on restart

#### 🔄 Reload Configuration

- Click **"🔄 Reload"** button to discard unsaved changes
- Reloads current configuration from disk

---

## ⚙️ Configuration File

### Location

```
deployment/models/models_config.json
```

### File Structure

```json
{
  "active_model": "severity_model",
  "models": [
    {
      "id": "severity_model",
      "name": "Accident Severity Predictor",
      "description": "Predicts accident severity level (1-4)",
      "model_type": "HistGradientBoostingClassifier",
      "file": "severity_model.joblib",
      "metadata_file": "severity_model_metadata.json",
      "accuracy": 0.6026,
      "is_active": true
    }
  ]
}
```

### Configuration Fields

| Field           | Type    | Description                            |
| --------------- | ------- | -------------------------------------- |
| `active_model`  | string  | ID of the model to use for deployment  |
| `models`        | array   | List of available models               |
| `id`            | string  | Unique identifier for the model        |
| `name`          | string  | Display name of the model              |
| `description`   | string  | What the model does                    |
| `model_type`    | string  | Scikit-learn/Spark model class name    |
| `file`          | string  | Filename of the .joblib model file     |
| `metadata_file` | string  | Filename of the model metadata JSON    |
| `accuracy`      | float   | Model accuracy on test set             |
| `is_active`     | boolean | Whether the model is available for use |

---

## 🚀 Deployment App Integration

### Sidebar Display

The Streamlit deployment app now displays:

- **Active Model**: Name and accuracy of the currently selected model
- **Model Details** (expandable):
  - Model type
  - Model file
  - Active status
  - Description
- **Status**: Number of active models

### Configuration Loading

The app automatically:

1. Loads `models_config.json` on startup
2. Gets the active model path from configuration
3. Loads and uses that model for predictions
4. Falls back to default model if config not found

### Running the Deployment App

```bash
streamlit run deployment/app.py
```

The app will display the active model information in the left sidebar under "🤖 Model Status".

---

## 📊 Model Information Display

### In Notebook UI

- Model name, type, and accuracy
- File path and unique ID
- Model description
- Active/Inactive status
- Status indicator (✅/⏸️)

### In Deployment App

- Sidebar metric showing active model and accuracy
- Expandable model details section
- Model artifact information
- Training metrics (if available in metadata)

---

## ➕ Adding New Models

To add a new model to the system:

### Step 1: Save the Model

Place your trained model file in `deployment/models/`:

```
deployment/models/
├── new_model.joblib
├── new_model_metadata.json
├── severity_model.joblib
└── severity_model_metadata.json
```

### Step 2: Create Metadata File

Create a JSON metadata file for your model (see `severity_model_metadata.json` as template)

### Step 3: Update Configuration

Edit `deployment/models/models_config.json` and add your model:

```json
{
  "models": [
    {
      "existing model..."
    },
    {
      "id": "new_model",
      "name": "Your Model Name",
      "description": "What it predicts",
      "model_type": "ModelClassName",
      "file": "new_model.joblib",
      "metadata_file": "new_model_metadata.json",
      "accuracy": 0.85,
      "is_active": false
    }
  ]
}
```

### Step 4: Use the Notebook UI

- Run the Models Management cell
- Toggle the new model to active
- Select it from the dropdown
- Click "Save Configuration"

---

## 🔧 Troubleshooting

### Model Not Loading

- Check that model file exists in `deployment/models/`
- Verify file path in configuration is correct
- Check that metadata file also exists
- Ensure `.joblib` file is valid (can be opened with `joblib.load()`)

### Configuration Not Saving

- Check write permissions on `deployment/models/` directory
- Verify JSON syntax is valid
- Check that all required fields are present
- Look for error messages in notebook output

### Deployment App Shows Wrong Model

- Reload the Streamlit app (browser refresh)
- Check `active_model` field in config matches a model ID
- Verify the model file exists at the path specified
- Check model status (is_active field)

### Notebook Cell Not Running

- Ensure all required libraries are installed (ipywidgets, joblib, pandas)
- Restart the notebook kernel
- Check that file paths are correct (Windows vs Linux paths)

---

## 📝 API Reference

### Notebook Functions

```python
load_models_config()          # Load configuration from JSON
save_models_config(config)    # Save configuration to JSON
create_model_ui()             # Create interactive UI
```

### Deployment App Functions

```python
load_models_configuration()   # Load config, cache with Streamlit
get_active_model_path()       # Get path of active model
load_severity_model()         # Load the active model
load_model_metadata()         # Load active model's metadata
```

---

## 🎯 Example Workflows

### Workflow 1: Switch Active Model

1. Run the Models Management cell in notebook
2. Find the model you want to use
3. Select it from the dropdown: "Select Model for Deployment"
4. Click "💾 Save Configuration"
5. Restart the Streamlit app
6. App now uses the new model

### Workflow 2: Disable a Model

1. Run the Models Management cell
2. Find the model you want to disable
3. Click its toggle button (turns red)
4. Click "💾 Save Configuration"
5. Model is now inactive but configuration is preserved

### Workflow 3: Add a New Model

1. Train and save your model: `new_model.joblib`
2. Create metadata file: `new_model_metadata.json`
3. Update `models_config.json` with new model entry
4. Run notebook's Models Management cell
5. Select new model from dropdown
6. Click "💾 Save Configuration"
7. Restart deployment app to use it

---

## 🔒 Best Practices

✅ **Do:**

- Always validate models before marking as active
- Keep metadata files up to date with model performance
- Document what each model predicts
- Test models in the notebook before deploying
- Version your models with descriptive names

❌ **Don't:**

- Edit `models_config.json` manually without checking syntax
- Delete model files that are in the configuration
- Use models with completely broken metadata
- Change model IDs after deployment (breaks references)
- Leave too many models active if it affects performance

---

## 📚 Additional Resources

- Model files location: `deployment/models/`
- Configuration location: `deployment/models/models_config.json`
- Notebook location: `US Accidents Comprehensive Visual Analysis.ipynb`
- Deployment app: `deployment/app.py`

---

**Last Updated:** May 7, 2026  
**Version:** 1.0
