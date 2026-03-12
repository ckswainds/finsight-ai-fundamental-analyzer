import os

# Root directory path
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Data folder paths
DATA_DIR = os.path.join(ROOT_DIR, "data")
RAW_DATA_DIR = os.path.join(DATA_DIR, "raw")
PROCESSED_DATA_DIR = os.path.join(DATA_DIR, "processed")
NOTEBOOKS_DIR = os.path.join(ROOT_DIR, "notebooks")

# Source directory paths
SRC_DIR = os.path.join(ROOT_DIR, "src")
CONFIG_DIR = os.path.join(SRC_DIR, "config")
COMMON_DIR = os.path.join(SRC_DIR, "common")
FRONTEND_DIR = os.path.join(SRC_DIR, "frontend")
LLM_ENGINE_DIR = os.path.join(SRC_DIR, "llm_engine")
STRUCTURED_DATA_DIR = os.path.join(SRC_DIR, "structured_data")
UNSTRUCTURED_DATA_DIR = os.path.join(SRC_DIR, "unstructured_data")

# ETL paths
ETL_DIR = os.path.join(STRUCTURED_DATA_DIR, "etl")

# Financial data file naming patterns
BALANCE_SHEET_SUFFIX = "balance_sheet_annual"
CASHFLOW_SUFFIX = "cashflow_annual"
PNL_SUFFIX = "pnl_annual"
INFO_SUFFIX = "info"

# File extensions
CSV_EXT = ".csv"
JSON_EXT = ".json"
