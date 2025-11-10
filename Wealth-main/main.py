#!/usr/bin/env python3
"""
WealthWise AI - Multi-Agent Financial Advisory Platform
Main execution script
"""

import sys
from data.data_manager import get_data_manager
from workflows import onboard_new_client, handle_market_crash, handle_life_event
from utils.helpers import print_header, print_result


def main():
    """Main execution function"""
    
    print_header("🏦 WEALTHWISE AI - MULTI-AGENT FINANCIAL ADVISORY SYSTEM")
    
    # Initialize data manager
    print("\n📂 Loading financial datasets...")
    data_mgr = get_data_manager()
    
    if not data_mgr.load_all_data():
        print("❌ Failed to load data. Exiting.")
        sys.exit(1)
    
    print(f"\n✓ Loaded {len(data_mgr.clients_df)} clients")
    print(f"✓ Loaded {len(data_mgr.assets_df)} assets")
    print(f"✓ Loaded {len(data_mgr.scenarios_df)} days of market data")
    
    # Run workflow demonstrations
    try:
        # DEMO 1: New Client Onboarding
        print("\n\n" + "🎯 DEMONSTRATION 1: NEW CLIENT ONBOARDING".center(70, "="))
        result1 = onboard_new_client("CL0001")
        print_result("CLIENT MESSAGE", result1['client_message'])
        
        # DEMO 2: Market Crash Response
        print("\n\n" + "🎯 DEMONSTRATION 2: MARKET CRISIS RESPONSE".center(70, "="))
        result2 = handle_market_crash()
        print_result("CONSERVATIVE CLIENT MESSAGE", result2['conservative_message'])
        print_result("AGGRESSIVE CLIENT MESSAGE", result2['aggressive_message'])
        
        # DEMO 3: Life Event Adaptation
        print("\n\n" + "🎯 DEMONSTRATION 3: LIFE EVENT ADAPTATION".center(70, "="))
        result3 = handle_life_event("CL0001", "job_loss")
        print_result("LIFE EVENT MESSAGE", result3['client_message'])
        
        print_header("✅ ALL DEMONSTRATIONS COMPLETE")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Execution interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error during workflow execution: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()