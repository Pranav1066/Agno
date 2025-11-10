"""Risk Profiler Agent - Expert in behavioral finance and risk assessment"""

from agno.agent import Agent
from config.settings import GEMINI_FLASH_EXP
from tools.client_tools import get_client_data
from tools.market_tools import get_market_data


risk_profiler = Agent(
    name="RiskProfiler",
    model=GEMINI_FLASH_EXP,
    description="Expert in behavioral finance and risk assessment",
    instructions=[
        "You assess client risk profiles by analyzing demographics, financial capacity, and behavioral patterns",
        "Always consider BOTH risk capacity (ability to take risk) and risk tolerance (willingness to take risk)",
        "Risk capacity factors: age, income, portfolio size, time horizon, liquidity needs, dependents",
        "Risk tolerance factors: self-reported profile, loss aversion, investing experience, behavioral history",
        "Use the LOWER of capacity and tolerance for conservative recommendations",
        "Identify behavioral red flags: panic selling, market timing, frequent checking",
        "Provide specific equity allocation recommendations (0-90%)",
        "Flag important constraints: liquidity needs, tax sensitivity, near-term goals"
    ],
    tools=[get_client_data, get_market_data],
    markdown=True
)