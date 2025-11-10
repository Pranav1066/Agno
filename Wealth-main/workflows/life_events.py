"""Life event adaptation workflow"""

from typing import Dict, Any
from agents import risk_profiler, portfolio_builder, rebalancing_agent, communication_agent


def handle_life_event(client_id: str, event: str) -> Dict[str, Any]:
    """Adapt portfolio after major life event"""
    
    print(f"\n{'='*70}")
    print(f"🔄 LIFE EVENT WORKFLOW: {event.upper()} - CLIENT {client_id}")
    print(f"{'='*70}\n")
    
    # Step 1: Reassess Risk
    print("🔍 Step 1: Reassessing Risk Profile...")
    print("-" * 70)
    
    reassess_prompt = f"""
Client {client_id} has experienced a life event: {event}

Use get_client_data to see their current profile.

Reassess and provide:
1. How this event changes their Risk Capacity
2. How this event changes their Risk Tolerance
3. New liquidity needs assessment
4. Adjusted time horizon
5. NEW recommended equity allocation

Common impacts:
- job_loss: Lower capacity, higher liquidity needs
- inheritance: Higher capacity, reassess goals
- marriage: Review joint goals, may lower tolerance
- child_birth: Lower capacity, higher liquidity needs, education planning

Be specific about the adjustments needed.
"""
    
    risk_update = risk_profiler.run(reassess_prompt)
    print(f"\n✓ Risk Profile Updated\n")
    
    # Step 2: Portfolio Adjustment
    print("🔧 Step 2: Adjusting Portfolio Allocation...")
    print("-" * 70)
    
    adjustment_prompt = f"""
Modify the portfolio for client {client_id} based on this life event impact:

{risk_update.content}

Life Event: {event}

Provide:
1. NEW target allocation (specific percentages)
2. What changes from their current allocation
3. Rationale for each major change
4. Timeline for implementing changes (immediate vs gradual)
5. Tax considerations

Use get_available_assets and calculate_portfolio as needed.
"""
    
    portfolio_adjustment = portfolio_builder.run(adjustment_prompt)
    print(f"\n✓ Portfolio Adjusted\n")
    
    # Step 3: Rebalancing Trades
    print("📋 Step 3: Creating Trade Instructions...")
    print("-" * 70)
    
    trades_prompt = f"""
Create specific rebalancing trades for the portfolio changes:

{portfolio_adjustment.content}

Use get_client_data to check their tax bracket.

Provide:
1. Specific BUY/SELL instructions
2. Order of execution (prioritize by size of change)
3. Tax optimization strategies
4. Any tax-loss harvesting opportunities
5. Estimated timeline

Be precise with trade details.
"""
    
    trades_response = rebalancing_agent.run(trades_prompt)
    print(f"\n✓ Trade Plan Created\n")
    
    # Step 4: Empathetic Explanation
    print("💬 Step 4: Explaining Changes to Client...")
    print("-" * 70)
    
    explanation_prompt = f"""
Explain these portfolio changes empathetically to client {client_id}.

Life Event: {event}

Why Changes Are Needed:
{risk_update.content}

What We're Changing:
{portfolio_adjustment.content}

Tone: Empathetic, supportive, clear, professional
Focus: How these changes PROTECT and SUPPORT them during this life transition

Structure:
1. Acknowledge the life event
2. Explain why adjustments are needed
3. Detail what's changing and why
4. Reassure about long-term plan
5. Next steps

Length: 4-5 paragraphs
"""
    
    client_message = communication_agent.run(explanation_prompt)
    print(f"\n✓ Client Communication Ready\n")
    
    print("="*70)
    print("✅ LIFE EVENT ADAPTATION COMPLETE")
    print("="*70)
    
    return {
        'client_id': client_id,
        'life_event': event,
        'risk_reassessment': risk_update.content,
        'portfolio_changes': portfolio_adjustment.content,
        'trade_instructions': trades_response.content,
        'client_message': client_message.content
    }