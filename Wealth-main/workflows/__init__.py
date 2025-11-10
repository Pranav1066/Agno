"""Workflows package - Multi-agent orchestration"""

from .onboarding import onboard_new_client
from .crisis_response import handle_market_crash
from .life_events import handle_life_event

__all__ = [
    'onboard_new_client',
    'handle_market_crash',
    'handle_life_event'
]
