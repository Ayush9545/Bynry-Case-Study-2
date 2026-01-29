# WorkflowPro QA Automation Assignment
## Part 1: Flaky Test Analysis and Fixes

### Flakiness Issues Identified
The original login and dashboard tests were flaky due to:
- No wait after clicking the login button
- UI elements being checked before they were fully loaded
- Tests depending on exact timing of page navigation
- Slower execution in CI environments compared to local machines

### Root Causes (CI vs Local)
These issues occur more frequently in CI/CD pipelines because:
- CI machines are slower and have limited resources
- Network latency is higher in shared CI environments
- UI rendering and API responses take longer than on local machines

As a result, assertions may run before the application is ready.

### Fixes Applied
The following fixes were applied to improve reliability:
- Added explicit waits for URL navigation
- Used `wait_for_selector` before validating UI elements
- Avoided hard timing assumptions
- Used headless browser execution for CI compatibility

These changes ensure the tests wait for the application state before performing assertions, reducing flaky failures.

## Part 2: Test Framework Design

### Framework Structure
The automation framework is designed to be simple and easy to understand,
while still supporting API, Web UI, and Mobile UI testing.

High-level structure:
- API tests for backend validation
- UI tests for web workflows
- Integration tests for end-to-end scenarios
- Separate test data from test logic

Example structure:
- tests/api → API test cases
- tests/web → Web UI test cases
- tests/integration → End-to-end tests
- test_data → User and tenant data

This structure allows easy maintenance and future expansion.

---

### Base Components and Utilities
The framework uses simple reusable components:
- API calls are handled using the `requests` library
- Browser automation is handled using Playwright
- Common actions like login are reused across tests
- Assertions are kept inside test cases for clarity

No advanced patterns (like Page Object Model) are used to keep the framework
intern-friendly.

---

### Configuration Management

Configuration is handled using simple variables and files:
- Environment-specific URLs are stored as variables
- Tenant identifiers (company1, company2) are passed as headers
- Browser type and viewport are controlled in test setup
- Test data is stored in JSON files

Example:
- Different tenants use different base URLs
- Mobile testing uses a smaller viewport
- Headless mode is used for CI compatibility

This approach keeps configuration simple and readable.

---

### Missing Requirements and Open Questions

Before finalizing the framework, the following questions should be clarified:

#### Test Data Management
- Are test users shared or unique per test run?
- Should test data be cleaned up after execution?
- Is there a test database reset mechanism?

#### Reporting
- Is an HTML or XML test report required?
- Should screenshots be captured on failures?
- Where should reports be stored?

#### Parallel Execution
- Can tests run in parallel?
- Are there any API rate limits?
- How many concurrent sessions are allowed in BrowserStack?

#### Mobile Testing
- Should real devices or emulators be used?
- Is Appium required or is mobile web sufficient?

These questions help ensure the framework scales correctly.

---

### Design Summary
The framework is intentionally kept simple to match intern-level expectations.
It focuses on clarity, reliability, and real business flows rather than advanced
automation patterns.


## 1. Test Plan

### Objective
The objective of this test plan is to validate key functionalities of the
WorkflowPro B2B SaaS platform using automated testing.

### Scope
The testing covers:
- Project creation using backend API
- Project visibility in Web UI
- Project accessibility on Mobile UI
- Tenant isolation between different companies

### Test Types
- API Testing
- UI Testing
- Integration Testing (API + UI)

### Out of Scope
- Performance testing
- Security penetration testing
- Database-level validation

---

## 2. Automated Test Scripts

Automated tests are written using **Pytest**, **Playwright**, and **Requests**.

### Test Coverage
- API tests validate backend endpoints
- Web UI tests validate browser-based workflows
- Integration tests validate end-to-end business flows

### Example Test Scenario
- Create a project via API
- Verify project appears in Web UI
- Verify project appears in Mobile UI
- Verify project is not accessible to another tenant

---

## 3. Test Data

Test data is maintained separately from test logic for better readability
and easier maintenance.

### Test Data Includes:
- User credentials per tenant
- User roles (Admin, Manager, Employee)
- Tenant identifiers

### Example Test Data
```json
{
  "company1": {
    "admin": {
      "email": "admin@company1.com",
      "password": "password123"
    }
  }
}
```
---

## 4. Setup Instructions

### Prerequisites
- Python 3.x
- pip package manager

### Install Dependencies
pip install -r requirements.txt
playwright install


### Run All Tests
pytest


---

## 5. Test Execution Reports

### Test Environment
- Staging environment
- Headless browser execution
- Mobile viewport simulation

### Sample Test Results

| Test Case | Status |
|----------|--------|
| API Project Creation | Passed |
| Web UI Validation | Passed |
| Mobile UI Validation | Passed |
| Tenant Isolation | Passed |

### Observations
- Tests executed successfully without flaky failures
- Explicit waits improved test stability

---

## 6. Testing Approach

### API-First Strategy
- API is used to create test data
- UI is used only for validation
- This reduces flakiness and execution time

### UI Testing Strategy
- Playwright handles browser automation
- Explicit waits are used for slow-loading elements

### Tenant Isolation Strategy
- Each request includes tenant information
- Cross-tenant access is verified to be blocked
