import sys
import pandas as pd
from src.exception import CustomException
from src.logger import logger
from src.utills import load_object


class PredictPipeline:
    def __init__(self):
        pass

    def predict(self, features: pd.DataFrame):
        try:
            model_path = "artifacts/model.pkl"
            preprocessor_path = "artifacts/preprocessor.pkl"

            logger.info("Loading model and preprocessor")
            model = load_object(file_path=model_path)
            preprocessor = load_object(file_path=preprocessor_path)

            data_scaled = preprocessor.transform(features)
            prediction = model.predict(data_scaled)

            label_map = {0: "Low Risk", 1: "Medium Risk", 2: "High Risk"}
            return label_map.get(int(prediction[0]), "Unknown")

        except Exception as e:
            raise CustomException(e, sys)


class CustomData:
    def __init__(
        self,
        medicine_type: str,
        stock_quantity: int,
        daily_sales_rate: float,
        days_until_expiry: int,
        reorder_frequency_days: int,
        season: str,
        storage_condition: str,
        price_per_unit: float,
        temperature_c: float,
        humidity_percent: float,
        months_in_stock: int,
        past_expiry_count: int,
    ):
        self.medicine_type = medicine_type
        self.stock_quantity = stock_quantity
        self.daily_sales_rate = daily_sales_rate
        self.days_until_expiry = days_until_expiry
        self.reorder_frequency_days = reorder_frequency_days
        self.season = season
        self.storage_condition = storage_condition
        self.price_per_unit = price_per_unit
        self.temperature_c = temperature_c
        self.humidity_percent = humidity_percent
        self.months_in_stock = months_in_stock
        self.past_expiry_count = past_expiry_count

    def get_data_as_dataframe(self):
        try:
            days_to_sell = round(
                self.stock_quantity / (self.daily_sales_rate + 0.001), 1
            )
            data = {
                "medicine_type": [self.medicine_type],
                "stock_quantity": [self.stock_quantity],
                "daily_sales_rate": [self.daily_sales_rate],
                "days_until_expiry": [self.days_until_expiry],
                "reorder_frequency_days": [self.reorder_frequency_days],
                "season": [self.season],
                "storage_condition": [self.storage_condition],
                "price_per_unit": [self.price_per_unit],
                "temperature_c": [self.temperature_c],
                "humidity_percent": [self.humidity_percent],
                "months_in_stock": [self.months_in_stock],
                "past_expiry_count": [self.past_expiry_count],
                "days_to_sell": [days_to_sell],
            }
            return pd.DataFrame(data)
        except Exception as e:
            raise CustomException(e, sys)