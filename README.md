# Playwright Python

This project reproduces the SauceDemo flows from the existing TypeScript Playwright suite using a BDD-style Python framework.

## What is included

- Playwright Python with pytest-bdd
- Page Object Model with focused interfaces
- Builders for users and buyer information
- Reusable flows for login and checkout
- HTML reporting and CI-ready configuration

## Local setup

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m playwright install chromium
```

## Run tests

```bash
python -m pytest
```

### Headed mode

```bash
HEADLESS=false python -m pytest
```

### Run by tag

```bash
python -m pytest -m smoke
```

### Generate report

```bash
python -m pytest --html=reports/report.html --self-contained-html
```

## CI

The repository includes a GitHub Actions workflow and an Azure DevOps pipeline for running the suite in CI.
