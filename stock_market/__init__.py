"""A small, dependency-free stock market simulation prototype."""

from .market import StockMarket, create_default_market
from .models import Company, MarketEvent, MarketRegime, TurnResult
from .portfolio import Portfolio

__all__ = [
    "Company",
    "MarketEvent",
    "MarketRegime",
    "Portfolio",
    "StockMarket",
    "TurnResult",
    "create_default_market",
]
