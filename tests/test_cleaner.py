
import pandas as pd

from src.cleaner import clean_data


def test_duplicate_removal():

    df = pd.DataFrame({
        "customer_id": [101, 101],
        "name": ["Raju", "Raju"],
        "age": [25, 25],
        "city": ["Delhi", "Delhi"],
        "purchase_amount": [2000, 2000]
    })

    cleaned_df, report = clean_data(df)

    assert len(cleaned_df) == 1
    assert report["duplicates_removed"] == 1


def test_missing_age():

    df = pd.DataFrame({
        "customer_id": [101, 102],
        "name": ["Raju", "Priya"],
        "age": [25, None],
        "city": ["Delhi", "Mumbai"],
        "purchase_amount": [2000, 3000]
    })

    cleaned_df, report = clean_data(df)

    assert cleaned_df["age"].isnull().sum() == 0


def test_invalid_age():

    df = pd.DataFrame({
        "customer_id": [101, 102],
        "name": ["Raju", "Priya"],
        "age": [25, 200],
        "city": ["Delhi", "Mumbai"],
        "purchase_amount": [2000, 3000]
    })

    cleaned_df, report = clean_data(df)

    assert cleaned_df["age"].max() <= 100


def test_cleaned_columns():

    df = pd.DataFrame({
        "customer_id": [101],
        "name": ["Raju"],
        "age": [25],
        "city": ["Delhi"],
        "purchase_amount": [2000]
    })

    cleaned_df, report = clean_data(df)

    assert "customer_id" in cleaned_df.columns
    assert "purchase_amount" in cleaned_df.columns
