import requests
from playwright.sync_api import sync_playwright

def test_project_creation_flow():
    """
    End-to-end integration test:
    API -> Web UI -> Mobile UI -> Tenant Isolation
    """

    # -------------------------
    # Test Configuration
    # -------------------------
    API_BASE_URL = "https://api.workflowpro.com"
    COMPANY1 = "company1"
    COMPANY2 = "company2"
    AUTH_TOKEN = "test-token"  # assumed valid
    PROJECT_NAME = "Intern API UI Project"

    headers_company1 = {
        "Authorization": f"Bearer {AUTH_TOKEN}",
        "X-Tenant-ID": COMPANY1
    }

    headers_company2 = {
        "Authorization": f"Bearer {AUTH_TOKEN}",
        "X-Tenant-ID": COMPANY2
    }

    # -------------------------
    # 1. API: Create Project
    # -------------------------
    create_response = requests.post(
        f"{API_BASE_URL}/api/v1/projects",
        headers=headers_company1,
        json={
            "name": PROJECT_NAME,
            "description": "Created during integration test",
            "team_members": []
        }
    )

    assert create_response.status_code == 200
    project_id = create_response.json()["id"]

    # -------------------------
    # 2. Web UI: Verify Project
    # -------------------------
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(f"https://{COMPANY1}.workflowpro.com/login")

        page.fill("#email", "admin@company1.com")
        page.fill("#password", "password123")
        page.click("#login-btn")

        page.wait_for_url("**/dashboard")
        page.wait_for_selector(".project-card")

        assert page.locator(".project-card", has_text=PROJECT_NAME).is_visible()

        browser.close()

    # -------------------------
    # 3. Mobile UI: Verify Project
    # -------------------------
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            viewport={"width": 375, "height": 812}  # mobile view
        )
        page = context.new_page()

        page.goto(f"https://{COMPANY1}.workflowpro.com/login")

        page.fill("#email", "admin@company1.com")
        page.fill("#password", "password123")
        page.click("#login-btn")

        page.wait_for_url("**/dashboard")
        page.wait_for_selector(".project-card")

        assert page.locator(".project-card", has_text=PROJECT_NAME).is_visible()

        browser.close()

    # -------------------------
    # 4. Tenant Isolation Check
    # -------------------------
    isolation_response = requests.get(
        f"{API_BASE_URL}/api/v1/projects/{project_id}",
        headers=headers_company2
    )

    assert isolation_response.status_code in [403, 404]
