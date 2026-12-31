# packages: playwright
# task: browser automation with Playwright
from playwright.sync_api import expect, sync_playwright

PAGE = """
<title>Todo</title>
<input placeholder="New item"><button>Add</button><ul></ul>
<script>
document.querySelector('button').onclick = () => {
  const li = document.createElement('li');
  li.textContent = document.querySelector('input').value;
  document.querySelector('ul').appendChild(li);
};
</script>
"""

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(viewport={"width": 1024, "height": 768})
    page = context.new_page()
    page.route("http://app.test/**", lambda route: route.fulfill(body=PAGE, content_type="text/html"))
    page.goto("http://app.test/")

    for item in ["milk", "eggs"]:
        page.get_by_placeholder("New item").fill(item)
        page.get_by_role("button", name="Add").click()

    expect(page.get_by_role("listitem")).to_have_count(2)
    print(page.title())
    print(page.locator("li").all_inner_texts())
    page.screenshot(path="todo.png", full_page=True)
    page.pdf(path="todo.pdf")
    print(page.evaluate("document.querySelectorAll('li').length"))
    context.close()
    browser.close()
