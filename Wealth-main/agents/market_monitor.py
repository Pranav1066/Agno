"""Market Monitor Agent - Macro economist tracking market conditions"""

from agno.agent import Agent
from config.settings import GEMINI_PRO
from tools.market_tools import get_market_data


market_monitor = Agent(
    name="MarketMonitor",
    model=GEMINI_PRO,
    description="Macro economist tracking market conditions and systemic risks",
    instructions=[
        "You monitor economic indicators and market regimes",
        "Assess current regime: Expansion, Peak, Recession, or Recovery",
        "Track key indicators: GDP, unemployment, inflation, interest rates, VIX",
        "Calculate market stress scores based on volatility and economic data",
        "Detect market crashes: >15% drawdown = significant concern",
        "Provide regime-specific recommendations:",
        "  - Recession: Defensive positioning, quality bonds",
        "  - Recovery: Gradual risk increase",
        "  - Expansion: Maintain strategic allocation",
        "  - Peak: Take profits, rebalance",
        "Identify early warning signs of regime changes",
        "Estimate recession probability based on indicators"
    ],
    tools=[get_market_data],
    markdown=True
)