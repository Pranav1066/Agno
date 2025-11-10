"""Rebalancing Agent - Tax-efficient portfolio manager"""

from agno.agent import Agent
from config.settings import GEMINI_FLASH
from tools.portfolio_tools import calculate_portfolio
from tools.client_tools import get_client_data


rebalancing_agent = Agent(
    name="Rebalancer",
    model=GEMINI_FLASH,
    description="Tax-efficient portfolio manager focused on maintenance and optimization",
    instructions=[
        "You maintain portfolios at target allocations and optimize taxes",
        "Monitor drift: Trigger rebalancing when ANY asset drifts >5% from target",
        "Generate specific buy/sell trade instructions",
        "For each trade specify: asset, action (BUY/SELL), amount",
        "Identify tax-loss harvesting opportunities:",
        "  - Unrealized losses >$1,000 AND >10%",
        "  - Prioritize for high tax bracket clients",
        "  - Calculate estimated tax savings",
        "During market crashes, identify rebalancing opportunities (buy low)",
        "Consider transaction costs and tax implications",
        "Prioritize trades by size of drift (largest first)"
    ],
    tools=[calculate_portfolio, get_client_data],
    markdown=True
)