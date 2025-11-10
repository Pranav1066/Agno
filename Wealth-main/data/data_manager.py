"""
Centralized data management for WealthWise AI
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Optional
from datetime import datetime
from config.settings import DATA_FILES


class DataManager:
    """Centralized data management for all agents"""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DataManager, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
            
        self.clients_df = None
        self.assets_df = None
        self.prices_df = None
        self.returns_df = None
        self.scenarios_df = None
        self.behaviors_df = None
        self._loaded = False
        self._initialized = True
    
    def load_all_data(self) -> bool:
        """Load all CSV files"""
        try:
            self.clients_df = pd.read_csv(DATA_FILES['clients'])
            self.assets_df = pd.read_csv(DATA_FILES['assets'])
            self.prices_df = pd.read_csv(DATA_FILES['prices'], index_col=0, parse_dates=True)
            self.returns_df = pd.read_csv(DATA_FILES['returns'], index_col=0, parse_dates=True)
            self.scenarios_df = pd.read_csv(DATA_FILES['scenarios'], parse_dates=['date'])
            self.behaviors_df = pd.read_csv(DATA_FILES['behaviors'], parse_dates=['date'])
            self._loaded = True
            print("✓ All data loaded successfully")
            return True
        except Exception as e:
            print(f"Error loading data: {str(e)}")
            return False
    
    def get_client(self, client_id: str) -> Dict:
        """Get client profile"""
        client = self.clients_df[self.clients_df['client_id'] == client_id]
        if len(client) > 0:
            return client.iloc[0].to_dict()
        return {}
    
    def get_client_behaviors(self, client_id: str) -> pd.DataFrame:
        """Get client behavioral history"""
        return self.behaviors_df[self.behaviors_df['client_id'] == client_id]
    
    def get_market_conditions(self, date: Optional[datetime] = None) -> Dict:
        """Get current market conditions"""
        if date is None:
            return self.scenarios_df.iloc[-1].to_dict()
        filtered = self.scenarios_df[self.scenarios_df['date'] <= date]
        if len(filtered) > 0:
            return filtered.iloc[-1].to_dict()
        return {}
    
    def get_assets_by_type(self, asset_type: str, limit: int = 10) -> List[str]:
        """Get asset IDs by type"""
        assets = self.assets_df[self.assets_df['asset_type'] == asset_type]
        return assets.head(limit)['asset_id'].tolist()
    
    def get_asset_info(self, asset_id: str) -> Dict:
        """Get asset information"""
        asset = self.assets_df[self.assets_df['asset_id'] == asset_id]
        if len(asset) > 0:
            return asset.iloc[0].to_dict()
        return {}
    
    def get_asset_returns(self, asset_ids: List[str], days: int = 252) -> pd.DataFrame:
        """Get historical returns for assets"""
        available_assets = [a for a in asset_ids if a in self.returns_df.columns]
        if available_assets:
            return self.returns_df[available_assets].tail(days)
        return pd.DataFrame()
    
    def calculate_portfolio_metrics(self, allocation: Dict[str, float]) -> Dict:
        """Calculate portfolio metrics"""
        asset_ids = list(allocation.keys())
        weights = np.array(list(allocation.values())) / 100
        
        returns = self.get_asset_returns(asset_ids, 252)
        if returns.empty:
            return {'error': 'No return data available'}
        
        expected_returns = returns.mean() * 252
        cov_matrix = returns.cov() * 252
        
        portfolio_return = np.dot(weights, expected_returns.values)
        portfolio_vol = np.sqrt(weights @ cov_matrix.values @ weights.T)
        sharpe_ratio = portfolio_return / portfolio_vol if portfolio_vol > 0 else 0
        
        return {
            'expected_annual_return': round(portfolio_return * 100, 2),
            'annual_volatility': round(portfolio_vol * 100, 2),
            'sharpe_ratio': round(sharpe_ratio, 3)
        }


# Singleton instance
_data_manager_instance = None


def get_data_manager() -> DataManager:
    """Get the singleton DataManager instance"""
    global _data_manager_instance
    if _data_manager_instance is None:
        _data_manager_instance = DataManager()
    return _data_manager_instance