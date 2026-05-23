from playwright.sync_api import sync_playwright

def apply_jobs(job_role):

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False,
            slow_mo=1000
        )

        page = browser.new_page()

        page.set_default_timeout(60000)

        try:

            # Open Google
            page.goto(
                "https://www.google.com",
                wait_until="domcontentloaded"
            )

            print("Google opened")

            page.wait_for_timeout(3000)

            # Search jobs
            search_text = f"{job_role} jobs"

            page.fill("textarea", search_text)

            page.keyboard.press("Enter")

            print("Searching jobs...")

            page.wait_for_timeout(5000)

            # Click any result
            try:

                page.locator("h3").first.click()

                print("Clicked first result")

            except:

                print("Could not click result")

            page.wait_for_timeout(5000)

            print("Automation Finished Successfully")

        except Exception as e:

            print("ERROR:", e)

        page.wait_for_timeout(5000)

        browser.close()