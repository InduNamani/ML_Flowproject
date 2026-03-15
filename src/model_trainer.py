import os
import sys
import mlflow
import mlflow.sklearn
import numpy as np
from dataclasses import dataclass
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, classification_report

from src.exception import CustomException
from src.logger import logger
from src.utills import save_object, evaluate_models


@dataclass
class ModelTrainerConfig:
    trained_model_file_path: str = os.path.join("artifacts", "model.pkl")


class ModelTrainer:
    def __init__(self):
        self.model_trainer_config = ModelTrainerConfig()

    def initiate_model_trainer(self, train_array, test_array):
        try:
            logger.info("Splitting train/test arrays into features and target")

            X_train = train_array[:, :-1]
            y_train = train_array[:, -1]
            X_test = test_array[:, :-1]
            y_test = test_array[:, -1]

            # Define all models to compare
            models = {
                "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
                "Decision Tree": DecisionTreeClassifier(random_state=42),
                "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
                "Gradient Boosting": GradientBoostingClassifier(n_estimators=100, random_state=42),
                "XGBoost": XGBClassifier(use_label_encoder=False, eval_metric="mlogloss", random_state=42),
            }

            # MLflow experiment
            mlflow.set_experiment("Medicine_Expiry_Risk_Predictor")

            logger.info("Starting MLflow experiment tracking for all models")

            with mlflow.start_run(run_name="Model_Comparison"):
                # Evaluate all models — logs each to MLflow inside evaluate_models
                model_report = evaluate_models(
                    X_train=X_train,
                    y_train=y_train,
                    X_test=X_test,
                    y_test=y_test,
                    models=models,
                )

                logger.info(f"Model Report: {model_report}")

                # Pick best model
                best_model_name = max(model_report, key=model_report.get)
                best_model_score = model_report[best_model_name]

                logger.info(f"Best Model: {best_model_name} with accuracy: {best_model_score:.4f}")

                if best_model_score < 0.6:
                    raise CustomException("No model achieved acceptable accuracy (>60%)", sys)

                # Retrain best model on full data
                best_model = models[best_model_name]
                best_model.fit(X_train, y_train)
                y_pred = best_model.predict(X_test)

                final_accuracy = accuracy_score(y_test, y_pred)
                report = classification_report(y_test, y_pred,
                                               target_names=["Low Risk", "Medium Risk", "High Risk"])

                logger.info(f"\nFinal Classification Report:\n{report}")

                # Log best model summary to MLflow
                mlflow.log_param("best_model", best_model_name)
                mlflow.log_metric("best_model_accuracy", final_accuracy)
                mlflow.sklearn.log_model(best_model, artifact_path="best_model",
                                         registered_model_name="MedicineExpiryRiskPredictor")

                # Save best model locally
                save_object(
                    file_path=self.model_trainer_config.trained_model_file_path,
                    obj=best_model,
                )

                logger.info(f"Best model saved at: {self.model_trainer_config.trained_model_file_path}")

            return final_accuracy, best_model_name

        except Exception as e:
            raise CustomException(e, sys)