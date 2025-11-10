"""Portfolio-related tool functions for agents"""

from typing import Dict
from data.data_manager import get_data_manager


def get_available_assets() -> str:
    """Get list of available assets by type"""
    data_mgr = get_data_manager()
    
    if data_mgr.assets_df is None:
        return "Asset data not loaded"
    
    result = "AVAILABLE ASSETS\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
    
    for asset_type in data_mgr.assets_df['asset_type'].unique():
        assets = data_mgr.assets_df[data_mgr.assets_df['asset_type'] == asset_type]
        result += f"\n{asset_type} ({len(assets)} assets):\n"
        
        for _, asset in assets.head(5).iterrows():
            result += f"  - {asset['asset_id']}: {asset['asset_name']}\n"
            result += f"    Expected Return: {asset['expected_annual_return']*100:.2f}%, "
            result += f"Volatility: {asset['annual_volatility']*100:.2f}%\n"
    
    return result


def calculate_portfolio(allocation_dict: Dict[str, float]) -> str:
    """Calculate portfolio metrics given an allocation"""
    data_mgr = get_data_manager()
    metrics = data_mgr.calculate_portfolio_metrics(allocation_dict)
    
    if 'error' in metrics:
        return metrics['error']
    
    # Calculate diversification
    weights = list(allocation_dict.values())
    hhi = sum([(w/100)**2 for w in weights])
    diversification = (1 - hhi) * 100
    
    result = f"""
PORTFOLIO METRICS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Allocation:
"""
    for asset, weight in allocation_dict.items():
        result += f"  {asset}: {weight:.1f}%\n"
    
    result += f"""
Performance Metrics:
- Expected Annual Return: {metrics['expected_annual_return']}%
- Annual Volatility: {metrics['annual_volatility']}%
- Sharpe Ratio: {metrics['sharpe_ratio']}
- Diversification Score: {diversification:.1f}/100

Risk/Return Profile:
- Good Year Estimate: +{metrics['expected_annual_return'] + metrics['annual_volatility']/2:.1f}%
- Bad Year Estimate: -{metrics['annual_volatility'] - metrics['expected_annual_return']:.1f}%
"""
    return result