"""Market simulation and fictional starter companies."""

import random
from collections.abc import Iterable
import math

from .models import Company, MarketEvent, MarketRegime, TurnResult

DEFAULT_EVENTS = (
    MarketEvent("Breakthrough battery technology", 0.12, "Energy"),
    MarketEvent("Consumer confidence rises", 0.04, "Retail"),
    MarketEvent("New data privacy rules", -0.08, "Technology"),
    MarketEvent("Interest rate increase", -0.05),
    MarketEvent("Global financial crisis", -0.25, is_crisis=True),
)


class StockMarket:
    """Advance a collection of stocks through discrete market turns."""

    def __init__(
        self,
        companies: Iterable[Company],
        *,
        regime: MarketRegime = MarketRegime.NEUTRAL,
        event_probability: float = 0.15,
        rng: random.Random | None = None,
    ) -> None:
        if not math.isfinite(event_probability) or not 0 <= event_probability <= 1:
            raise ValueError("Event probability must be between zero and one.")
        company_list = list(companies)
        self.companies = {company.symbol: company for company in company_list}
        if not self.companies:
            raise ValueError("A market must contain at least one company.")
        if len(self.companies) != len(company_list):
            raise ValueError("Company symbols must be unique.")
        self.regime = regime
        self.event_probability = event_probability
        self.rng = rng if rng is not None else random.Random()
        self.turn = 0

    def set_regime(self, regime: MarketRegime) -> None:
        """Set the market's bull, bear, or neutral condition."""
        self.regime = regime

    def advance_turn(self) -> TurnResult:
        """Apply market movement and an optional random economic event."""
        event = None
        if self.rng.random() < self.event_probability:
            event = self.rng.choice(DEFAULT_EVENTS)

        for company in self.companies.values():
            event_impact = (
                event.impact
                if event is not None
                and (event.sector is None or event.sector == company.sector)
                else 0.0
            )
            change = self.rng.gauss(0, company.volatility)
            change = max(-0.95, self.regime.drift + change + event_impact)
            company.price = max(0.01, round(company.price * (1 + change), 2))
            company.history.append(company.price)

        self.turn += 1
        return TurnResult(
            turn=self.turn,
            regime=self.regime,
            event=event,
            prices={symbol: company.price for symbol, company in self.companies.items()},
        )


def create_default_market(
    *, rng: random.Random | None = None, event_probability: float = 0.15
) -> StockMarket:
    """Create the fictional companies used by the playable demonstration."""
    companies = [
        Company("NOVA", "Nova Robotics", "Technology", 84.50, 0.035),
        Company("GRNE", "Evergreen Power", "Energy", 42.25, 0.025),
        Company("MPLS", "Maple Street Markets", "Retail", 67.80, 0.02),
        Company("ORBT", "Orbitall Aerospace", "Aerospace", 115.00, 0.045),
        Company("HBRK", "Harborstone Health", "Healthcare", 53.40, 0.018),
    ]
    return StockMarket(
        companies, event_probability=event_probability, rng=rng
    )
