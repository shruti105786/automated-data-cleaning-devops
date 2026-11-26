

import os
import json
import logging
from pathlib import Path

import pandas as pd
import boto3

from src.cleaner import clean_data

BASE_DIR = Path(__file__).resolve().parent

RAW_FILE = BASE_DIR / "data" / "raw" / "sales.csv"
OUTPUT_DIR = BASE_DIR / "data" / "cleaned"
REPORT_DIR = BASE_DIR / "reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_pipeline():
    logging.info("Pipeline started")

    df = pd.read_csv(RAW_FILE)
    logging.info("Raw dataset loaded")

    cleaned_df, report = clean_data(df)

    output_file = OUTPUT_DIR / "cleaned_sales.csv"
    cleaned_df.to_csv(output_file, index=False)

    report_file = REPORT_DIR / "quality_report.json"

    with open(report_file, "w") as file:
        json.dump(report, file, indent=4)

    logging.info("Data cleaning completed")

    bucket_name = os.getenv("S3_BUCKET")

    if bucket_name:
        s3 = boto3.client("s3")
        s3.upload_file(
            str(output_file),
            bucket_name,
            "cleaned/cleaned_sales.csv"
        )
        s3.upload_file(
            str(report_file),
            bucket_name,
            "reports/quality_report.json"
        )
        logging.info("Files uploaded to S3")
    else:
        logging.info("S3 upload skipped: S3_BUCKET not configured")

    print("Pipeline completed successfully!")


if __name__ == "__main__":
    run_pipeline()
