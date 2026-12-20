# Contributing

Thanks for your interest in improving this early-stage prototype. Contributions
should keep the simulation fictional, approachable, and easy to run without
unnecessary dependencies.

## Getting started

1. Fork the repository and create a branch for your change.
2. Use Python 3.10 or newer; the project currently has no third-party
   dependencies or required build step.
3. Make a focused change and add or update tests for behavior you change.
4. Run the full standard-library test suite from the repository root:

   ```sh
   python -m unittest discover -s tests -v
   ```

5. For changes to the playable demo, run `python -m stock_market` and exercise
   the affected menu actions.
6. Open a pull request describing the motivation, behavior, and test results.

## Contribution guidelines

- Keep market logic, portfolio accounting, presentation, and documentation
  separated.
- Prefer the Python standard library. Explain the need for any proposed
  dependency in the pull request.
- Use type hints and clear names for public APIs.
- Keep market examples and companies fictional; do not present simulation
  output as financial advice.
- Add tests for edge cases such as invalid trades, empty data, and price
  boundaries.
- Do not include generated files, credentials, or personal data.

There is no required issue template or contributor workflow beyond these
guidelines; suggestions and small improvements are welcome.
