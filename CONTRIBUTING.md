# Contributing

Thanks for helping. This project is small and meant to stay easy to read.

1. Open an issue first for anything bigger than a bug fix.
2. Fork, create a branch, make your change.
3. Add or update tests in `tests/`. Every rule should have a test.
4. Run `PYTHONPATH=src python -m unittest discover -s tests -v`. All tests must pass.
5. Open a pull request and describe what changed and why.

Rules of the project:
- No third-party dependencies.
- If a rule comes from an official source (Bank Al-Maghrib, a government text), link it in the PR.
- Do not add data you cannot verify (for example, bank names or codes from memory).

Good first issues: provinces list, Arabic amount-in-words, more phone edge cases.
