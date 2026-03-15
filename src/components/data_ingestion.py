import os
import sys
import pandas as pd
import numpy as np
from dataclasses import dataclass
from sklearn.model_selection import train_test_split

from src.logger import logger
from src.exception import CustomException


@dataclass
class DataIngestionConfig:
    raw_data_path: str = os.path.join("artifacts", "raw_data.csv")
    train_data_path: str = os.path.join("artifacts", "train.csv")
    test_data_path: str = os.path.join("artifacts", "test.csv")


class DataIngestion:
    def __init__(self):
        self.ingestion_config = DataIngestionConfig()

    def generate_synthetic_data(self):
        """
        Generate realistic medicine pharmacy inventory dataset.
        Columns match real pharmacy stock management scenarios.
        """
        np.random.seed(42)
        n = 2000

        medicine_types = ["Antibiotic", "Painkiller", "Vitamin", "Antacid", "Antidiabetic",
                          "Antihypertensive", "Antifungal", "Antipyretic", "Supplement", "Syrup"]
        seasons = ["Summer", "Winter", "Monsoon", "Spring"]
        storage = ["Refrigerated", "Room Temperature", "Cool & Dry"]

        data = {
            "medicine_type": np.random.choice(medicine_types, n),
            "stock_quantity": np.random.randint(10, 500, n),
            "daily_sales_rate": np.random.uniform(0.5, 20.0, n).round(2),
            "days_until_expiry": np.random.randint(10, 730, n),
            "reorder_frequency_days": np.random.randint(7, 90, n),
            "season": np.random.choice(seasons, n),
            "storage_condition": np.random.choice(storage, n),
            "price_per_unit": np.random.uniform(5, 500, n).round(2),
            "temperature_c": np.random.uniform(15, 42, n).round(1),
            "humidity_percent": np.random.uniform(30, 90, n).round(1),
            "months_in_stock": np.random.randint(0, 24, n),
            "past_expiry_count": np.random.randint(0, 10, n),
        }

        df = pd.DataFrame(data)

        # Calculate days_to_sell = stock / daily_sales_rate
        df["days_to_sell"] = (df["stock_quantity"] / df["daily_sales_rate"]).round(1)

        # Target: expiry_risk
        # Logic: if days_to_sell > days_until_expiry → HIGH risk of expiring unsold
        def assign_risk(row):
            ratio = row["days_to_sell"] / (row["days_until_expiry"] + 1)
            if ratio > 1.2 or row["days_until_expiry"] < 30:
                return "High Risk"
            elif ratio > 0.7 or row["days_until_expiry"] < 90:
                return "Medium Risk"
            else:
                return "Low Risk"

        df["expiry_risk"] = df.apply(assign_risk, axis=1)

        logger.info(f"Synthetic dataset created with shape: {df.shape}")
        logger.info(f"Risk distribution:\n{df['expiry_risk'].value_counts()}")
        return df

    def initiate_data_ingestion(self):
        logger.info("Data Ingestion started")
        try:
            # Generate dataset
            df = self.generate_synthetic_data()

            # Save raw data
            os.makedirs(os.path.dirname(self.ingestion_config.raw_data_path), exist_ok=True)
            df.to_csv(self.ingestion_config.raw_data_path, index=False)
            logger.info(f"Raw data saved at: {self.ingestion_config.raw_data_path}")

            # Train-test split
            train_set, test_set = train_test_split(df, test_size=0.2, random_state=42)
            train_set.to_csv(self.ingestion_config.train_data_path, index=False, header=True)
            test_set.to_csv(self.ingestion_config.test_data_path, index=False, header=True)

            logger.info(f"Train data saved: {self.ingestion_config.train_data_path}")
            logger.info(f"Test data saved: {self.ingestion_config.test_data_path}")
            logger.info("Data Ingestion completed successfully")

            return (
                self.ingestion_config.train_data_path,
                self.ingestion_config.test_data_path,
            )

        except Exception as e:
            raise CustomException(e, sys)