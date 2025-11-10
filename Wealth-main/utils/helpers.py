"""Helper utility functions"""

from typing import Any


def print_header(text: str, width: int = 70) -> None:
    """Print a formatted header"""
    print(f"\n{'='*width}")
    print(f"{text.center(width)}")
    print(f"{'='*width}\n")


def print_section(title: str, width: int = 70) -> None:
    """Print a formatted section title"""
    print(f"\n{title}")
    print("-" * width)


def format_currency(amount: float) -> str:
    """Format a number as currency"""
    return f"${amount:,.2f}"


def format_percentage(value: float) -> str:
    """Format a number as percentage"""
    return f"{value:.2f}%"


def print_result(title: str, content: Any, width: int = 70) -> None:
    """Print a formatted result section"""
    print(f"\n{'='*width}")
    print(f"📊 {title}")
    print(f"{'='*width}")
    print(content)
    print(f"{'='*width}\n")


def print_step(step_num: int, description: str, width: int = 70) -> None:
    """Print a workflow step header"""
    print(f"\n{'Step ' + str(step_num) + ': ' + description}")
    print("-" * width)