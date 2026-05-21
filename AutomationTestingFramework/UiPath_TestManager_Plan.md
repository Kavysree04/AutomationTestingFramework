# UiPath Test Manager — Test Plan & Traceability Document

## Project: AutomationTestingFramework
**Author:** Kavysree  
**Version:** 1.0.0  
**Environment:** Staging / Production  
**Tools:** UiPath Test Suite (Studio, Orchestrator, Test Manager, Test Cloud)

---

## 1. Test Plan Overview

| Field | Detail |
|---|---|
| Project Name | AutomationTestingFramework |
| Test Suite | UiPath Test Suite + Python pytest |
| Environments | Cloud, On-Prem, Hybrid |
| CI/CD Integration | Azure DevOps + GitHub Actions |
| Reporting | UiPath Test Manager + HTML Reports |
| Coverage | Web, API, SAP GUI, SAP Fiori |

---

## 2. Test Case Registry

### 2.1 Web Automation

| TC ID | Test Case | Priority | Status | Tags |
|---|---|---|---|---|
| TC001 | Web Login Test | Critical | ✅ Active | Web, Login, Smoke |
| TC002 | Web Form Submission | High | ✅ Active | Web, Form, Functional |
| TC003 | Web Navigation Test | Medium | ✅ Active | Web, Navigation |

### 2.2 API Testing

| TC ID | Test Case | Priority | Status | Tags |
|---|---|---|---|---|
| TC004 | API GET Request Validation | Critical | ✅ Active | API, REST, GET |
| TC005 | API POST Request Validation | Critical | ✅ Active | API, REST, POST |
| TC006 | API Response Schema Validation | High | ✅ Active | API, Schema |

### 2.3 SAP S/4HANA Automation

| TC ID | Test Case | Priority | Status | Tags |
|---|---|---|---|---|
| TC007 | SAP GUI Login Test | Critical | ✅ Active | SAP, GUI, Login |
| TC008 | SAP T-Code Navigation | High | ✅ Active | SAP, TCode |
| TC009 | SAP Fiori App Automation | High | ✅ Active | SAP, Fiori |

### 2.4 Regression Suite

| TC ID | Test Case | Priority | Status | Tags |
|---|---|---|---|---|
| TC010 | Full Regression Run | Critical | ✅ Active | Regression, All |

---

## 3. UiPath Orchestrator Configuration

### 3.1 Folder Structure
```
Orchestrator/
└── AutomationTests/          ← Main Folder
    ├── Processes/
    │   └── AutomationTestingFramework
    ├── Assets/
    │   ├── WebBaseURL
    │   ├── APIBaseURL
    │   ├── SAPServer
    │   ├── SAPClient
    │   └── FioriBaseURL
    ├── Test Sets/
    │   ├── WebAutomation_TestSet
    │   ├── APITesting_TestSet
    │   ├── SAPAutomation_TestSet
    │   └── FullRegression_TestSet
    └── Queues/
        └── TestExecutionQueue
```

### 3.2 Orchestrator Assets

| Asset Name | Type | Description |
|---|---|---|
| WebBaseURL | Text | Base URL for web app under test |
| APIBaseURL | Text | Base URL for API under test |
| SAPServer | Text | SAP application server address |
| SAPClient | Text | SAP client number (e.g., 100) |
| FioriBaseURL | Text | SAP Fiori Launchpad URL |
| SAPUsername | Credential | SAP login username |
| SAPPassword | Credential | SAP login password (encrypted) |

---

## 4. UiPath Test Cloud Configuration

### 4.1 Test Sets

| Test Set | Test Cases | Environment | Schedule |
|---|---|---|---|
| WebAutomation_TestSet | TC001, TC002, TC003 | Cloud VM - Chrome | On Push |
| APITesting_TestSet | TC004, TC005, TC006 | Cloud VM | On Push |
| SAPAutomation_TestSet | TC007, TC008, TC009 | On-Prem Robot | On Schedule |
| FullRegression_TestSet | All TCs | Hybrid | Nightly |

### 4.2 Robot Configuration

| Robot Type | Usage |
|---|---|
| Unattended Robot | CI/CD automated runs |
| Test Robot (Cloud) | UiPath Test Cloud execution |
| On-Prem Robot | SAP GUI automation (requires SAP GUI client) |

---

## 5. Defect Management

| Defect ID | Test Case | Severity | Status | Description |
|---|---|---|---|---|
| DEF-001 | TC001 | High | Open | Login button selector needs update after UI change |
| DEF-002 | TC008 | Medium | Resolved | T-Code popup not handled — retry logic added |

---

## 6. Test Execution Reports

Reports are auto-generated after each run:

- **UiPath Test Manager** — Full traceability dashboard
- **Azure DevOps** — JUnit XML results published to pipeline
- **HTML Report** — `reports/` directory
- **JSON Report** — Machine-readable for integrations

---

## 7. CI/CD Pipeline Flow

```
Git Push → GitHub Actions (Python Tests)
         → Azure DevOps Pipeline
              ├── Stage 1: Python pytest (API + Regression)
              ├── Stage 2: UiPath Test Cloud (Web + SAP + API)
              └── Stage 3: Quality Gate → Publish Reports
```

---

## 8. QA CoE Standards Followed

- ✅ Reusable components and libraries
- ✅ Centralized configuration via Orchestrator Assets
- ✅ Exception handling with retry logic in all workflows
- ✅ Detailed logging at every step
- ✅ Test traceability via UiPath Test Manager
- ✅ Data-driven testing with external test data
- ✅ Selector optimization using strict SAP attributes
- ✅ CI/CD integration with Azure DevOps
