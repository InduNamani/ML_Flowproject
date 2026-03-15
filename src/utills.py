import os
import sys
import dill
import numpy as np
import mlflow
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score, classification_report
)
from src.exception import CustomException
from src.logger import logger


def save_object(file_path, obj):
    try:
        dir_path = os.path.dirname(file_path)
        os.makedirs(dir_path, exist_ok=True)
        with open(file_path, "wb") as file_obj:
            dill.dump(obj, file_obj)
        logger.info(f"Object saved at: {file_path}")
    except Exception as e:
        raise CustomException(e, sys)


def load_object(file_path):
    try:
        with open(file_path, "rb") as file_obj:
            return dill.load(file_obj)
    except Exception as e:
        raise CustomException(e, sys)


def evaluate_models(X_train, y_train, X_test, y_test, models):
    """
    Train and evaluate multiple models.
    Returns a report dict with model name -> test accuracy.
    Also logs each model run to MLflow.
    """
    try:
        report = {}

        for model_name, model in models.items():
            logger.info(f"Training model: {model_name}")

            with mlflow.start_run(run_name=model_name, nested=True):
                # Train
                model.fit(X_train, y_train)

                # Predict
                y_train_pred = model.predict(X_train)
                y_test_pred = model.predict(X_test)

                # Metrics
                train_acc = accuracy_score(y_train, y_train_pred)
                test_acc = accuracy_score(y_test, y_test_pred)
                test_precision = precision_score(y_test, y_test_pred, average="weighted", zero_division=0)
                test_recall = recall_score(y_test, y_test_pred, average="weighted", zero_division=0)
                test_f1 = f1_score(y_test, y_test_pred, average="weighted", zero_division=0)

                # Log params & metrics to MLflow
                mlflow.log_param("model_name", model_name)
                mlflow.log_metric("train_accuracy", train_acc)
                mlflow.log_metric("test_accuracy", test_acc)
                mlflow.log_metric("precision", test_precision)
                mlflow.log_metric("recall", test_recall)
                mlflow.log_metric("f1_score", test_f1)

                # Log model
                mlflow.sklearn.log_model(model, artifact_path=model_name)

                logger.info(f"{model_name} | Train Acc: {train_acc:.4f} | Test Acc: {test_acc:.4f} | F1: {test_f1:.4f}")
                report[model_name] = test_acc

        return report

    except Exception as e:
        raise CustomException(e, sys)