import argparse

from playwright.sync_api import sync_playwright
from staticbox import Box


EXAMPLE_URL = "https://example.com/"


def main():
    parser = argparse.ArgumentParser(description="Open Example Domain or find its existing tab.")
    parser.add_argument("mode", choices=("open", "resume"))
    args = parser.parse_args()

    with sync_playwright() as playwright:
        browser = Box().connect(playwright)
        context = browser.contexts[0]
        if args.mode == "open":
            page = context.new_page()
            page.goto(EXAMPLE_URL, wait_until="domcontentloaded")
        else:
            page = next((tab for tab in context.pages if tab.url == EXAMPLE_URL), None)
            if page is None:
                parser.error("Example Domain is missing. Run `python reconnect.py open` first.")

        print(f"{page.url} | {page.title()}")


if __name__ == "__main__":
    main()
