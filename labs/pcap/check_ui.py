"""GitHub runner smoke test using only the seven synthetic practice frames."""
import os
import shutil
import subprocess
import sys
import tempfile
from playwright.sync_api import sync_playwright, expect


def check(url):
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=shutil.which("google-chrome"))
        page = browser.new_page()
        page.set_default_timeout(15000)
        failures = []
        page.on("pageerror", lambda exc: failures.append(str(exc)))
        page.goto(url)
        page.locator("#cards button").first.click()
        with page.expect_file_chooser() as picker:
            page.click("#open")
        picker.value.set_files("practice.pcap")
        expect(page.locator("#timing")).to_contain_text("443", timeout=20000)
        page.locator("#shortcuts").get_by_text("SYN", exact=True).click()
        expect(page.locator("#count")).to_contain_text("3 matching frames")
        page.locator("#rows button").first.click()
        expect(page.locator("#rows button").first).to_have_text("Remove")
        page.locator("nav").get_by_text("Logs").click()
        expect(page.locator("#logcount")).to_contain_text("0 indexed records")
        with page.expect_file_chooser() as picker:
            page.click("#addlog")
        picker.value.set_files("practice-alerts.jsonl")
        expect(page.locator("#status")).to_contain_text("3 records added")
        expect(page.locator("#logrows")).to_contain_text("Frame conflict")
        page.locator("nav").get_by_text("Workbook").click()
        page.locator("#notes textarea").first.fill("Synthetic QA case")
        page.click("#save")
        expect(page.locator("#status")).to_contain_text("saved locally")
        page.locator("nav").get_by_text("Report").click()
        expect(page.locator("#paper")).to_contain_text("Synthetic QA case")
        expect(page.locator("#paper")).to_contain_text("#5")
        for selector in ("#reportmap", "#reportnames"):
            page.locator(selector).evaluate("img => img.decode()")
        assert page.pdf().startswith(b"%PDF")
        for selector, extension in [("#word", ".docx"), ("#json", ".json")]:
            with page.expect_download() as downloaded:
                page.click(selector)
            assert downloaded.value.suggested_filename.endswith(extension)
            assert downloaded.value.failure() is None
        assert not failures, failures
        browser.close()
        print("Browser import, filtering, citations, logs, report and exports passed")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as home:
        server = subprocess.Popen([sys.executable, "lab.py", "--no-browser"],
                                  stdout=subprocess.PIPE, text=True, env=dict(os.environ, HOME=home))
        try:
            check(server.stdout.readline().strip())
        finally:
            server.terminate()
            server.wait()
