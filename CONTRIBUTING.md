# Contributing

Thanks for your interest in improving MOONFORGE.

## Before making a change

- Keep the educational and research-integrity scope clear.
- Do not label synthetic or illustrative data as NASA data or measured lunar observations.
- Keep scoring logic separate from Streamlit presentation code where practical.
- Document units, coordinate conventions, provenance, and uncertainty for any new data field.
- Avoid presenting prototype constraints as certified engineering limits.

## Development setup

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Checks

Run the test suite from the repository root:

```bash
python -m pytest -q
```

For changes to scoring, add tests for valid inputs, invalid ranges, missing columns, and edge cases such as constant-valued criteria or zero weights.

## Pull requests

Please include a concise problem statement, summary of the change, test results, and screenshots for meaningful UI changes. Cite authoritative sources for scientific data or methods. Do not include credentials, private datasets, `.venv`, or generated cache files.
