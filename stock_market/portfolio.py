"""Virtual-currency portfolio and trade accounting."""

import math
from collections import defaultdict
from collections.abc import Mapping

from .models import Company


class Portfolio:
    """Hold virtual cash and whole-share positions."""

    def __init__(self, cash: float = 1_000.00) -> None:
        if not math.isfinite(cash) or cash < 0:
            raise ValueError("Starting cash must be a non-negative finite amount.")
        self.cash = round(cash, 2)
        self.holdings: dict[str, int] = defaultdict(int)

    @staticmethod
    def _validate_trade(shares: int, price: float) -> None:
        if isinstance(shares, bool) or not isinstance(shares, int) or shares <= 0:
            raise ValueError("Shares must be a positive whole number.")
        if not math.isfinite(price) or price <= 0:
            raise ValueError("Share price must be a positive finite amount.")

    def buy(self, symbol: str, shares: int, price: float) -> float:
        """Buy shares at the supplied current price and return the trade cost."""
        self._validate_trade(shares, price)
        cost = round(shares * price, 2)
        if cost > self.cash:
            raise ValueError("Insufficient cash for this purchase.")
        symbol = symbol.strip().upper()
        if not symbol:
            raise ValueError("Company symbol cannot be empty.")
        self.cash = round(self.cash - cost, 2)
        self.holdings[symbol] += shares
        return cost

    def sell(self, symbol: str, shares: int, price: float) -> float:
        """Sell owned shares at the supplied current price and return proceeds."""
        self._validate_trade(shares, price)
        symbol = symbol.strip().upper()
        if shares > self.holdings.get(symbol, 0):
            raise ValueError("You do not own enough shares to complete this sale.")
        proceeds = round(shares * price, 2)
        self.holdings[symbol] -= shares
        if self.holdings[symbol] == 0:
            del self.holdings[symbol]
        self.cash = round(self.cash + proceeds, 2)
        return proceeds

    def total_value(self, companies: Mapping[str, Company]) -> float:
        """Return cash plus the current market value of held shares."""
        value = self.cash
        for symbol, shares in self.holdings.items():
            if symbol not in companies:
                raise ValueError(f"No market price is available for {symbol}.")
            value += shares * companies[symbol].price
        return round(value, 2)
