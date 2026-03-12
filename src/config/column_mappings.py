"""Column name mappings for financial statement data.

This module provides standardized, developer-friendly column name mappings
for all financial statements (Balance Sheet, Cashflow, P&L).

Each statement has a mapping dictionary that transforms verbose, original
column names from Yahoo Finance to clean, snake_case names for easier
reference in data processing and analysis modules.

Usage:
    from config.column_mappings import BALANCE_SHEET_COLUMNS, CASHFLOW_COLUMNS, PNL_COLUMNS
    bs_mapping = BALANCE_SHEET_COLUMNS
    cf_mapping = CASHFLOW_COLUMNS
    pnl_mapping = PNL_COLUMNS
"""

#:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
# BALANCE SHEET COLUMN MAPPINGS
#:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
BALANCE_SHEET_COLUMNS = {
    # Share and Equity Information
    "Treasury Shares Number": "treasury_shares_number",
    "Ordinary Shares Number": "ordinary_shares_number",
    "Share Issued": "share_issued",
    
    # Valuation Metrics
    "Tangible Book Value": "tangible_book_value",
    "Invested Capital": "invested_capital",
    "Working Capital": "working_capital",
    "Net Tangible Assets": "net_tangible_assets",
    
    # Debt and Obligations
    "Total Debt": "total_debt",
    "Capital Lease Obligations": "capital_lease_obligations",
    "Long Term Capital Lease Obligation": "long_term_capital_lease_obligation",
    "Long Term Debt": "long_term_debt",
    "Long Term Debt And Capital Lease Obligation": "long_term_debt_and_capital_lease_obligation",
    "Current Capital Lease Obligation": "current_capital_lease_obligation",
    "Current Debt": "current_debt",
    "Current Debt And Capital Lease Obligation": "current_debt_and_capital_lease_obligation",
    
    # Equity Information
    "Common Stock Equity": "common_stock_equity",
    "Total Capitalization": "total_capitalization",
    "Total Equity Gross Minority Interest": "total_equity_gross_minority_interest",
    "Minority Interest": "minority_interest",
    "Stockholders Equity": "stockholders_equity",
    "Other Equity Interest": "other_equity_interest",
    "Retained Earnings": "retained_earnings",
    "Additional Paid In Capital": "additional_paid_in_capital",
    "Capital Stock": "capital_stock",
    "Common Stock": "common_stock",
    
    # Liabilities
    "Total Liabilities Net Minority Interest": "total_liabilities_net_minority_interest",
    "Total Non Current Liabilities Net Minority Interest": "total_non_current_liabilities_net_minority_interest",
    "Current Liabilities": "current_liabilities",
    
    # Non-Current Liabilities Detail
    "Tradeand Other Payables Non Current": "trade_and_other_payables_non_current",
    "Non Current Deferred Revenue": "non_current_deferred_revenue",
    "Non Current Deferred Taxes Liabilities": "non_current_deferred_taxes_liabilities",
    "Long Term Provisions": "long_term_provisions",
    
    # Current Liabilities Detail
    "Other Current Liabilities": "other_current_liabilities",
    "Current Deferred Taxes Liabilities": "current_deferred_taxes_liabilities",
    "Current Provisions": "current_provisions",
    "Payables": "payables",
    "Other Payable": "other_payable",
    "Dividends Payable": "dividends_payable",
    "Total Tax Payable": "total_tax_payable",
    "Accounts Payable": "accounts_payable",
    
    # Assets
    "Total Assets": "total_assets",
    "Total Non Current Assets": "total_non_current_assets",
    "Current Assets": "current_assets",
    
    # Non-Current Assets Detail
    "Other Non Current Assets": "other_non_current_assets",
    "Non Current Prepaid Assets": "non_current_prepaid_assets",
    "Non Current Deferred Taxes Assets": "non_current_deferred_taxes_assets",
    
    # Investments
    "Investmentin Financial Assets": "investment_in_financial_assets",
    "Available For Sale Securities": "available_for_sale_securities",
    "Financial Assets Designatedas Fair Value Through Profitor Loss Total": "financial_assets_designated_as_fair_value_through_profit_or_loss_total",
    "Long Term Equity Investment": "long_term_equity_investment",
    "Investmentsin Associatesat Cost": "investments_in_associates_at_cost",
    "Investment Properties": "investment_properties",
    
    # Intangible Assets
    "Goodwill And Other Intangible Assets": "goodwill_and_other_intangible_assets",
    "Other Intangible Assets": "other_intangible_assets",
    
    # Property, Plant and Equipment
    "Net PPE": "net_ppe",
    "Accumulated Depreciation": "accumulated_depreciation",
    "Gross PPE": "gross_ppe",
    "Construction In Progress": "construction_in_progress",
    "Other Properties": "other_properties",
    "Machinery Furniture Equipment": "machinery_furniture_equipment",
    "Buildings And Improvements": "buildings_and_improvements",
    "Land And Improvements": "land_and_improvements",
    "Properties": "properties",
    
    # Current Assets Detail
    "Other Current Assets": "other_current_assets",
    "Restricted Cash": "restricted_cash",
    "Prepaid Assets": "prepaid_assets",
    "Inventory": "inventory",
    "Inventories Adjustments Allowances": "inventories_adjustments_allowances",
    "Other Inventories": "other_inventories",
    "Finished Goods": "finished_goods",
    "Work In Process": "work_in_process",
    "Raw Materials": "raw_materials",
    
    # Receivables
    "Other Receivables": "other_receivables",
    "Taxes Receivable": "taxes_receivable",
    "Accounts Receivable": "accounts_receivable",
    
    # Cash
    "Cash Cash Equivalents And Short Term Investments": "cash_cash_equivalents_and_short_term_investments",
    "Other Short Term Investments": "other_short_term_investments",
    "Cash And Cash Equivalents": "cash_and_cash_equivalents",
    "Cash Equivalents": "cash_equivalents",
    "Cash Financial": "cash_financial",
}


#:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
# CASHFLOW STATEMENT COLUMN MAPPINGS
#:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
CASHFLOW_COLUMNS = {
    # Operating Cash Flow Components
    "Operating Cash Flow": "operating_cash_flow",
    "Net Income From Continuing Operations": "net_income_from_continuing_operations",
    "Depreciation": "depreciation",
    "Amortization Cash Flow": "amortization_cash_flow",
    "Depreciation And Amortization": "depreciation_and_amortization",
    "Provisionand Write Offof Assets": "provision_and_write_off_of_assets",
    "Other Non Cash Items": "other_non_cash_items",
    
    # Working Capital Changes
    "Change In Receivables": "change_in_receivables",
    "Change In Inventory": "change_in_inventory",
    "Change In Payable": "change_in_payable",
    "Change In Other Current Assets": "change_in_other_current_assets",
    "Change In Other Current Liabilities": "change_in_other_current_liabilities",
    "Change In Working Capital": "change_in_working_capital",
    
    # Taxes
    "Taxes Refund Paid": "taxes_refund_paid",
    
    # Investing Cash Flow Components
    "Investing Cash Flow": "investing_cash_flow",
    "Purchase Of PPE": "purchase_of_ppe",
    "Sale Of PPE": "sale_of_ppe",
    "Net PPE Purchase And Sale": "net_ppe_purchase_and_sale",
    "Purchase Of Investment": "purchase_of_investment",
    "Net Investment Purchase And Sale": "net_investment_purchase_and_sale",
    "Interest Received Cfi": "interest_received_cfi",
    "Net Other Investing Changes": "net_other_investing_changes",
    
    # Capital Expenditure
    "Capital Expenditure": "capital_expenditure",
    
    # Financing Cash Flow Components
    "Financing Cash Flow": "financing_cash_flow",
    "Net Issuance Payments Of Debt": "net_issuance_payments_of_debt",
    "Net Long Term Debt Issuance": "net_long_term_debt_issuance",
    "Common Stock Dividend Paid": "common_stock_dividend_paid",
    "Cash Dividends Paid": "cash_dividends_paid",
    "Interest Paid Cff": "interest_paid_cff",
    "Net Other Financing Charges": "net_other_financing_charges",
    
    # Cash Position
    "Changes In Cash": "changes_in_cash",
    "Beginning Cash Position": "beginning_cash_position",
    "End Cash Position": "end_cash_position",
    
    # Free Cash Flow
    "Free Cash Flow": "free_cash_flow",
}


#:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
# P&L STATEMENT COLUMN MAPPINGS
#:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
PNL_COLUMNS = {
    # Revenue
    "Operating Revenue": "operating_revenue",
    "Total Revenue": "total_revenue",
    
    # Cost of Revenue
    "Cost Of Revenue": "cost_of_revenue",
    "Reconciled Cost Of Revenue": "reconciled_cost_of_revenue",
    
    # Gross Profit
    "Gross Profit": "gross_profit",
    
    # Operating Expenses
    "Operating Expense": "operating_expense",
    "Depreciation And Amortization In Income Statement": "depreciation_and_amortization_in_income_statement",
    "Depreciation Income Statement": "depreciation_income_statement",
    "Amortization": "amortization",
    "Selling And Marketing Expense": "selling_and_marketing_expense",
    "Selling General And Administration": "selling_general_and_administration",
    "General And Administrative Expense": "general_and_administrative_expense",
    "Rent And Landing Fees": "rent_and_landing_fees",
    "Other Operating Expenses": "other_operating_expenses",
    
    # Operating Income
    "Operating Income": "operating_income",
    
    # Non-Operating Items
    "Net Non Operating Interest Income Expense": "net_non_operating_interest_income_expense",
    "Interest Income Non Operating": "interest_income_non_operating",
    "Interest Expense Non Operating": "interest_expense_non_operating",
    "Interest Paid Cff": "interest_paid_cff",
    "Total Other Finance Cost": "total_other_finance_cost",
    
    # EBIT and Related Metrics
    "EBIT": "ebit",
    "Net Interest Income": "net_interest_income",
    "Interest Expense": "interest_expense",
    "Interest Income": "interest_income",
    
    # Special Items
    "Impairment Of Capital Assets": "impairment_of_capital_assets",
    "Write Off": "write_off",
    "Other Special Charges": "other_special_charges",
    "Special Income Charges": "special_income_charges",
    "Other Non Operating Income Expenses": "other_non_operating_income_expenses",
    "Total Unusual Items": "total_unusual_items",
    "Total Unusual Items Excluding Goodwill": "total_unusual_items_excluding_goodwill",
    "Tax Effect Of Unusual Items": "tax_effect_of_unusual_items",
    
    # Pretax Income
    "Pretax Income": "pretax_income",
    
    # Taxes
    "Tax Provision": "tax_provision",
    "Tax Rate For Calcs": "tax_rate_for_calcs",
    
    # Net Income
    "Net Income": "net_income",
    "Net Income Common Stockholders": "net_income_common_stockholders",
    "Diluted NI Availto Com Stockholders": "diluted_ni_available_to_com_stockholders",
    "Net Income Including Noncontrolling Interests": "net_income_including_noncontrolling_interests",
    "Minority Interests": "minority_interests",
    "Otherunder Preferred Stock Dividend": "other_under_preferred_stock_dividend",
    "Net Income Continuous Operations": "net_income_continuous_operations",
    "Net Income From Continuing And Discontinued Operation": "net_income_from_continuing_and_discontinued_operation",
    "Net Income From Continuing Operation Net Minority Interest": "net_income_from_continuing_operation_net_minority_interest",
    
    # EPS
    "Basic EPS": "basic_eps",
    "Diluted EPS": "diluted_eps",
    "Basic Average Shares": "basic_average_shares",
    "Diluted Average Shares": "diluted_average_shares",
    
    # EBITDA
    "EBITDA": "ebitda",
    "Reconciled Depreciation": "reconciled_depreciation",
    "Normalized EBITDA": "normalized_ebitda",
    "Normalized Income": "normalized_income",
    
    # Expense Summary
    "Total Expenses": "total_expenses",
    "Rent Expense Supplemental": "rent_expense_supplemental",
}


#:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
# MAPPING LOOKUP DICTIONARIES (organized by statement type)
#:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

def get_column_mapping(statement_type: str) -> dict:
    """
    Get column mapping dictionary for a specific financial statement type.
    
    Args:
        statement_type (str): One of 'balance_sheet', 'cashflow', or 'pnl'
    
    Returns:
        dict: Column mapping dictionary (original_name -> clean_name)
    
    Raises:
        ValueError: If statement_type is not recognized
    """
    mapping_dict = {
        "balance_sheet": BALANCE_SHEET_COLUMNS,
        "cashflow": CASHFLOW_COLUMNS,
        "pnl": PNL_COLUMNS,
    }
    
    if statement_type not in mapping_dict:
        raise ValueError(
            f"Unknown statement type: {statement_type}. "
            f"Must be one of {list(mapping_dict.keys())}"
        )
    
    return mapping_dict[statement_type]


# Statement type to column mapping suffix mapping
STATEMENT_TYPES = {
    "balance_sheet_annual": BALANCE_SHEET_COLUMNS,
    "cashflow_annual": CASHFLOW_COLUMNS,
    "pnl_annual": PNL_COLUMNS,
}
