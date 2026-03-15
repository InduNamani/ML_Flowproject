from setuptools import setup, find_packages

setup(
    name="medicine_expiry_predictor",
    version="1.0.0",
    author="Your Name",
    author_email="your@email.com",
    packages=find_packages(),
    install_requires=[
        "pandas",
        "numpy",
        "scikit-learn",
        "mlflow",
        "streamlit",
        "xgboost",
        "matplotlib",
        "seaborn",
        "dill",
    ],
)