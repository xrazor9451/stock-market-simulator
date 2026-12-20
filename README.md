# Stock Market Simulator

An open-source, early-stage stock market simulation engine for a future
standalone Steam game. This repository is a small playable prototype, not a
finished game or a financial product. It uses fictional companies and virtual
currency; it does not provide real-world investment advice.

## Features

- Fictional companies with configurable per-company volatility.
- Discrete market turns with bull, bear, and neutral market conditions.
- Random sector-specific economic events and market-wide financial crises.
- A virtual-cash portfolio with whole-share buy and sell transactions.
- Per-company historical prices and selectable terminal ASCII charts.
- An interactive command-line demonstration.
- Automated tests using Python's standard library.

## Requirements

- Python 3.10 or newer.
- No third-party dependencies.

## Installation and play

Clone or download this repository, then run these commands from its root:

```sh
python -m stock_market
```

Use the numbered menu to inspect stocks, trade shares, advance the simulation,
change the market regime, view a price chart, and check your portfolio. The
simulation starts with $1,000 in virtual cash.

## Use the engine

```python
from stock_market import MarketRegime, Portfolio, create_default_market

market = create_default_market()
portfolio = Portfolio(cash=1_000)

portfolio.buy("NOVA", shares=2, price=market.companies["NOVA"].price)
market.set_regime(MarketRegime.BULL)
turn = market.advance_turn()

print(turn.prices["NOVA"])
print(portfolio.total_value(market.companies))
```

Pass a seeded `random.Random` instance to `create_default_market` or
`StockMarket` for repeatable simulations. `Company` instances can be supplied
directly to configure the companies, their sectors, prices, and volatility.

## Run tests

From the repository root:

```sh
python -m unittest discover -s tests -v
```

## Development roadmap

This roadmap describes possible future work; it is not a list of completed
features:

1. Improve simulation balancing and add configurable economic calendars.
2. Add save/load support and richer player progression.
3. Build a graphical interface and expand charting options.
4. Evaluate integration approaches for a standalone Steam game.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development and contribution
guidelines.
