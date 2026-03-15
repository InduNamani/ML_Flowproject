import os
import sys
import numpy as np
import pandas as pd
from dataclasses import dataclass
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OrdinalEncoder, StandardScaler

from src.exception import CustomException
from src.logger import logger
from src.utills import save_object


@dataclass
class DataTransformationConfig:
    preprocessor_obj_file_path: str = os.path.join("artifacts", "preprocessor.pkl")


class DataTransformation:
    def __init__(self):
        self.data_transformation_config = DataTransformationConfig()

    def get_data_transformer_object(self):
        """
        Build preprocessing pipeline for numerical and categorical features.
        """
        try:
            numerical_features = [
                "stock_quantity",
                "daily_sales_rate",
                "days_until_expiry",
                "reorder_frequency_days",
                "price_per_unit",
                "temperature_c",
                "humidity_percent",
                "months_in_stock",
                "past_expiry_count",
                "days_to_sell",
            ]

            categorical_features = [
                "medicine_type",
                "season",
                "storage_condition",
            ]

            # Numerical pipeline
            num_pipeline = Pipeline(steps=[
                ("imputer", SimpleImputer(strategy="median")),
                ("scaler", StandardScaler()),
            ])

            # Categorical pipeline
            cat_pipeline = Pipeline(steps=[
                ("imputer", SimpleImputer(strategy="most_frequent")),
                ("encoder", OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1)),
                ("scaler", StandardScaler()),
            ])

            # Combined transformer
            preprocessor = ColumnTransformer(transformers=[
                ("num_pipeline", num_pipeline, numerical_features),
                ("cat_pipeline", cat_pipeline, categorical_features),
            ])

            logger.info(f"Numerical features: {numerical_features}")
            logger.info(f"Categorical features: {categorical_features}")

            return preprocessor

        except Exception as e:
            raise CustomException(e, sys)

    def initiate_data_transformation(self, train_path, test_path):
        try:
            train_df = pd.read_csv(train_path)
            test_df = pd.read_csv(test_path)

            logger.info("Train and test data loaded successfully")

            target_column = "expiry_risk"
            drop_columns = [target_column]

            # Split features and target
            X_train = train_df.drop(columns=drop_columns)
            y_train = train_df[target_column]

            X_test = test_df.drop(columns=drop_columns)
            y_test = test_df[target_column]

            # Encode target labels
            label_map = {"Low Risk": 0, "Medium Risk": 1, "High Risk": 2}
            y_train = y_train.map(label_map)
            y_test = y_test.map(label_map)

            logger.info("Target encoding done: Low Risk=0, Medium Risk=1, High Risk=2")

            # Get preprocessor
            preprocessor = self.get_data_transformer_object()

            # Fit & transform
            X_train_transformed = preprocessor.fit_transform(X_train)
            X_test_transformed = preprocessor.transform(X_test)

            logger.info("Preprocessing pipeline applied successfully")

            # Combine transformed features with target
            train_arr = np.c_[X_train_transformed, np.array(y_train)]
            test_arr = np.c_[X_test_transformed, np.array(y_test)]

            # Save preprocessor
            save_object(
                file_path=self.data_transformation_config.preprocessor_obj_file_path,
                obj=preprocessor,
            )

            logger.info(f"Preprocessor saved at: {self.data_transformation_config.preprocessor_obj_file_path}")

            return (
                train_arr,
                test_arr,
                self.data_transformation_config.preprocessor_obj_file_path,
            )

        except Exception as e:
            raise CustomException(e, sys)