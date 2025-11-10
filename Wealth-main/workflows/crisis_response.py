"""Market crisis response workflow"""

from typing import Dict, Any
from agents import market_monitor, rebalancing_agent, communication_agent


def handle_market_crash() -> Dict[str, Any]:
    """Coordinate multi-agent response to market crash"""
    
    print(f"\n{'='*70}")
    print("🚨 MARKET CRASH RESPONSE WORKFLOW")
    print(f"{'='*70}\n")
    
    # Step 1: Market Assessment
    print("📉 Step 1: Assessing Market Crisis...")
    print("-" * 70)
    
    assessment_prompt = """
Analyze the current market conditions using get_market_data.

Provide:
1. Severity assessment (Minor/Moderate/Severe)
2. Likely duration estimate
3. Historical context and comparison
4. Strategic recommendations for different client types
5. Key risks and opportunities

Be specific and actionable.
"""
    
    market_response = market_monitor.run(assessment_prompt)
    print(f"\n✓ Market Analysis Complete\n")
    
    # Step 2: Rebalancing Strategy
    print("⚖️  Step 2: Identifying Rebalancing Opportunities...")
    print("-" * 70)
    
    rebalance_prompt = f"""
Given this market crash analysis:

{market_response.content}

Develop a rebalancing strategy:
1. Which client types should rebalance now? (based on risk profile and time horizon)
2. What's the strategic opportunity? (buy low on quality assets)
3. Tax-loss harvesting considerations
4. Priority ranking for client outreach

Focus on clients who can benefit from buying low.
"""
    
    rebalance_response = rebalancing_agent.run(rebalance_prompt)
    print(f"\n✓ Rebalancing Strategy Created\n")
    
    # Step 3: Crisis Communications
    print("📢 Step 3: Crafting Client Communications...")
    print("-" * 70)
    
    conservative_prompt = f"""
Write a calming message for CONSERVATIVE clients about the market crash.

Market Situation:
{market_response.content}

Tone: Calm, reassuring, factual
Key Messages:
- Their conservative portfolio is protecting them
- This is temporary volatility
- Stay the course, don't panic
- We're monitoring closely

Length: 3-4 paragraphs
"""
    
    aggressive_prompt = f"""
Write an opportunity-focused message for AGGRESSIVE clients about the market crash.

Market Situation:
{market_response.content}

Rebalancing Strategy:
{rebalance_response.content}

Tone: Calm, opportunistic, actionable
Key Messages:
- Market downturns create opportunities
- We're rebalancing to buy quality assets at discounts
- Long-term perspective remains positive
- Specific actions we're taking

Length: 3-4 paragraphs
"""
    
    conservative_msg = communication_agent.run(conservative_prompt)
    aggressive_msg = communication_agent.run(aggressive_prompt)
    
    print(f"\n✓ Communications Ready\n")
    
    print("="*70)
    print("✅ CRISIS RESPONSE COMPLETE")
    print("="*70)
    
    return {
        'market_analysis': market_response.content,
        'rebalancing_strategy': rebalance_response.content,
        'conservative_message': conservative_msg.content,
        'aggressive_message': aggressive_msg.content
    }