"""Export index.html as a 16:9 widescreen PDF preserving all text, layout, and live links."""

from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
HTML_PATH = ROOT / "index.html"
PDF_PATH = ROOT / "Presentacio-TaulaRodona-CEIABD.pdf"
BASE_URL = "https://maisselp.github.io/taulaRodona_CEIABD/"

EXPORT_CSS = """
@page {
  size: 1280px 720px;
  margin: 0;
}
html, body {
  width: 1280px !important;
  height: auto !important;
  overflow: visible !important;
  background: #ffffff !important;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}
.hud-top,
.hud-bottom,
.carousel-modal {
  display: none !important;
}
.slides-viewport {
  display: block !important;
  width: 1280px !important;
  height: auto !important;
  overflow: visible !important;
  scroll-snap-type: none !important;
}
section.slide {
  width: 1280px !important;
  min-width: 1280px !important;
  height: 720px !important;
  min-height: 720px !important;
  max-height: 720px !important;
  padding: 28px 48px !important;
  overflow: hidden !important;
  display: flex !important;
  flex-direction: column !important;
  justify-content: center !important;
  page-break-after: always !important;
  break-after: page !important;
}
section.slide:last-of-type {
  page-break-after: auto !important;
  break-after: auto !important;
}
.reveal-item {
  opacity: 1 !important;
  transform: none !important;
  filter: none !important;
  pointer-events: auto !important;
}
"""


def main() -> None:
    """Render index.html to a 7-page 16:9 widescreen PDF with live GitHub Pages links."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1280, "height": 720})
        page.goto(HTML_PATH.as_uri(), wait_until="networkidle")
        page.evaluate("() => document.fonts.ready")

        # Rewrite relative links to live GitHub Pages URLs so links work from any PDF viewer
        page.evaluate(
            """(baseUrl) => {
              document.querySelectorAll('a[href]').forEach((a) => {
                const raw = a.getAttribute('href') || '';
                if (!raw.startsWith('http') && !raw.startsWith('#') && !raw.startsWith('mailto:')) {
                  a.setAttribute('href', baseUrl + raw);
                }
              });
              // Make Slide 2 "Projectes" buttons clickable links in the PDF
              const davidBtn = document.querySelector('button[onclick="openCarouselModal()"]');
              if (davidBtn) {
                const a = document.createElement('a');
                a.className = davidBtn.className;
                a.href = baseUrl + 'carlet.html';
                a.innerHTML = davidBtn.innerHTML;
                a.style.textDecoration = 'none';
                davidBtn.replaceWith(a);
              }
              const joseBtn = document.querySelector('button[onclick="openTorrentModal()"]');
              if (joseBtn) {
                const a = document.createElement('a');
                a.className = joseBtn.className;
                a.href = baseUrl + 'torrent.html';
                a.innerHTML = joseBtn.innerHTML;
                a.style.textDecoration = 'none';
                joseBtn.replaceWith(a);
              }
              const luisBtn = document.querySelector('button[onclick="openMislataModal()"]');
              if (luisBtn) {
                const a = document.createElement('a');
                a.className = luisBtn.className;
                a.href = baseUrl + 'materials%20participants/Presentacion.html';
                a.innerHTML = luisBtn.innerHTML;
                a.style.textDecoration = 'none';
                luisBtn.replaceWith(a);
              }
            }""",
            BASE_URL,
        )

        page.add_style_tag(content=EXPORT_CSS)
        page.wait_for_timeout(400)

        page.pdf(
            path=str(PDF_PATH),
            width="1280px",
            height="720px",
            print_background=True,
            prefer_css_page_size=True,
            margin={"top": "0px", "right": "0px", "bottom": "0px", "left": "0px"},
        )
        browser.close()

    print(f"PDF generat: {PDF_PATH.name} ({PDF_PATH.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
