
import pandas as pd
import numpy as np


def clean_data(df):

    df = df.copy()

    # Standardize column names
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Remove unnecessary spaces
    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].str.strip()

    # Count duplicate rows
    duplicates_removed = int(df.duplicated().sum())

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Convert numeric columns
    df["age"] = pd.to_numeric(
        df["age"], errors="coerce"
    )

    df["purchase_amount"] = pd.to_numeric(
        df["purchase_amount"], errors="coerce"
    )

    # Handle invalid ages
    df.loc[
        (df["age"] < 0) | (df["age"] > 100),
        "age"
    ] = np.nan

    # Fill missing numerical values
    for column in ["age", "purchase_amount"]:

        median_value = df[column].median()

        if pd.notna(median_value):
            df[column] = df[column].fillna(median_value)

    # Standardize text
    df["name"] = df["name"].str.title()

    df["city"] = df["city"].str.title()

    # Handle missing categorical values
    df["name"] = df["name"].fillna("Unknown")

    df["city"] = df["city"].fillna("Unknown")

    # Identify potential outliers
    Q1 = df["purchase_amount"].quantile(0.25)
    Q3 = df["purchase_amount"].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = (
        (df["purchase_amount"] < lower) |
        (df["purchase_amount"] > upper)
    )

    # Generate quality report
    report = {
        "total_records": int(len(df)),
        "duplicates_removed": duplicates_removed,
        "missing_values_after_cleaning": {
            column: int(count)
            for column, count
            in df.isnull().sum().to_dict().items()
        },
        "potential_outliers": int(outliers.sum())
    }

    return df, report
