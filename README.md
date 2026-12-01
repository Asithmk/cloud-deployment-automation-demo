# Cloud Deployment Automation Demo

A learning project demonstrating a small Python usage-report service and an automated CI workflow with GitHub Actions.

## What it demonstrates

- Python application structure and reusable functions
- Unit testing with Python's built-in `unittest` framework
- Automated test execution on pushes to `main` and pull requests
- A customer-specific report function that filters data by customer ID
- A foundation for learning staged deployment and release promotion

## Architecture

```text
Developer change
      |
      v
Git push / Pull request
      |
      v
GitHub Actions workflow
      |
      v
Ubuntu runner -> Python 3.12 -> Unit tests
      |
      +---- Tests pass: change is eligible for review/merge
      |
      +---- Tests fail: workflow reports failure
```

## Run locally

Requires Python 3.10 or newer. No third-party packages are needed.

```bash
python -m unittest discover -s tests -v
```

## GitHub Actions

The workflow is defined in `.github/workflows/ci.yml`. GitHub automatically detects it after the repository is pushed. It runs the unit tests on pushes to `main` and pull requests targeting `main`.

## Deployment stages: learning extension

The project is intentionally configured as a CI demonstration first. A next step is to add separate Development, Staging and Production deployment jobs, environment approvals, smoke tests and a promotion rule. Do not describe this starter version as a production deployment system.

## Example usage

```python
from src.service import UsageRecord, customer_report

records = [
    UsageRecord("customer-a", 120, 10.5),
    UsageRecord("customer-b", 80, 5.0),
]
print(customer_report(records, "customer-a"))
```

Expected result:

```python
{"customer_id": "customer-a", "requests": 120, "storage_mb": 10.5}
```

## Skills practised

Python, unit testing, Git, GitHub Actions, CI concepts, workflow automation, data processing and basic customer-data separation.
