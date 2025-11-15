<<<<<<< HEAD
# Melboune-House-Price-Predictor
Prediction Model
=======
# Melbourne House Price Prediction App

**Author:** Binod Chetri

This repository contains a Streamlit app and example scripts to train a Random Forest model for predicting house prices in Melbourne.  
Run the Streamlit app locally using `streamlit run app.py` after placing your trained pipeline file `melbourne_rf_pipeline.joblib` in the project root.

## Project structure

```
melbourne_house_price_project/
│
├── app.py                       # Streamlit application
├── melbourne_rf_pipeline.joblib # PLACEHOLDER, replace with your trained pipeline
├── melb_data.csv                # small sample dataset included
├── requirements.txt             # dependencies
├── README.md
└── notebook/
    └── melbourne_model_build.py # Full training script (python) adapted from Colab
```

## Local setup

1. Create and activate a virtual environment (recommended).
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. (Optional) Train the model using the training script in `notebook/melbourne_model_build.py` or use your Colab-exported `melbourne_rf_pipeline.joblib`.
4. Run the Streamlit app:
```bash
streamlit run app.py
```
Open `http://localhost:8501` in your browser.

## Notes
- The `melbourne_rf_pipeline.joblib` in this archive is a placeholder file. Replace it with the pipeline you trained in Colab (downloaded from Colab) for real predictions.
- The included `melb_data.csv` is a tiny sample for testing and demonstration only.
>>>>>>> 1fe5344 (Initial commit with LFS file)
