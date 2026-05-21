# 🤖 Automation Testing Framework for Web Applications

A production-grade automation testing framework combining **UiPath Test Suite** and **Python pytest** for comprehensive **Web**, **API**, and **SAP S/4HANA** test automation — integrated with **Azure DevOps** and **GitHub Actions** CI/CD pipelines, aligned with enterprise QA CoE standards.

---

## 🚀 Tech Stack

| Category | Tools |
|---|---|
| **Primary Automation** | UiPath Test Suite (Studio, Orchestrator, Test Manager, Test Cloud) |
| **SAP Automation** | UiPath SAP Activities (SAP GUI + SAP Fiori) |
| **Web Automation** | UiPath UI Automation Activities + Selenium WebDriver |
| **API Testing** | UiPath Web Activities + Python Requests + pytest |
| **CI/CD Pipelines** | Azure DevOps + GitHub Actions |
| **Scripting Language** | Python 3.10+ + VB.Net (UiPath workflows) |
| **Test Runner** | UiPath Test Manager + pytest |
| **Reporting** | UiPath Test Manager + Allure + pytest-html |
| **Version Control** | Git + Azure Repos |

---

## 📁 Project Structure

```
AutomationTestingFramework/
│
├── 🗂️ UiPath/                              ← UiPath Test Suite Workflows
│   ├── project.json                        ← UiPath project config & dependencies
│   ├── Main.xaml                           ← Main orchestrator entry point
│   │
│   ├── Tests/
│   │   ├── WebAutomation/
│   │   │   ├── TC001_WebLoginTest.xaml         ← Login validation
│   │   │   ├── TC002_WebFormSubmission.xaml    ← Form input & submission
│   │   │   └── TC003_WebNavigationTest.xaml    ← Navigation & links
│   │   │
│   │   ├── APITesting/
│   │   │   ├── TC004_APIGetRequest.xaml         ← REST GET validation
│   │   │   ├── TC005_APIPostRequest.xaml        ← REST POST / Create
│   │   │   └── TC006_APIResponseValidation.xaml ← Schema & response checks
│   │   │
│   │   ├── SAPAutomation/
│   │   │   ├── TC007_SAPLoginTest.xaml          ← SAP GUI login
│   │   │   ├── TC008_SAPTCodeNavigation.xaml    ← T-Code: MM60, ME21N, VA01
│   │   │   └── TC009_SAPFioriApp.xaml           ← SAP Fiori tile navigation
│   │   │
│   │   └── RegressionSuite/
│   │       └── TC010_FullRegressionRun.xaml     ← Full regression orchestration
│   │
│   └── Reusable/
│       └── LoadConfiguration.xaml          ← Reusable config loader (Orchestrator Assets)
│
├── 🐍 tests/                               ← Python pytest Test Cases
│   ├── web/
│   │   └── test_web_ui.py                  ← Selenium web UI tests
│   ├── api/
│   │   └── test_api_validation.py          ← REST API CRUD tests
│   ├── sap/
│   │   └── test_sap_automation.py          ← SAP simulation tests
│   └── regression/
│       └── test_regression_suite.py        ← Full regression suite
│
├── 🔧 utils/                               ← Python Utility Modules
│   ├── driver_factory.py                   ← WebDriver setup (Chrome/Firefox/Edge)
│   ├── api_client.py                       ← Reusable REST API client
│   ├── logger.py                           ← Centralized logging utility
│   └── report_generator.py                ← HTML + JSON report generator
│
├── ⚙️ config/
│   ├── config.yaml                         ← Environment configuration
│   └── test_data.json                      ← Reusable test data
│
├── 📋 docs/
│   └── UiPath_TestManager_Plan.md          ← Test plan & traceability document
│
├── 🔵 azure/
│   └── azure-pipelines.yml                 ← Azure DevOps CI/CD pipeline
│
├── 🟢 .github/workflows/
│   └── ci.yml                              ← GitHub Actions CI/CD pipeline
│
├── conftest.py                             ← pytest global fixtures
├── requirements.txt                        ← Python dependencies
└── README.md
```

---

## ⚙️ Setup & Installation

### UiPath Test Suite Setup
```
1. Install UiPath Studio (Community or Enterprise)
2. Open UiPath Studio → File → Open Project
3. Select: UiPath/project.json
4. Connect to UiPath Orchestrator (Settings → Orchestrator URL)
5. Configure Orchestrator Assets (WebBaseURL, APIBaseURL, SAPServer, etc.)
6. Run test cases from UiPath Test Manager
```

### Python Setup
```bash
# Clone the repository
git clone https://github.com/Kavysree04/AutomationTestingFramework.git
cd AutomationTestingFramework

# Install dependencies
pip install -r requirements.txt
```

---

## ▶️ Running Tests

### UiPath Test Suite (via Orchestrator)
```
1. Login to UiPath Orchestrator
2. Go to: AutomationTests folder → Test Sets
3. Select a test set:
   - WebAutomation_TestSet
   - APITesting_TestSet
   - SAPAutomation_TestSet
   - FullRegression_TestSet
4. Click "Run Test Set"
5. View live results in UiPath Test Manager
```

### Python pytest
```bash
# Run all tests
pytest tests/ -v --html=reports/report.html --self-contained-html

# Run only API tests
pytest tests/api/ -v

# Run only web tests
pytest tests/web/ -v

# Run regression suite
pytest tests/regression/ -v

# Run with Allure reporting
pytest tests/ --alluredir=reports/allure-results
allure serve reports/allure-results
```

---

## 🔁 CI/CD Pipeline Integration

### Azure DevOps (`azure/azure-pipelines.yml`)

```
Git Push → Azure DevOps Pipeline
    ├── Stage 1: Python pytest  (API + Regression tests)
    ├── Stage 2: UiPath Test Cloud  (Web + SAP + API workflows)
    └── Stage 3: Quality Gate → Publish Reports to Azure Artifacts
```

### GitHub Actions (`.github/workflows/ci.yml`)

```
Git Push to main/develop
    ├── Install Python dependencies
    ├── Run API tests
    ├── Run Regression tests
    └── Publish HTML report as artifact
```

---

## 📊 Test Coverage

| TC ID | Test Case | Tool | Module | Priority |
|---|---|---|---|---|
| TC001 | Web Login Test | UiPath | Web | 🔴 Critical |
| TC002 | Web Form Submission | UiPath | Web | 🔴 High |
| TC003 | Web Navigation Test | UiPath | Web | 🟡 Medium |
| TC004 | API GET Request | UiPath + pytest | API | 🔴 Critical |
| TC005 | API POST Request | UiPath + pytest | API | 🔴 Critical |
| TC006 | API Response Validation | pytest | API | 🔴 High |
| TC007 | SAP GUI Login | UiPath SAP | SAP | 🔴 Critical |
| TC008 | SAP T-Code Navigation | UiPath SAP | SAP | 🔴 High |
| TC009 | SAP Fiori App Automation | UiPath Web | SAP Fiori | 🔴 High |
| TC010 | Full Regression Suite | UiPath + pytest | All | 🔴 Critical |

---

## 🗂️ UiPath Orchestrator Assets

| Asset Name | Type | Description |
|---|---|---|
| WebBaseURL | Text | Base URL of web application |
| APIBaseURL | Text | Base URL of REST API |
| SAPServer | Text | SAP application server |
| SAPClient | Text | SAP client number |
| FioriBaseURL | Text | SAP Fiori Launchpad URL |
| SAPUsername | Credential | SAP login (encrypted) |
| SAPPassword | Credential | SAP password (encrypted) |

---

## ✅ QA CoE Standards

- ✅ Reusable automation components and libraries
- ✅ Centralized configuration via Orchestrator Assets
- ✅ Full exception handling with retry logic in all workflows
- ✅ Detailed step-level logging across all test cases
- ✅ Test traceability via UiPath Test Manager
- ✅ Data-driven testing with JSON + Excel test data
- ✅ Optimized SAP selectors using strict attribute matching
- ✅ CI/CD integration with Azure DevOps + GitHub Actions
- ✅ Automated HTML + JSON + JUnit test execution reports

---

## 👤 Author

**Kavysree**  
GitHub: [github.com/Kavysree04](https://github.com/Kavysree04)
