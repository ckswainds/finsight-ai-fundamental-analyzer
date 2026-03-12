"""Data cleaning and processing module for financial data.

This module provides functionality to clean and process raw financial data
from the raw folder and store cleaned results in the processed folder.
It includes comprehensive logging, error handling, and data validation.
"""

import os
import pandas as pd
from typing import Dict

from config.constants import RAW_DATA_DIR, PROCESSED_DATA_DIR
from config.column_mappings import STATEMENT_TYPES
from config.logging_config import get_logger

logger = get_logger(__name__)


class CleanData:
    """Cleans and processes raw financial data.
    
    This class loads raw financial data from the raw data folder,
    performs comprehensive cleaning operations (transpose, type conversion,
    null handling), and saves cleaned data to the processed folder.
    
    Attributes:
        ticker (str): Stock ticker symbol (e.g., 'AAPL', 'BEL.NS')
        raw_dir (str): Directory path for raw data files
        processed_dir (str): Directory path for processed/cleaned data files
    
    Raises:
        FileNotFoundError: If raw data files are not found
        ValueError: If ticker is empty or invalid
    """

    def __init__(self, ticker: str):
        """Initialize CleanData with a stock ticker.
        
        Args:
            ticker (str): Stock ticker symbol (e.g., 'AAPL', 'BEL.NS')
        
        Raises:
            ValueError: If ticker is empty or whitespace only
        """
        if not ticker or not ticker.strip():
            logger.error("Ticker cannot be empty")
            raise ValueError("Ticker cannot be empty")
        
        self.ticker = ticker.strip().upper()
        self.raw_dir = RAW_DATA_DIR
        self.processed_dir = PROCESSED_DATA_DIR
        
        # Ensure processed directory exists
        try:
            os.makedirs(self.processed_dir, exist_ok=True)
            logger.info(f"Initialized CleanData for ticker: {self.ticker}")
            logger.debug(f"Raw data directory: {self.raw_dir}")
            logger.debug(f"Processed data directory: {self.processed_dir}")
        except OSError as e:
            logger.error(f"Failed to create processed data directory: {e}")
            raise

    # ── Internal helpers ──────────────────────────────────────────────────────

    def _load(self, label: str) -> pd.DataFrame:
        """Load raw CSV data from the raw data folder.
        
        Args:
            label (str): Label/suffix of the financial data type
                        (e.g., 'balance_sheet_annual', 'cashflow_annual')
        
        Returns:
            pd.DataFrame: Raw data loaded from CSV file
        
        Raises:
            FileNotFoundError: If the raw CSV file does not exist
            pd.errors.ParserError: If the CSV file cannot be parsed
        """
        path = os.path.join(self.raw_dir, f"{self.ticker}_{label}.csv")
        
        if not os.path.exists(path):
            logger.error(f"Raw file not found: {path}")
            raise FileNotFoundError(f"Raw file not found: {path}")
        
        try:
            logger.debug(f"Loading raw data from: {path}")
            df = pd.read_csv(path, index_col=0)
            logger.debug(f"Loaded {label} with shape {df.shape}")
            return df
        except (pd.errors.ParserError, ValueError) as e:
            logger.error(f"Error parsing CSV file {path}: {e}")
            raise

    def _clean(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean and transform raw financial data.
        
        Cleaning steps:
        1. Transpose: convert rows (metrics) to columns
        2. Type conversion: ensure all values are numeric
        3. Remove completely empty columns (metrics)
        4. Remove completely empty rows (time periods)
        5. Fill partial NaNs with 0 (missing = no activity)
        6. Standardize index name to 'date'
        
        Args:
            df (pd.DataFrame): Raw financial data DataFrame
        
        Returns:
            pd.DataFrame: Cleaned and normalized financial data
        """
        logger.debug(f"Starting data cleaning. Input shape: {df.shape}")
        
        try:
            # 1. Transpose → rows = metrics, columns = dates/years
            logger.debug("Step 1: Transposing data")
            df = df.T

            # 2. Convert all values to numeric, coerce errors to NaN
            logger.debug("Step 2: Converting values to numeric")
            df = df.apply(pd.to_numeric, errors="coerce")

            # 3. Drop columns (metrics) where ALL values are null
            cols_before = df.shape[1]
            df.dropna(axis=1, how="all", inplace=True)
            cols_dropped = cols_before - df.shape[1]
            logger.debug(f"Step 3: Dropped {cols_dropped} empty metric columns")

            # 4. Drop rows (years) where ALL values are null
            rows_before = df.shape[0]
            df.dropna(axis=0, how="all", inplace=True)
            rows_dropped = rows_before - df.shape[0]
            logger.debug(f"Step 4: Dropped {rows_dropped} empty time period rows")

            # 5. For rows that are partially null → fill remaining NaN with 0
            #    (missing financial entry = no activity / zero)
            nan_count = df.isna().sum().sum()
            df.fillna(0, inplace=True)
            logger.debug(f"Step 5: Filled {nan_count} NaN values with 0")

            # 6. Clean up index name
            df.index.name = "date"
            logger.debug(f"Step 6: Standardized index name to 'date'")
            logger.debug(f"Cleaning complete. Output shape: {df.shape}")

            return df
        except Exception as e:
            logger.error(f"Error during data cleaning: {e}")
            raise

    def _save(self, df: pd.DataFrame, label: str) -> str:
        """Save cleaned DataFrame to processed data folder.
        
        Args:
            df (pd.DataFrame): Cleaned financial data to save
            label (str): Label/suffix of the financial data type
        
        Returns:
            str: Path to the saved CSV file
        
        Raises:
            IOError: If file cannot be written to disk
        """
        path = os.path.join(self.processed_dir, f"{self.ticker}_{label}_cleaned.csv")
        
        try:
            logger.debug(f"Saving cleaned data to: {path}")
            df.to_csv(path)
            logger.info(f"Successfully saved cleaned {label} data: {path}")
            return path
        except IOError as e:
            logger.error(f"Failed to save file {path}: {e}")
            raise

    def _normalize_columns(self, df: pd.DataFrame, label: str) -> pd.DataFrame:
        """Normalize column names to clean, developer-friendly format.
        
        Transforms verbose original column names to snake_case names
        for easier reference in code and analysis. Uses mapping from
        config.column_mappings.
        
        Args:
            df (pd.DataFrame): DataFrame with original column names
            label (str): Label/suffix of the financial data type
                        (e.g., 'balance_sheet_annual', 'cashflow_annual')
        
        Returns:
            pd.DataFrame: DataFrame with normalized column names
        
        Raises:
            KeyError: If original column name not found in mapping
        """
        try:
            logger.debug(f"Normalizing column names for {label}\"")
            
            # Get the appropriate column mapping
            if label not in STATEMENT_TYPES:
                logger.warning(f"No column mapping found for {label}, skipping normalization")
                return df
            
            mapping = STATEMENT_TYPES[label]
            
            # Count columns before normalization
            cols_before = len(df.columns)
            
            # Rename columns using the mapping
            # Only rename columns that exist in the mapping
            rename_dict = {col: clean_name for col, clean_name in mapping.items() 
                          if col in df.columns}
            
            df.rename(columns=rename_dict, inplace=True)
            
            # Log unmapped columns if any exist
            unmapped_cols = [col for col in df.columns if col not in mapping.values()]
            if unmapped_cols:
                logger.debug(f"Unmapped columns (kept original): {unmapped_cols}")
            
            cols_mapped = len(rename_dict)
            logger.info(f"Column normalization complete: {cols_mapped}/{cols_before} columns standardized")
            logger.debug(f"New column names (sample): {list(df.columns[:5])}\"")
            
            return df
        except Exception as e:
            logger.error(f"Error during column normalization: {e}")
            raise

    # ── Public methods ────────────────────────────────────────────────────────

    def clean_balance_sheet(self) -> str:
        """Load, clean, normalize column names, and save balance sheet data.
        
        Returns:
            str: Path to the saved cleaned balance sheet CSV file
        
        Raises:
            FileNotFoundError: If raw balance sheet file not found
        """
        logger.info(f"Processing balance sheet data for {self.ticker}")
        try:
            df = self._load("balance_sheet_annual")
            df = self._clean(df)
            df = self._normalize_columns(df, "balance_sheet_annual")
            return self._save(df, "balance_sheet_annual")
        except Exception as e:
            logger.error(f"Failed to process balance sheet: {e}")
            raise

    def clean_cashflow(self) -> str:
        """Load, clean, normalize column names, and save cashflow data.
        
        Returns:
            str: Path to the saved cleaned cashflow CSV file
        
        Raises:
            FileNotFoundError: If raw cashflow file not found
        """
        logger.info(f"Processing cashflow data for {self.ticker}")
        try:
            df = self._load("cashflow_annual")
            df = self._clean(df)
            df = self._normalize_columns(df, "cashflow_annual")
            return self._save(df, "cashflow_annual")
        except Exception as e:
            logger.error(f"Failed to process cashflow: {e}")
            raise

    def clean_pnl(self) -> str:
        """Load, clean, normalize column names, and save P&L (Income Statement) data.
        
        Returns:
            str: Path to the saved cleaned P&L CSV file
        
        Raises:
            FileNotFoundError: If raw P&L file not found
        """
        logger.info(f"Processing P&L data for {self.ticker}")
        try:
            df = self._load("pnl_annual")
            df = self._clean(df)
            df = self._normalize_columns(df, "pnl_annual")
            return self._save(df, "pnl_annual")
        except Exception as e:
            logger.error(f"Failed to process P&L: {e}")
            raise

    def clean_all(self) -> Dict[str, str]:
        """Load, clean, and save all financial data files.
        
        Processes balance sheet, cashflow, and P&L data sequentially.
        If any operation fails, the exception is logged and re-raised.
        
        Returns:
            Dict[str, str]: Dictionary mapping data types to file paths
                          Keys: 'balance_sheet', 'cashflow', 'pnl'
                          Values: Paths to cleaned CSV files
        
        Raises:
            FileNotFoundError: If any raw data file is not found
            Exception: Any error during cleaning process
        """
        logger.info(f"Starting comprehensive data cleaning for ticker: {self.ticker}")
        results = {}
        
        try:
            results["balance_sheet"] = self.clean_balance_sheet()
            results["cashflow"] = self.clean_cashflow()
            results["pnl"] = self.clean_pnl()
            
            logger.info(f"Successfully completed all cleaning operations for {self.ticker}")
            logger.info(f"Cleaned files saved: {results}")
            return results
        except Exception as e:
            logger.error(f"Error during comprehensive data cleaning for {self.ticker}: {e}")
            raise


if __name__ == "__main__":
    import sys
    
    try:
        ticker = sys.argv[1] if len(sys.argv) > 1 else input("Enter ticker: ")
        logger.info("="*60)
        logger.info(f"Starting data cleaning pipeline for ticker: {ticker}")
        logger.info("="*60)
        
        cd = CleanData(ticker)
        saved = cd.clean_all()
        
        print("\n" + "="*60)
        print("Data Cleaning Complete")
        print("="*60)
        for key, path in saved.items():
            print(f"{key:20s}: {path}")
        print("="*60)
        
        logger.info("Data cleaning pipeline completed successfully")
    except Exception as e:
        logger.error(f"Data cleaning pipeline failed: {e}")
        print(f"\nError: {e}")
        sys.exit(1)