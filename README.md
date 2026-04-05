# Workshop 4: The Reliability Pipeline (Production Readiness)

Session 4 transitions from "writing code" to "building a product." We focus on the ecosystem that makes code professional, reliable, and maintainable.

## The Core Concept: The Production Mindset
- **Visibility:** Use `logging` instead of `print()`. Logs can be saved to files, filtered by level (DEBUG, INFO, ERROR), and sent to monitoring tools.
- **Contractual Safety:** Use `pytest` to define "The Contract"—how your code *must* behave. If you change something and the tests fail, you've broken the contract.
- **Standardization:** The `src/` layout and `pyproject.toml` follow modern PEP standards, making your code installable and shareable.

## The Task
1. **Refactor for visibility:** Replace all `print` statements in the Bank system with `logger.info()` or `logger.error()`.
2. **Setup the Contract:** Write at least 3 test cases in `tests/test_bank.py` (e.g., test a successful withdrawal, test a failed withdrawal due to insufficient funds).
3. **Connect the Ecosystem:** Configure `pyproject.toml` so that you can run `pip install -e .` and use your bank module anywhere.

## Files in this Repo
- `src/bank/bank.py`: Your bank logic (bring your code from Session 3).
- `tests/test_bank.py`: Where your testing contracts live.
- `pyproject.toml`: The metadata for your Python package.

## AI Prompting Tip
When building tests, ask AI:
- *"I have a BankAccount.withdraw method. How do I write a pytest test case that asserts a 'ValueError' is raised when the amount is negative?"*
- *"Show me how to configure a basic Python logger that writes both to the console (INFO level) and to a file called 'bank.log' (DEBUG level)."*
