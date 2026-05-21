# 🤖 Automation Testing Framework for Web Applications

A production-grade automation testing framework for **Web**, **API**, **SAP S/4HANA**, and **CI/CD pipeline integration** — built with **UiPath Test Suite** and **Python pytest**, aligned with enterprise QA CoE standards.

---

## 🚀 Tech Stack

| Category | Tools |
|---|---|
| **Primary Automation** | UiPath Test Suite (Studio, Orchestrator, Test Manager, Test Cloud) |
| **SAP Automation** | UiPath SAP Activities (GUI + Fiori) |
| **Web Automation** | UiPath UI Automation + Selenium WebDriver |
| **API Testing** | UiPath Web Activities + Python Requests |
| **CI/CD** | Azure DevOps + GitHub Actions |
| **Scripting Language** | Python 3.10+, VB.Net (UiPath) |
| **Test Runner** | pytest + UiPath Test Manager |
| **Reporting** | UiPath Test Manager, Allure, pytest-html |
| **Version Control** | Git, Azure Repos |

---

## 📁 Project Structure

```
AutomationTestingFramework/
│
├── UiPath/                          ← UiPath Test Suite workflows
│   ├── project.json                 ← UiPath project configuration
│   ├── Main.xaml                    ← Main orchestrator workflow
│   ├── Tests/
│   │   ├── WebAutomation/
│   │   │   ├── TC001_WebLoginTest.xaml
│   │   │   ├── TC002_WebFormSubmission.xaml
│   │   │   └── TC003_WebNavigationTest.xaml
│   │   ├── APITesting/
│   │   │   ├── TC004_APIGetRequest.xaml
│   │   │   ├── TC005_APIPostRequest.xaml
│   │   │   └── TC006_APIResponseValidation.xaml
│   │   ├── SAPAutomation/
│   │   │   ├── TC007_SAPLoginTest.xaml
│   │   │   ├── TC008_SAPTCodeNavigation.xaml
│   │   │   └── TC009_SAPFioriApp.xaml
│   │   └── RegressionSuite/
│   │       └── TC010_FullRegressionRun.xaml
│   └── Reusable/
│       └── LoadConfiguration.xaml   ← Reusable config loader
│
├── tests/                           ← Python pytest tests
│   ├── web/                         # Selenium UI tests
│   ├── api/                         # REST API tests
│   ├── sap/                         # SAP simulation tests
│   └── regression/                  # Full regression suite
│
├── utils/                           ← Python utilities
│   ├── driver_factory.py
│   ├── api_client.py
│   ├── logger.py
│   └── report_generator.py
│
├── config/
│   ├── config.yaml
│   └── test_data.json
│
├── docs/
│   └── UiPath_TestManager_Plan.md   ← Test plan & traceability
│
├── azure/
│   └── azure-pipelines.yml          ← Azure DevOps pipeline
│
├── .github/workflows/ci.yml         ← GitHub Actions pipeline
└── requirements.txt
```

---

## ⚙️ Setup

### UiPath Test Suite
```
1. Open UiPath Studio
2. File > Open Project > Select UiPath/project.json
3. Connect to Orchestrator (Settings > Orchestrator)
4. Run from Test Manager or Studio
```

### Python Tests
```bash
git clone https://github.com/Kavysree04/AutomationTestingFramework.git
cd AutomationTestingFramework
pip install -r requirements.txt
```

---

## ▶️ Run Tests

### UiPath (via Orchestrator)
```
1. Go to UiPath Orchestrator
2. Navigate to: AutomationTests > Test Sets
3. Select Test Set (e.g., WebAutomation_TestSet)
4. Click "Run Test Set"
5. View results in UiPath Test Manager
```

### Python pytest
```bash
# All tests
pytest tests/ -v --html=reports/report.html

# API only
pytest tests/api/ -v

# Regression suite
pytest tests/regression/ -v
```

---

## 🔁 CI/CD Integration

### Azure DevOps
- **Stage 1**: Python pytest (API + Regression)
- **Stage 2**: UiPath Test Cloud (Web + SAP + API workflows)
- **Stage 3**: Quality Gate + Report Publishing

### GitHub Actions
- Triggers on push to `main` / `develop`
- Runs Python tests automatically

---

## 📊 Features

- ✅ UiPath Test Suite (Studio + Orchestrator + Test Manager + Test Cloud)
- ✅ SAP GUI & SAP Fiori automation using UiPath SAP activities
- ✅ Reusable automation components and libraries
- ✅ Web, API, SAP test coverage across all modules
- ✅ CI/CD integration with Azure DevOps & GitHub Actions
- ✅ Automated test execution reports (HTML + JSON + UiPath Test Manager)
- ✅ Git version control with structured branching
- ✅ Data-driven testing with JSON/Excel test data
- ✅ Centralized logging and exception handling
- ✅ QA CoE standards and best practices

---

## 📋 Test Coverage

| Module | Tool | Test Cases |
|---|---|---|
| Web Automation | UiPath + Selenium | TC001, TC002, TC003 |
| API Testing | UiPath + pytest | TC004, TC005, TC006 |
| SAP GUI | UiPath SAP Activities | TC007, TC008 |
| SAP Fiori | UiPath Web Activities | TC009 |
| Regression | Combined | TC010 |
