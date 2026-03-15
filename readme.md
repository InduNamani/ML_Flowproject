# 💊 Medicine Expiry Risk Predictor

A Machine Learning project that predicts whether a medicine in a pharmacy
is at risk of expiring before being sold — tracked and managed using **MLflow**.

---

## 🚀 How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
python setup.py install
```

### 2. Train the model
```bash
python -m src.pipeline.train_pipeline
```

### 3. Launch the Streamlit app
```bash
streamlit run app.py
```

### 4. View MLflow experiment dashboard
```bash
mlflow ui
```
Then open: http://localhost:5000

---

## 📁 Project Structure

```
ML-PROJECT/
├── artifacts/               # Saved model, preprocessor, datasets
├── src/
│   ├── components/
│   │   ├── data_ingestion.py       # Generate & split dataset
│   │   └── data_transformation.py  # Feature engineering & preprocessing
│   ├── pipeline/
│   │   ├── train_pipeline.py       # End-to-end training pipeline
│   │   └── predict_pipeline.py     # Prediction pipeline
│   ├── model_trainer.py            # Train & compare models via MLflow
│   ├── exception.py                # Custom exception handling
│   ├── logger.py                   # Logging setup
│   └── utills.py                   # Helper functions + MLflow logging
├── app.py                   # Streamlit web app
├── requirements.txt
└── setup.py
```

---

## 🧠 ML Models Compared via MLflow
- Logistic Regression
- Decision Tree
- Random Forest
- Gradient Boosting
- XGBoost ✅ (usually best)

## 🎯 Output Classes
| Label | Meaning |
|---|---|
| 🟢 Low Risk | Medicine will sell before expiry |
| 🟡 Medium Risk | Monitor closely |
| 🔴 High Risk | Likely to expire unsold — take action |