"""Client onboarding workflow"""

from typing import Dict, Any
from agents import risk_profiler, portfolio_builder, communication_agent


def onboard_new_client(client_id: str) -> Dict[str, Any]:
    """Complete workflow for onboarding a new client"""
    
    print(f"\n{'='*70}")
    print(f"🎯 ONBOARDING WORKFLOW: CLIENT {client_id}")
    print(f"{'='*70}\n")
    
    # Step 1: Risk Assessment
    print("📊 Step 1: Risk Profiling...")
    print("-" * 70)
    
    risk_prompt = f"""
Assess the risk profile for client {client_id}.

Use the get_client_data tool to retrieve their information.

Analyze and provide:
1. Risk Capacity Score (0-100) - their ability to take risk
2. Risk Tolerance Score (0-100) - their willingness to take risk
3. Recommended Equity Allocation (%) - use the LOWER score
4. Key Constraints or Concerns
5. Behavioral Flags to monitor

Be specific with numbers and reasoning.
"""
    
    risk_response = risk_profiler.run(risk_prompt)
    print(f"\n✓ Risk Assessment Complete\n")
    
    # Step 2: Portfolio Construction
    print("🏗️  Step 2: Building Optimal Portfolio...")
    print("-" * 70)
    
    portfolio_prompt = f"""
Build an optimized portfolio for client {client_id} based on this risk assessment:

{risk_response.content}

Use get_available_assets to see what's available.
Then use get_client_data to understand their tax situation and goals.

Create a diversified portfolio with:
- Specific asset allocations (must sum to 100%)
- Use calculate_portfolio to verify metrics
- At least 8-12 different assets
- Appropriate for their risk level

Provide the allocation as a clear breakdown with percentages.
"""
    
    portfolio_response = portfolio_builder.run(portfolio_prompt)
    print(f"\n✓ Portfolio Built\n")
    
    # Step 3: Client Communication
    print("📝 Step 3: Generating Client Communication...")
    print("-" * 70)
    
    communication_prompt = f"""
Create a clear, friendly explanation for client {client_id} about their new portfolio.

Risk Assessment Summary:
{risk_response.content}

Portfolio Recommendation:
{portfolio_response.content}

Write a 4-5 paragraph message that explains:
1. Why this allocation makes sense for THEM specifically
2. What returns and risks to expect
3. How this aligns with their goals
4. What happens next

Use clear language, be encouraging, avoid jargon.
"""
    
    communication_response = communication_agent.run(communication_prompt)
    print(f"\n✓ Communication Generated\n")
    
    print("="*70)
    print("✅ ONBOARDING COMPLETE")
    print("="*70)
    
    return {
        'client_id': client_id,
        'risk_profile': risk_response.content,
        'portfolio': portfolio_response.content,
        'client_message': communication_response.content
    }