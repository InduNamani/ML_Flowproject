import sys
from src.components.data_ingestion import DataIngestion
from src.components.data_transformation import DataTransformation
from src.model_trainer import ModelTrainer
from src.exception import CustomException
from src.logger import logger


def run_training_pipeline():
    try:
        logger.info("=" * 60)
        logger.info("TRAINING PIPELINE STARTED")
        logger.info("=" * 60)

        # Step 1: Data Ingestion
        logger.info("STEP 1: Data Ingestion")
        data_ingestion = DataIngestion()
        train_path, test_path = data_ingestion.initiate_data_ingestion()

        # Step 2: Data Transformation
        logger.info("STEP 2: Data Transformation")
        data_transformation = DataTransformation()
        train_arr, test_arr, preprocessor_path = data_transformation.initiate_data_transformation(
            train_path, test_path
        )

        # Step 3: Model Training
        logger.info("STEP 3: Model Training with MLflow")
        model_trainer = ModelTrainer()
        accuracy, best_model = model_trainer.initiate_model_trainer(train_arr, test_arr)

        logger.info("=" * 60)
        logger.info(f"TRAINING COMPLETE | Best Model: {best_model} | Accuracy: {accuracy:.4f}")
        logger.info("=" * 60)

        return accuracy, best_model

    except Exception as e:
        raise CustomException(e, sys)


if __name__ == "__main__":
    accuracy, best_model = run_training_pipeline()
    print(f"\n✅ Training Complete!")
    print(f"🏆 Best Model: {best_model}")
    print(f"📊 Accuracy: {accuracy:.4f}")
    print(f"\n▶ Run MLflow UI: mlflow ui")
    print(f"▶ Run App: streamlit run app.py")