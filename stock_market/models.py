"""Core data models used by the simulation."""

from dataclasses import dataclass, field
from enum import Enum
import math


class MarketRegime(Enum):
    """Broad market conditions that influence price movement."""

    BULL = "Bull"
    BEAR = "Bear"
    NEUTRAL = "Neutral"

    @property
    def drift(self) -> float:
        return {
            MarketRegime.BULL: 0.01,
            MarketRegime.BEAR: -0.01,
            MarketRegime.NEUTRAL: 0.0,
        }[self]


@dataclass
class Company:
    """A fictional publicly traded company and its price history."""

    symbol: str
    name: str
    sector: str
    price: float
    volatility: float = 0.02
    history: list[float] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.symbol = self.symbol.strip().upper()
        if not self.symbol:
            raise ValueError("Company symbol cannot be empty.")
        if not self.name.strip():
            raise ValueError("Company name cannot be empty.")
        if not self.sector.strip():
            raise ValueError("Company sector cannot be empty.")
        if not math.isfinite(self.price) or self.price <= 0:
            raise ValueError("Initial price must be greater than zero.")
        if not math.isfinite(self.volatility) or self.volatility < 0:
            raise ValueError("Volatility cannot be negative.")
        self.price = round(self.price, 2)
        if not self.history:
            self.history.append(self.price)


@dataclass(frozen=True)
class MarketEvent:
    """A one-turn market shock applied to all companies or one sector."""

    name: str
    impact: float
    sector: str | None = None
    is_crisis: bool = False


@dataclass(frozen=True)
class TurnResult:
    """Summary of a completed market turn."""

    turn: int
    regime: MarketRegime
    event: MarketEvent | None
    prices: dict[str, float]
