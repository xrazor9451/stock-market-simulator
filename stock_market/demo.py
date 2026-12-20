"""Interactive terminal demonstration of the simulation."""

from .chart import render_chart
from .market import StockMarket, create_default_market
from .models import MarketRegime
from .portfolio import Portfolio


def main() -> None:
    market = create_default_market()
    portfolio = Portfolio()
    print("Stock Market Simulator — early-stage prototype")
    print("Trade fictional companies and try to grow your virtual portfolio.")

    while True:
        print(
            "\n1) Market  2) Buy  3) Sell  4) Advance turn"
            "  5) Set regime  6) Chart  7) Portfolio  0) Quit"
        )
        choice = input("Choose an action: ").strip()
        try:
            if choice == "0":
                print("Thanks for playing.")
                return
            if choice == "1":
                _show_market(market)
            elif choice in {"2", "3"}:
                symbol = input("Company symbol: ").strip().upper()
                shares = int(input("Whole shares: "))
                company = market.companies[symbol]
                if choice == "2":
                    total = portfolio.buy(symbol, shares, company.price)
                    print(f"Bought {shares} {symbol} shares for ${total:.2f}.")
                else:
                    total = portfolio.sell(symbol, shares, company.price)
                    print(f"Sold {shares} {symbol} shares for ${total:.2f}.")
            elif choice == "4":
                result = market.advance_turn()
                print(f"Turn {result.turn}: {result.regime.value} market.")
                if result.event:
                    kind = "CRISIS" if result.event.is_crisis else "Economic event"
                    print(f"{kind}: {result.event.name}")
                _show_market(market)
            elif choice == "5":
                print("1) Bull  2) Bear  3) Neutral")
                regimes = {
                    "1": MarketRegime.BULL,
                    "2": MarketRegime.BEAR,
                    "3": MarketRegime.NEUTRAL,
                }
                market.set_regime(regimes[input("Choose a regime: ").strip()])
                print(f"Market regime set to {market.regime.value}.")
            elif choice == "6":
                symbol = input("Company symbol: ").strip().upper()
                print(f"{market.companies[symbol].name} ({symbol})")
                print(render_chart(market.companies[symbol].history))
            elif choice == "7":
                print(f"Cash: ${portfolio.cash:.2f}")
                for symbol, shares in sorted(portfolio.holdings.items()):
                    print(f"{symbol}: {shares} shares")
                print(
                    "Total value: "
                    f"${portfolio.total_value(market.companies):.2f}"
                )
            else:
                print("Please choose one of the listed actions.")
        except (KeyError, ValueError) as error:
            print(f"Action could not be completed: {error}")


def _show_market(market: StockMarket) -> None:
    print(f"\nTurn {market.turn} — {market.regime.value} market")
    print(f"{'Symbol':<8} {'Company':<25} {'Sector':<14} {'Price':>10}")
    for company in market.companies.values():
        print(
            f"{company.symbol:<8} {company.name:<25} {company.sector:<14} "
            f"${company.price:>9.2f}"
        )


if __name__ == "__main__":
    main()
