# SWYNEX – Data Cleaning & Preparation

## Project overview
This project cleans the public Titanic passenger dataset using Python and Pandas. It checks missing values, duplicate rows, data types and inconsistent text values, then exports a cleaned CSV file and a text-based data quality report.

## Dataset
- Name: Titanic passenger dataset
- Source: https://github.com/mwaskom/seaborn-data
- Direct CSV: https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv

The script downloads the dataset automatically the first time it runs.

## Technologies
- Python
- Pandas
- NumPy
- Matplotlib (included for optional future visualizations)

## Project structure
```text
SWYNEX-Data-Cleaning-Preparation/
├── data/
│   └── (titanic_raw.csv is downloaded when the script runs)
├── outputs/
│   ├── titanic_cleaned.csv
│   └── data_quality_report.txt
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## How to run (Windows / VS Code)

1. Install Python 3.10 or later.
2. Open this folder in VS Code.
3. Open Terminal → New Terminal.
4. Create a virtual environment:

   ```powershell
   python -m venv venv
   ```

5. Activate it:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run the script without activating the environment:
   `venv\Scripts\python.exe -m pip install -r requirements.txt`
   and then `venv\Scripts\python.exe main.py`.

6. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

7. Run the project:

   ```powershell
   python main.py
   ```

8. Check the generated files in the `outputs` folder.

## Cleaning operations performed

| Data issue | Cleaning method |
|---|---|
| Missing age | Filled using the median age |
| Missing fare | Filled using the median fare |
| Missing embarked / embark_town | Filled using the most frequent value (mode) |
| High missingness in deck | Removed the column instead of guessing values |
| Duplicate records | Detected and removed exact duplicate rows |
| Incorrect numeric types | Converted numeric fields using `pandas.to_numeric` |
| Inconsistent text | Trimmed whitespace and standardized casing |
| Repeated text categories | Converted selected columns to Pandas category dtype |

The script reports the actual number of duplicate rows found. A zero count is a valid result; it is not necessary to invent duplicates.

## Output files
- `outputs/titanic_cleaned.csv` – cleaned dataset for analysis.
- `outputs/data_quality_report.txt` – before/after row counts, missing-value counts, duplicate counts and cleaning actions.

## Notes
The cleaning choices are documented and reproducible. Median and mode imputation are simple baseline strategies; for a real analysis, validate that they are appropriate for the research question before using the data for modelling.
