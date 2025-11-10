"""
Configuration settings for WealthWise AI
"""

import os
from dotenv import load_dotenv
from agno.models.google import Gemini

# Load environment variables
load_dotenv()

# API Keys
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in environment variables")

# Gemini Models
GEMINI_FLASH_EXP = Gemini(id="gemini-2.0-flash-exp", api_key=GOOGLE_API_KEY)
GEMINI_FLASH = Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY)
GEMINI_PRO = Gemini(id="gemini-2.5-pro", api_key=GOOGLE_API_KEY)

# Risk Assessment Thresholds
RISK_THRESHOLDS = {
    'conservative_equity_max': 40,
    'moderate_equity_min': 40,
    'moderate_equity_max': 60,
    'aggressive_equity_min': 60,
    'high_loss_aversion': 7,
    'panic_sell_threshold': 30,  # percentage
}

# Rebalancing Thresholds
REBALANCE_THRESHOLDS = {
    'drift_trigger': 5,  # percentage
    'tax_loss_min_amount': 1000,  # dollars
    'tax_loss_min_percentage': 10,  # percentage
    'max_position_size': 15,  # percentage
}

# Portfolio Constraints
PORTFOLIO_CONSTRAINTS = {
    'min_assets': 8,
    'max_assets': 15,
    'min_diversification_score': 60,
    'emergency_fund_months': 6,
}

# Market Regime Thresholds
MARKET_THRESHOLDS = {
    'crash_threshold': 15,  # percentage drawdown
    'high_vix': 30,
    'medium_vix': 20,
    'recession_indicators': {
        'unemployment_spike': 0.5,  # percentage point increase
        'gdp_negative': 0,
        'yield_curve_inversion': True
    }
}

# Data File Paths
DATA_FILES = {
    'clients': r'/home/coder/project/workspace/wealth/client_profiles.csv',
    'assets': r'/home/coder/project/workspace/wealth/asset_metadata.csv',
    'prices': r'/home/coder/project/workspace/wealth/asset_prices_daily.csv',
    'returns': r'/home/coder/project/workspace/wealth/asset_returns_daily.csv',
    'scenarios': r'/home/coder/project/workspace/wealth/economic_scenarios.csv',
    'behaviors': r'/home/coder/project/workspace/wealth/client_behaviors.csv'
}