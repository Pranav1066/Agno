"""Market-related tool functions for agents"""

from data.data_manager import get_data_manager


def get_market_data() -> str:
    """Get current market conditions and economic indicators"""
    data_mgr = get_data_manager()
    conditions = data_mgr.get_market_conditions()
    
    if not conditions:
        return "Market data not available"
    
    # Get recent trend
    recent = data_mgr.scenarios_df.tail(30)
    vix_trend = "Rising" if recent['vix_index'].iloc[-1] > recent['vix_index'].mean() else "Falling"
    
    result = f"""
MARKET CONDITIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Current Regime: {conditions['regime']}
Date: {conditions['date']}

Economic Indicators:
- GDP Growth Rate: {conditions['gdp_growth_rate']}%
- Unemployment Rate: {conditions['unemployment_rate']}%
- Inflation Rate: {conditions['inflation_rate']}%
- Interest Rate: {conditions['interest_rate']}%

Market Volatility:
- VIX Index: {conditions['vix_index']}
- VIX Trend: {vix_trend}
- Volatility Level: {'High' if conditions['vix_index'] > 30 else 'Medium' if conditions['vix_index'] > 20 else 'Low'}

Sentiment:
- Consumer Confidence: {conditions['consumer_confidence']}
- Housing Index: {conditions['housing_index']}
"""
    return result