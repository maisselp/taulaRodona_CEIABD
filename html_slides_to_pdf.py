"""Reusable tool to export any horizontal/reveal HTML slide presentation to a 16:9 PDF."""

import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright

DEFAULT_VENV_HINT = r"C:\Users\mj.lozanoperez\.venvs\taula-rodona\Scripts\python.exe"


def build_export_css(width: int, height: int, slide_selector: str) -> str:
    """Build print CSS that turns horizontal/animated slides into 16:9 PDF pages."""
    return f"""
@page {{
  size: {width}px {height}px;
  margin: 0;
}}
html, body {{
  width: {width}px !important;
  height: auto !important;
  overflow: visible !important;
  background: #ffffff !important;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}}
.hud-top,
.hud-bottom,
.carousel-modal,
.nav-dots,
.nav-arrows {{
  display: none !important;
}}
.slides-viewport {{
  display: block !important;
  width: {width}px !important;
  height: auto !important;
  overflow: visible !important;
  scroll-snap-type: none !important;
}}
{slide_selector} {{
  width: {width}px !important;
  min-width: {width}px !important;
  height: {height}px !important;
  min-height: {height}px !important;
  max-height: {height}px !important;
  padding: 28px 48px !important;
  overflow: hidden !important;
  display: flex !important;
  flex-direction: column !important;
  justify-content: center !important;
  page-break-after: always !important;
  break-after: page !important;
}}
{slide_selector}:last-of-type {{
  page-break-after: auto !important;
  break-after: auto !important;
}}
.reveal-item {{
  opacity: 1 !important;
  transform: none !important;
  filter: none !important;
  pointer-events: auto !important;
}}
"""


def export_html_to_pdf(
    input_html: Path,
    output_pdf: Path,
    base_url: str = "",
    width: int = 1280,
    height: int = 720,
    slide_selector: str = "section.slide",
) -> None:
    """Render an HTML presentation file to a widescreen PDF with preserved links."""
    css = build_export_css(width, height, slide_selector)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": width, "height": height})
        page.goto(input_html.resolve().as_uri(), wait_until="networkidle")
        page.evaluate("() => document.fonts.ready")

        if base_url:
            normalized_base = base_url if base_url.endswith("/") else f"{base_url}/"
            page.evaluate(
                """(baseUrl) => {
                  document.querySelectorAll('a[href]').forEach((a) => {
                    const raw = a.getAttribute('href') || '';
                    if (!raw.startsWith('http') && !raw.startsWith('#') && !raw.startsWith('mailto:')) {
                      a.setAttribute('href', baseUrl + raw.replace(/^\\.?\\//, ''));
                    }
                  });
                }""",
                normalized_base,
            )

        page.add_style_tag(content=css)
        page.wait_for_timeout(400)

        page.pdf(
            path=str(output_pdf.resolve()),
            width=f"{width}px",
            height=f"{height}px",
            print_background=True,
            prefer_css_page_size=True,
            margin={"top": "0px", "right": "0px", "bottom": "0px", "left": "0px"},
        )
        browser.close()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Converteix una presentació HTML en un PDF 16:9 conservant enllaços i disseny."
    )
    parser.add_argument(
        "input_html",
        nargs="?",
        default="index.html",
        help="Fitxer HTML d'entrada (per defecte: index.html)",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="",
        help="Fitxer PDF d'eixida (per defecte: mateix nom que l'HTML amb extensió .pdf)",
    )
    parser.add_argument(
        "--base-url",
        default="",
        help="URL base opcional per convertir enllaços relatius en absoluts (ex: https://usuari.github.io/repo/)",
    )
    parser.add_argument("--width", type=int, default=1280, help="Amplada en px (per defecte: 1280)")
    parser.add_argument("--height", type=int, default=720, help="Alçada en px (per defecte: 720)")
    parser.add_argument(
        "--slide-selector",
        default="section.slide",
        help="Selector CSS de cada diapositiva (per defecte: section.slide)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    input_path = Path(args.input_html)
    if not input_path.exists():
        raise FileNotFoundError(f"No s'ha trobat el fitxer HTML: {input_path}")

    output_path = Path(args.output) if args.output else input_path.with_suffix(".pdf")
    export_html_to_pdf(
        input_html=input_path,
        output_pdf=output_path,
        base_url=args.base_url,
        width=args.width,
        height=args.height,
        slide_selector=args.slide_selector,
    )
    print(f"PDF generat correctament: {output_path} ({output_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
