"""
Column Schema for Financial Statements

This schema file documents all available columns in cleaned financial statement
CSV files. It provides:
- Original column names (from Yahoo Finance)
- Normalized column names (developer-friendly)
- Data types
- Brief descriptions

Generated: 2026-03-12
For ticker: BEL.NS (All Statements)
"""

import json
from datetime import datetime

# Balance Sheet Column Schema
BALANCE_SHEET_SCHEMA = {
    "metadata": {
        "statement_type": "balance_sheet",
        "total_columns": 80,
        "file_suffix": "balance_sheet_annual",
        "description": "Balance Sheet - Assets, Liabilities, and Equity"
    },
    "columns": {
        # Share and Equity Information
        "treasury_shares_number": {
            "original_name": "Treasury Shares Number",
            "data_type": "float64",
            "category": "Share Information",
            "description": "Number of treasury shares held"
        },
        "ordinary_shares_number": {
            "original_name": "Ordinary Shares Number",
            "data_type": "float64",
            "category": "Share Information",
            "description": "Number of ordinary shares outstanding"
        },
        "share_issued": {
            "original_name": "Share Issued",
            "data_type": "float64",
            "category": "Share Information",
            "description": "Total shares issued"
        },
        # Valuation Metrics
        "tangible_book_value": {
            "original_name": "Tangible Book Value",
            "data_type": "float64",
            "category": "Valuation",
            "description": "Book value excluding intangible assets"
        },
        "invested_capital": {
            "original_name": "Invested Capital",
            "data_type": "float64",
            "category": "Valuation",
            "description": "Total capital invested in the company"
        },
        "working_capital": {
            "original_name": "Working Capital",
            "data_type": "float64",
            "category": "Valuation",
            "description": "Current assets minus current liabilities"
        },
        "net_tangible_assets": {
            "original_name": "Net Tangible Assets",
            "data_type": "float64",
            "category": "Valuation",
            "description": "Total assets excluding intangible assets"
        },
        # Debt and Obligations
        "total_debt": {
            "original_name": "Total Debt",
            "data_type": "float64",
            "category": "Debt",
            "description": "Total outstanding debt"
        },
        "capital_lease_obligations": {
            "original_name": "Capital Lease Obligations",
            "data_type": "float64",
            "category": "Debt",
            "description": "Obligations from capital leases"
        },
        "long_term_debt": {
            "original_name": "Long Term Debt",
            "data_type": "float64",
            "category": "Debt",
            "description": "Long-term debt obligations"
        },
        "current_debt": {
            "original_name": "Current Debt",
            "data_type": "float64",
            "category": "Debt",
            "description": "Debt due within one year"
        },
        # [Add remaining columns as needed...]
    }
}

# Cashflow Statement Column Schema
CASHFLOW_SCHEMA = {
    "metadata": {
        "statement_type": "cashflow",
        "total_columns": 35,
        "file_suffix": "cashflow_annual",
        "description": "Cash Flow Statement - Operating, Investing, Financing Activities"
    },
    "columns": {
        "operating_cash_flow": {
            "original_name": "Operating Cash Flow",
            "data_type": "float64",
            "category": "Operating",
            "description": "Cash generated from operating activities"
        },
        "net_income_from_continuing_operations": {
            "original_name": "Net Income From Continuing Operations",
            "data_type": "float64",
            "category": "Operating",
            "description": "Net income from continuing business operations"
        },
        "depreciation": {
            "original_name": "Depreciation",
            "data_type": "float64",
            "category": "Operating",
            "description": "Non-cash depreciation expense"
        },
        "depreciation_and_amortization": {
            "original_name": "Depreciation And Amortization",
            "data_type": "float64",
            "category": "Operating",
            "description": "Total depreciation and amortization expenses"
        },
        # Working Capital Changes
        "change_in_receivables": {
            "original_name": "Change In Receivables",
            "data_type": "float64",
            "category": "Working Capital",
            "description": "Change in accounts receivable"
        },
        "change_in_inventory": {
            "original_name": "Change In Inventory",
            "data_type": "float64",
            "category": "Working Capital",
            "description": "Change in inventory levels"
        },
        "change_in_payable": {
            "original_name": "Change In Payable",
            "data_type": "float64",
            "category": "Working Capital",
            "description": "Change in accounts payable"
        },
        # Investing Activities
        "investing_cash_flow": {
            "original_name": "Investing Cash Flow",
            "data_type": "float64",
            "category": "Investing",
            "description": "Cash used in investing activities"
        },
        "capital_expenditure": {
            "original_name": "Capital Expenditure",
            "data_type": "float64",
            "category": "Investing",
            "description": "Capital spending on assets"
        },
        "purchase_of_ppe": {
            "original_name": "Purchase Of PPE",
            "data_type": "float64",
            "category": "Investing",
            "description": "Purchases of property, plant, and equipment"
        },
        # Financing Activities
        "financing_cash_flow": {
            "original_name": "Financing Cash Flow",
            "data_type": "float64",
            "category": "Financing",
            "description": "Cash from financing activities"
        },
        "cash_dividends_paid": {
            "original_name": "Cash Dividends Paid",
            "data_type": "float64",
            "category": "Financing",
            "description": "Dividends paid to shareholders"
        },
        # Cash Position
        "free_cash_flow": {
            "original_name": "Free Cash Flow",
            "data_type": "float64",
            "category": "Summary",
            "description": "Operating cash flow minus capital expenditures"
        },
        "changes_in_cash": {
            "original_name": "Changes In Cash",
            "data_type": "float64",
            "category": "Summary",
            "description": "Net change in cash during the period"
        },
        # [Add remaining columns as needed...]
    }
}

# P&L Statement Column Schema
PNL_SCHEMA = {
    "metadata": {
        "statement_type": "pnl",
        "total_columns": 53,
        "file_suffix": "pnl_annual",
        "description": "Income Statement (Profit & Loss) - Revenue, Expenses, Net Income"
    },
    "columns": {
        "operating_revenue": {
            "original_name": "Operating Revenue",
            "data_type": "float64",
            "category": "Revenue",
            "description": "Revenue from core operations"
        },
        "total_revenue": {
            "original_name": "Total Revenue",
            "data_type": "float64",
            "category": "Revenue",
            "description": "Total revenue from all sources"
        },
        "cost_of_revenue": {
            "original_name": "Cost Of Revenue",
            "data_type": "float64",
            "category": "Cost",
            "description": "Direct cost of generating revenue"
        },
        "gross_profit": {
            "original_name": "Gross Profit",
            "data_type": "float64",
            "category": "Profit",
            "description": "Revenue minus cost of revenue"
        },
        # Operating Expenses
        "operating_expense": {
            "original_name": "Operating Expense",
            "data_type": "float64",
            "category": "Expenses",
            "description": "Total operating expenses"
        },
        "selling_general_and_administration": {
            "original_name": "Selling General And Administration",
            "data_type": "float64",
            "category": "Expenses",
            "description": "SG&A expenses"
        },
        "depreciation_and_amortization_in_income_statement": {
            "original_name": "Depreciation And Amortization In Income Statement",
            "data_type": "float64",
            "category": "Expenses",
            "description": "Depreciation and amortization expenses"
        },
        # Operating Income
        "operating_income": {
            "original_name": "Operating Income",
            "data_type": "float64",
            "category": "Profit",
            "description": "Income from operations (EBIT)"
        },
        # Interest and Finance
        "interest_expense": {
            "original_name": "Interest Expense",
            "data_type": "float64",
            "category": "Finance",
            "description": "Interest expenses on debt"
        },
        "interest_income": {
            "original_name": "Interest Income",
            "data_type": "float64",
            "category": "Finance",
            "description": "Interest income from investments"
        },
        "net_interest_income": {
            "original_name": "Net Interest Income",
            "data_type": "float64",
            "category": "Finance",
            "description": "Interest income minus interest expense"
        },
        # EBITDA and Metrics
        "ebitda": {
            "original_name": "EBITDA",
            "data_type": "float64",
            "category": "Metrics",
            "description": "Earnings before interest, tax, depreciation, amortization"
        },
        "ebit": {
            "original_name": "EBIT",
            "data_type": "float64",
            "category": "Metrics",
            "description": "Earnings before interest and taxes"
        },
        # Income
        "pretax_income": {
            "original_name": "Pretax Income",
            "data_type": "float64",
            "category": "Income",
            "description": "Income before tax provision"
        },
        "tax_provision": {
            "original_name": "Tax Provision",
            "data_type": "float64",
            "category": "Tax",
            "description": "Income tax expense"
        },
        "net_income": {
            "original_name": "Net Income",
            "data_type": "float64",
            "category": "Income",
            "description": "Bottom line net income/profit"
        },
        # EPS
        "basic_eps": {
            "original_name": "Basic EPS",
            "data_type": "float64",
            "category": "Metrics",
            "description": "Basic earnings per share"
        },
        "diluted_eps": {
            "original_name": "Diluted EPS",
            "data_type": "float64",
            "category": "Metrics",
            "description": "Diluted earnings per share"
        },
        # [Add remaining columns as needed...]
    }
}

# Master Schema Dictionary
FINANCIAL_STATEMENTS_SCHEMA = {
    "balance_sheet": BALANCE_SHEET_SCHEMA,
    "cashflow": CASHFLOW_SCHEMA,
    "pnl": PNL_SCHEMA,
    "generated_at": datetime.now().isoformat(),
    "documentation": "For production use - reference column names for data analysis and reporting"
}


def get_schema_for_statement(statement_type: str) -> dict:
    """
    Get the complete schema for a specific financial statement.
    
    Args:
        statement_type (str): One of 'balance_sheet', 'cashflow', 'pnl'
    
    Returns:
        dict: Schema dictionary for the statement type
    
    Raises:
        ValueError: If statement_type is not recognized
    """
    if statement_type not in FINANCIAL_STATEMENTS_SCHEMA or statement_type == "generated_at":
        raise ValueError(f"Unknown statement type: {statement_type}")
    return FINANCIAL_STATEMENTS_SCHEMA[statement_type]


def get_column_description(statement_type: str, column_name: str) -> str:
    """
    Get description for a specific column.
    
    Args:
        statement_type (str): Statement type
        column_name (str): Normalized column name
    
    Returns:
        str: Column description
    """
    schema = get_schema_for_statement(statement_type)
    if column_name in schema["columns"]:
        return schema["columns"][column_name].get("description", "No description available")
    return f"Column not found: {column_name}"


def export_schema_to_json(filepath: str):
    """
    Export complete schema to JSON file for external tools/documentation.
    
    Args:
        filepath (str): Path to save JSON schema file
    """
    with open(filepath, 'w') as f:
        json.dump(FINANCIAL_STATEMENTS_SCHEMA, f, indent=2, default=str)
