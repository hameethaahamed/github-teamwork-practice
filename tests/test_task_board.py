from playwright.sync_api import Page, expect


def test_user_can_add_a_task(page: Page, app_url):
    page.goto(app_url)
    page.get_by_label("New task").fill("Learn Git")
    page.get_by_role("button", name="Save task").click()
    expect(page.get_by_role("listitem")).to_have_text(["Learn Git"])


def test_task_board_heading_is_visible(page: Page, app_url):
    page.goto(app_url)
    expect(page.get_by_role("heading", name="Task Board")).to_be_visible()


def test_blank_task_is_ignored(page: Page, app_url):
    page.goto(app_url)
    page.get_by_label("New task").fill("   ")
    page.get_by_role("button", name="Save task").click()
    page.get_by_label("New task").fill("Learn Git")
    page.get_by_role("button", name="Save task").click()
    expect(page.get_by_role("listitem")).to_have_text(["Learn Git"])


def test_tasks_are_listed_in_order(page: Page, app_url):
    page.goto(app_url)
    page.get_by_label("New task").fill("First")
    page.get_by_role("button", name="Save task").click()
    page.get_by_label("New task").fill("Second")
    page.get_by_role("button", name="Save task").click()
    expect(page.get_by_role("listitem")).to_have_text(["First", "Second"])


def test_task_count_goes_up(page: Page, app_url):
    page.goto(app_url)
    expect(page.get_by_text("Tasks: 0")).to_be_visible()
    page.get_by_label("New task").fill("Learn Git")
    page.get_by_role("button", name="Save task").click()
    expect(page.get_by_text("Tasks: 1")).to_be_visible()


def test_clear_tasks_empties_the_board(page: Page, app_url):
    page.goto(app_url)
    for title in ["One", "Two", "Three"]:
        page.get_by_label("New task").fill(title)
        page.get_by_role("button", name="Save task").click()
    expect(page.get_by_text("Tasks: 3")).to_be_visible()
    page.get_by_role("button", name="Clear tasks").click()
    expect(page.get_by_text("Tasks: 0")).to_be_visible()
    expect(page.get_by_role("listitem")).to_have_count(0)


def test_html_in_task_is_shown_as_text(page: Page, app_url):
    page.goto(app_url)
    page.get_by_label("New task").fill("<h1>Hello</h1>")
    page.get_by_role("button", name="Save task").click()
    expect(page.get_by_role("listitem")).to_have_text(["<h1>Hello</h1>"])
    expect(page.locator("li h1")).to_have_count(0)
    expect(page.get_by_role("heading", name="Hello")).to_have_count(0)
