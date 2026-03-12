"""
ETL module for fetching and storing financial data from Yahoo Finance.

This module provides functionality to fetch financial data for a given stock ticker,
including balance sheet, cashflow, P&L statements, and company information.
"""

import yfinance as yf
import os
import json
from config.constants import RAW_DATA_DIR
from config.logging_config import get_logger

logger = get_logger(__name__)


class GetData:
    """
    Fetches and stores financial data for a given stock ticker.
    
    Attributes:
        ticker (str): Stock ticker symbol (e.g., 'AAPL')
        stock: yfinance Ticker object
        data_dir (str): Directory path where data files are stored
    """

    def __init__(self, ticker: str):
        """
        Initialize GetData with a stock ticker.
        
        Args:
            ticker (str): Stock ticker symbol
            
        Raises:
            ValueError: If ticker is empty or invalid
        """
        self.ticker = ticker.strip().upper()
        self.stock = yf.Ticker(self.ticker)
        self.data_dir = RAW_DATA_DIR
        os.makedirs(self.data_dir, exist_ok=True)
        logger.info(f"Initialized GetData for ticker: {self.ticker}")

    def _save_csv(self, df, label: str):
        """
        Save dataframe as CSV file.
        
        Args:
            df: Pandas DataFrame to save
            label (str): Label for the file name
            
        Returns:
            str: Path to saved CSV file
        """
        path = os.path.join(self.data_dir, f"{self.ticker}_{label}.csv")
        df.to_csv(path)
        logger.debug(f"Saved CSV file: {path}")
        return path

    def _save_json(self, data: dict, label: str):
        """
        Save dictionary as JSON file.
        
        Args:
            data (dict): Dictionary to save
            label (str): Label for the file name
            
        Returns:
            str: Path to saved JSON file
        """
        path = os.path.join(self.data_dir, f"{self.ticker}_{label}.json")
        with open(path, "w") as f:
            json.dump(data, f, indent=2, default=str)
        logger.debug(f"Saved JSON file: {path}")
        return path

    def fetch_balance_sheet(self):
        """
        Fetch and save annual balance sheet data.
        
        Returns:
            str: Path to saved balance sheet CSV file
            
        Raises:
            ValueError: If no balance sheet data found for ticker
        """
        logger.info(f"Fetching balance sheet for {self.ticker}")
        df = self.stock.balance_sheet
        if df.empty:
            logger.error(f"No balance sheet data found for {self.ticker}")
            raise ValueError(f"No balance sheet data found for {self.ticker}")
        return self._save_csv(df, "balance_sheet_annual")

    def fetch_cashflow(self):
        """
        Fetch and save annual cashflow data.
        
        Returns:
            str: Path to saved cashflow CSV file
            
        Raises:
            ValueError: If no cashflow data found for ticker
        """
        logger.info(f"Fetching cashflow for {self.ticker}")
        df = self.stock.cashflow
        if df.empty:
            logger.error(f"No cashflow data found for {self.ticker}")
            raise ValueError(f"No cashflow data found for {self.ticker}")
        return self._save_csv(df, "cashflow_annual")

    def fetch_pnl(self):
        """
        Fetch and save annual P&L (Income Statement) data.
        
        Returns:
            str: Path to saved P&L CSV file
            
        Raises:
            ValueError: If no P&L data found for ticker
        """
        logger.info(f"Fetching P&L for {self.ticker}")
        df = self.stock.income_stmt
        if df.empty:
            logger.error(f"No P&L data found for {self.ticker}")
            raise ValueError(f"No P&L data found for {self.ticker}")
        return self._save_csv(df, "pnl_annual")

    def fetch_info(self):
        """
        Fetch and save company information.
        
        Returns:
            str: Path to saved info JSON file
            
        Raises:
            ValueError: If no company info found for ticker
        """
        logger.info(f"Fetching company info for {self.ticker}")
        info = self.stock.info
        if not info:
            logger.error(f"No company info found for {self.ticker}")
            raise ValueError(f"No company info found for {self.ticker}")
        return self._save_json(info, "info")

    def fetch_all(self):
        """
        Fetch and save all financial data (balance sheet, cashflow, P&L, and info).
        
        Returns:
            dict: Dictionary with keys as data types and values as file paths
        """
        logger.info(f"Fetching all financial data for {self.ticker}")
        results = {}
        results["balance_sheet"] = self.fetch_balance_sheet()
        results["cashflow"]      = self.fetch_cashflow()
        results["pnl"]           = self.fetch_pnl()
        results["info"]          = self.fetch_info()
        logger.info(f"Successfully fetched and saved all data for {self.ticker}")
        return results


if __name__ == "__main__":
    import sys
    ticker = sys.argv[1] if len(sys.argv) > 1 else input("Enter ticker: ")
    try:
        logger.info(f"Starting data fetch for ticker: {ticker}")
        gd = GetData(ticker)
        saved = gd.fetch_all()
        for key, path in saved.items():
            print(f"{key}: {path}")
        logger.info(f"Data fetch completed successfully for {ticker}")
    except Exception as e:
        logger.error(f"Error fetching data for {ticker}: {str(e)}")
        raise