"""Client-related tool functions for agents"""

from data.data_manager import get_data_manager


def get_client_data(client_id: str) -> str:
    """Get complete client profile and behavior data"""
    data_mgr = get_data_manager()
    client = data_mgr.get_client(client_id)
    
    if not client:
        return f"Client {client_id} not found"
    
    behaviors = data_mgr.get_client_behaviors(client_id)
    
    # Calculate behavioral metrics
    recession_behaviors = behaviors[behaviors['regime'] == 'Recession']
    panic_sell_rate = 0
    if len(recession_behaviors) > 0:
        panic_sell_rate = (recession_behaviors['action'] == 'Sell').sum() / len(recession_behaviors) * 100
    
    result = f"""
CLIENT PROFILE: {client_id}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Demographics:
- Age: {client['age']} years
- Occupation: {client['occupation']}
- Married: {client['married']}
- Dependents: {client['num_dependents']}

Financial Status:
- Annual Income: ${client['annual_income']:,.2f}
- Portfolio Value: ${client['portfolio_value']:,.2f}
- Tax Bracket: {client['tax_bracket']}
- Years to Retirement: {client['years_to_retirement']}

Risk Profile:
- Self-Reported Risk Profile: {client['risk_profile']}
- Loss Aversion Score: {client['loss_aversion_score']}/10
- Years Investing: {client['years_investing']}

Goals & Constraints:
- Investment Goal: {client['investment_goal']}
- Liquidity Needs: {client['liquidity_needs']}
- Has Financial Advisor: {client['has_advisor']}

Behavioral History:
- Total Observations: {len(behaviors)}
- Panic Sell Rate (Recessions): {panic_sell_rate:.1f}%
- Avg Decision Time: {behaviors['time_to_decision_hours'].mean():.1f} hours
"""
    return result