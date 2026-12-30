from playwright.sync_api import Page, expect


def test_user_can_add_a_task(page: Page, app_url):
    page.goto(app_url)
    page.get_by_label("New task").fill("Learn Git")
    page.get_by_role("button", name="Add task").click()
    expect(page.get_by_role("listitem")).to_have_text(["Learn Git"])