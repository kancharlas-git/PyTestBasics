# PyTest Basics

A small collection of pytest examples covering assertions, test classes, fixtures,
fixture scopes, teardown, and dependent browser/page fixtures.

## Repository layout

- `test_first.py` and `test_second.py`: basic numeric and string assertions.
- `test_third.py`: tests grouped in a test class.
- `test_fourth.py`: list, dictionary, and string assertions.
- `test_fifth.py`: floating-point comparisons, including `pytest.approx`.
- `fixtures/`: reusable fixtures for user data, application/environment data,
  database setup and teardown, fixture scopes, and fixture hooks.
- `fixtures_playwright/`: browser and page fixtures. These use dictionaries as
  lightweight stand-ins for browser and page objects; no browser is launched.
- `parameterization/`: calculator tests using `pytest.mark.parametrize`,
  readable case IDs, browser/viewport test matrices, and a skipped Safari case.
- `pytest.ini`: registers the `smoke`, `regression`, `slow`, and `fast` markers.

## Requirements

- Python 3
- pytest

Install pytest in the active environment if needed:

```bash
python -m pip install pytest
```

## Running the examples

Run the fixture examples independently:

```bash
pytest -q fixtures
pytest -q fixtures_playwright
pytest -q parameterization
```

Run tests by marker:

```bash
pytest -q parameterization/test_markers.py -m smoke
pytest -q parameterization/test_markers.py -m "smoke or regression"
```

The parameterized browser/viewport tests run across Chrome, Firefox, and Safari
with mobile, tablet, and desktop values. The second browser test marks Safari as
skipped because it is not supported by that example.

Run the root examples with importlib mode. The root directory and
`fixtures_playwright/` both contain files named `test_first.py` and
`test_second.py`, so default collection can produce module-name collisions.

```bash
pytest -q --import-mode=importlib .
```

The fixture examples currently pass. The root examples include several failing
assertions that demonstrate common mistakes, such as checking for `"low"` in
`"hello"`, comparing dictionaries with different values, and comparing decimal
floating-point results with `==`. The matching `pytest.approx` example passes.
