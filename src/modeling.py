import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

from sklearn.metrics import (
    mean_squared_error,
    r2_score,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor


def create_preprocessor(categorical_features):

    preprocessor = ColumnTransformer(

        transformers=[

            (
                "cat",
                OneHotEncoder(handle_unknown="ignore"),
                categorical_features
            )
        ],

        remainder="passthrough"
    )

    return preprocessor


def split_data(X, y, test_size=0.2):

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=42
    )

    return X_train, X_test, y_train, y_test


def train_linear_regression(
    X_train,
    y_train,
    preprocessor
):

    model = Pipeline([

        ("preprocessor", preprocessor),

        ("model", LinearRegression())
    ])

    model.fit(X_train, y_train)

    return model


def train_random_forest(
    X_train,
    y_train,
    preprocessor
):

    model = Pipeline([

        ("preprocessor", preprocessor),

        (
            "model",
            RandomForestRegressor(
                n_estimators=100,
                random_state=42
            )
        )
    ])

    model.fit(X_train, y_train)

    return model


def train_xgboost(
    X_train,
    y_train,
    preprocessor
):

    model = Pipeline([

        ("preprocessor", preprocessor),

        (
            "model",
            XGBRegressor(
                n_estimators=100,
                learning_rate=0.1,
                max_depth=5,
                random_state=42
            )
        )
    ])

    model.fit(X_train, y_train)

    return model


def evaluate_regression_model(
    model,
    X_test,
    y_test
):

    predictions = model.predict(X_test)

    rmse = np.sqrt(
        mean_squared_error(
            y_test,
            predictions
        )
    )

    r2 = r2_score(
        y_test,
        predictions
    )

    return rmse, r2


def create_model_comparison_table(
    rmse_lr,
    r2_lr,
    rmse_rf,
    r2_rf,
    rmse_xgb,
    r2_xgb
):

    comparison = pd.DataFrame({

        "Model": [
            "Linear Regression",
            "Random Forest",
            "XGBoost"
        ],

        "RMSE": [
            rmse_lr,
            rmse_rf,
            rmse_xgb
        ],

        "R²": [
            r2_lr,
            r2_rf,
            r2_xgb
        ]
    })

    return comparison