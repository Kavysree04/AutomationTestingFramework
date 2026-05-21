# 🤖 Automation Testing Framework for Web Applications

A comprehensive, production-grade automation testing framework designed for **Web**, **API**, **SAP S/4HANA**, and **CI/CD pipeline integration** — aligned with enterprise QA CoE standards.

---

## 📌 Table of Contents

- [Overview](#overview)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Setup & Installation](#setup--installation)
- [Test Execution](#test-execution)
- [CI/CD Integration](#cicd-integration)
- [Reports](#reports)
- [Contributing](#contributing)

---

## Overview

This framework provides reusable, scalable automation components for:

- ✅ **Web Application Testing** (Selenium + Python)
- ✅ **REST API Testing** (Requests + pytest)
- ✅ **Regression & Functional Testing**
- ✅ **SAP GUI / Fiori Automation** (via UiPath-compatible scripts)
- ✅ **CI/CD Pipeline Integration** (GitHub Actions)
- ✅ **Automated Test Execution Reports** (HTML + Allure)

---

## Tech Stack

| Category | Tools |
|---|---|
| Language | Python 3.10+ |
| Web Automation | Selenium WebDriver, WebDriverManager |
| API Testing | Requests, pytest |
| Test Runner | pytest, pytest-html, Allure |
| CI/CD | GitHub Actions |
| Version Control | Git |
| Reporting | Allure Report, pytest-html |
| Config Management | python-dotenv, YAML |

---

## Project Structure

```
AutomationTestingFramework/
│
├── tests/
│   ├── web/              # Selenium-based UI test cases
│   ├── api/              # REST API test cases
│   ├── sap/              # SAP GUI/Fiori automation scripts
│   └── regression/       # Full regression suite
│
├── utils/
│   ├── driver_factory.py    # WebDriver setup & teardown
│   ├── api_client.py        # Reusable API request handler
│   ├── logger.py            # Centralized logging utility
│   └── report_generator.py  # Test report generation
│
├── config/
│   ├── config.yaml          # Environment configurations
│   └── test_data.json       # Reusable test data
│
├── reports/                 # Auto-generated test reports
│
├── .github/
│   └── workflows/
│       └── ci.yml           # GitHub Actions CI/CD pipeline
│
├── requirements.txt
├── conftest.py
└── README.md
```

---

## Setup & Installation

### Prerequisites

- Python 3.10+
- Chrome/Firefox browser
- Git

### Clone & Install

```bash
git clone https://github.com/Kavysree04/AutomationTestingFramework.git
cd AutomationTestingFramework
pip install -r requirements.txt
```

### Configure Environment

```bash
cp config/config.yaml.example config/config.yaml
# Edit config.yaml with your base URLs and credentials
```

---

## Test Execution

### Run All Tests
```bash
pytest tests/ -v --html=reports/report.html --self-contained-html
```

### Run Only Web Tests
```bash
pytest tests/web/ -v
```

### Run Only API Tests
```bash
pytest tests/api/ -v
```

### Run Regression Suite
```bash
pytest tests/regression/ -v --alluredir=reports/allure-results
```

### Generate Allure Report
```bash
allure serve reports/allure-results
```

---

## CI/CD Integration

This project integrates with **GitHub Actions** for automated test execution on every push and pull request.

Pipeline triggers:
- Push to `main` or `develop`
- Pull request to `main`

See `.github/workflows/ci.yml` for full configuration.

---

## Reports

Test execution reports are auto-generated in the `reports/` directory:

- `reports/report.html` — Human-readable HTML report
- `reports/allure-results/` — Allure report data

---

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/new-test-module`
3. Commit changes: `git commit -m "Add: new API test cases"`
4. Push to branch: `git push origin feature/new-test-module`
5. Open a Pull Request

---

## 📄 License

MIT License — free to use and extend.
