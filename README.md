# 🤖 Automation Testing Framework for Web Applications

A production-grade automation testing framework for **Web**, **API**, **SAP S/4HANA**, and **CI/CD pipeline integration** — aligned with enterprise QA CoE standards.

## 🚀 Tech Stack

| Category | Tools |
|---|---|
| Language | Python 3.10+ |
| Web Automation | Selenium WebDriver |
| API Testing | Requests, pytest |
| CI/CD | GitHub Actions |
| Reporting | Allure, pytest-html |
| Version Control | Git |

## 📁 Project Structure

## ⚙️ Setup

```bash
git clone https://github.com/Kavysree04/AutomationTestingFramework.git
cd AutomationTestingFramework
pip install -r requirements.txt
```

## ▶️ Run Tests

```bash
# All tests
pytest tests/ -v --html=reports/report.html

# API only
pytest tests/api/ -v

# Regression suite
pytest tests/regression/ -v
```

## 🔁 CI/CD

Automated via **GitHub Actions** — triggers on every push to `main`.

## 📊 Features

- ✅ Reusable automation components and libraries
- ✅ Web, API, SAP GUI & Fiori test coverage
- ✅ Automated test execution reports (HTML + JSON)
- ✅ Git version control with CI/CD pipeline
- ✅ Data-driven testing with JSON test data
- ✅ Centralized logging utility
