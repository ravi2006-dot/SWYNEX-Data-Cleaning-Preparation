"""
SWYNEX Task 1: Data Cleaning & Preparation
Dataset: Titanic passenger dataset (public Seaborn data repository)

Run:
    pip install -r requirements.txt
    python main.py
"""

from pathlib import Path
import pandas as pd
import numpy as np
import urllib.request

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
OUTPUT_DIR = ROOT / "outputs"
RAW_FILE = DATA_DIR / "titanic_raw.csv"
CLEAN_FILE = OUTPUT_DIR / "titanic_cleaned.csv"
REPORT_FILE = OUTPUT_DIR / "data_quality_report.txt"

DATA_URL = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"


def download_dataset():
    DATA_DIR.mkdir(exist_ok=True)
    if not RAW_FILE.exists():
        print("Downloading public Titanic dataset...")
        urllib.request.urlretrieve(DATA_URL, RAW_FILE)
    else:
        print("Using existing raw dataset:", RAW_FILE)
    return pd.read_csv(RAW_FILE)


def profile_data(df):
    return {
        "rows": len(df),
        "columns": len(df.columns),
        "missing_by_column": df.isna().sum().to_dict(),
        "duplicate_rows": int(df.duplicated().sum()),
        "data_types": df.dtypes.astype(str).to_dict(),
    }


def clean_data(df):
    cleaned = df.copy()

    # Remove exact duplicate records.
    duplicates_removed = int(cleaned.duplicated().sum())
    cleaned = cleaned.drop_duplicates()

    # Standardize text fields: remove extra spaces and use consistent casing.
    for column in ["sex", "embarked", "class", "who", "embark_town", "alive"]:
        if column in cleaned.columns:
            cleaned[column] = cleaned[column].apply(
                lambda value: value.strip() if isinstance(value, str) else value
            )

    if "sex" in cleaned.columns:
        cleaned["sex"] = cleaned["sex"].str.lower()
    if "embarked" in cleaned.columns:
        cleaned["embarked"] = cleaned["embarked"].str.upper()
    if "embark_town" in cleaned.columns:
        cleaned["embark_town"] = cleaned["embark_town"].str.title()
    if "class" in cleaned.columns:
        cleaned["class"] = cleaned["class"].str.title()
    if "who" in cleaned.columns:
        cleaned["who"] = cleaned["who"].str.lower()
    if "alive" in cleaned.columns:
        cleaned["alive"] = cleaned["alive"].str.lower()

    # Convert numeric columns explicitly; invalid values become missing.
    for column in ["age", "fare"]:
        if column in cleaned.columns:
            cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")

    for column in ["survived", "pclass", "sibsp", "parch"]:
        if column in cleaned.columns:
            cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce").astype("Int64")

    # Fill missing numeric values with the median.
    for column in ["age", "fare"]:
        if column in cleaned.columns and cleaned[column].isna().any():
            cleaned[column] = cleaned[column].fillna(cleaned[column].median())

    # Fill missing categorical values with the most frequent value.
    for column in ["embarked", "embark_town"]:
        if column in cleaned.columns and cleaned[column].isna().any():
            mode_values = cleaned[column].mode(dropna=True)
            if not mode_values.empty:
                cleaned[column] = cleaned[column].fillna(mode_values.iloc[0])

    # 'deck' has a high proportion of missing values in this dataset.
    # Drop it rather than filling a mostly-missing column with guesses.
    if "deck" in cleaned.columns:
        cleaned = cleaned.drop(columns=["deck"])

    # Convert suitable text columns to category dtype.
    for column in ["sex", "embarked", "class", "who", "alive"]:
        if column in cleaned.columns:
            cleaned[column] = cleaned[column].astype("category")

    return cleaned, duplicates_removed


def write_report(before, after, duplicates_removed, cleaned):
    OUTPUT_DIR.mkdir(exist_ok=True)
    lines = [
        "SWYNEX TASK 1 - DATA CLEANING & PREPARATION",
        "Dataset: Titanic passenger dataset",
        f"Source: {DATA_URL}",
        "",
        "BEFORE CLEANING",
        f"Rows: {before['rows']}",
        f"Columns: {before['columns']}",
        f"Exact duplicate rows: {before['duplicate_rows']}",
        "Missing values by column:",
    ]
    lines.extend([f"  {k}: {v}" for k, v in before["missing_by_column"].items()])
    lines += [
        "",
        "CLEANING ACTIONS",
        f"Exact duplicate rows removed: {duplicates_removed}",
        "Text values: trimmed whitespace and standardized casing.",
        "Numeric columns: converted using pandas.to_numeric(errors='coerce').",
        "Missing age and fare: filled with column median.",
        "Missing embarked and embark_town: filled with most frequent value.",
        "Deck column: removed because it contains a high proportion of missing values.",
        "Selected text columns: converted to category dtype.",
        "",
        "AFTER CLEANING",
        f"Rows: {len(cleaned)}",
        f"Columns: {len(cleaned.columns)}",
        f"Remaining exact duplicate rows: {int(cleaned.duplicated().sum())}",
        "Missing values by column:",
    ]
    lines.extend([f"  {k}: {v}" for k, v in cleaned.isna().sum().items()])
    REPORT_FILE.write_text("\n".join(lines), encoding="utf-8")


def main():
    df = download_dataset()
    before = profile_data(df)
    cleaned, duplicates_removed = clean_data(df)
    after = profile_data(cleaned)

    OUTPUT_DIR.mkdir(exist_ok=True)
    cleaned.to_csv(CLEAN_FILE, index=False)
    write_report(before, after, duplicates_removed, cleaned)

    print("\nCleaning completed successfully.")
    print(f"Raw dataset: {RAW_FILE}")
    print(f"Cleaned dataset: {CLEAN_FILE}")
    print(f"Quality report: {REPORT_FILE}")
    print("\nMissing values after cleaning:")
    print(cleaned.isna().sum())
    print("\nDuplicate rows remaining:", cleaned.duplicated().sum())


if __name__ == "__main__":
    main()
