"""Generate 1-page vector PDF and high-DPI PNG from guia-assistents.html."""

from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
HTML_PATH = ROOT / "guia-assistents.html"
PDF_PATH = ROOT / "Ubicacio-Parking-Restauracio.pdf"
PNG_PATH = ROOT / "Ubicacio-Parking-Restauracio.png"


def launch_browser(p):
    """Launch Playwright bundled headless Chromium."""
    return p.chromium.launch(headless=True)


def main() -> None:
    """Render guia-assistents.html into a single-page A4 vector PDF and 2x PNG."""
    url = f"{HTML_PATH.as_uri()}?export=1"
    with sync_playwright() as p:
        browser = launch_browser(p)
        context = browser.new_context(
            viewport={"width": 1120, "height": 1400},
            device_scale_factor=2,
        )
        page = context.new_page()
        page.goto(url, wait_until="networkidle")
        page.evaluate("() => document.fonts.ready")
        page.wait_for_timeout(400)

        pdf_target = PDF_PATH
        try:
            page.pdf(
                path=str(pdf_target),
                format="A4",
                print_background=True,
                prefer_css_page_size=True,
                margin={"top": "6mm", "right": "6mm", "bottom": "6mm", "left": "6mm"},
            )
        except PermissionError:
            pdf_target = ROOT / "Ubicacio-Parking-Restauracio-actualitzat.pdf"
            page.pdf(
                path=str(pdf_target),
                format="A4",
                print_background=True,
                prefer_css_page_size=True,
                margin={"top": "6mm", "right": "6mm", "bottom": "6mm", "left": "6mm"},
            )

        sheet = page.locator(".page-sheet")
        sheet.screenshot(path=str(PNG_PATH), animations="disabled")

        browser.close()

    print(f"PDF generat: {pdf_target.name} ({pdf_target.stat().st_size} bytes)")
    print(f"PNG generat: {PNG_PATH.name} ({PNG_PATH.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
