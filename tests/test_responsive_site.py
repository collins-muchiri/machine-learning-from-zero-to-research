"""Browser-based responsive checks for the published MkDocs website."""

from __future__ import annotations

import os
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

if os.environ.get("RUN_RESPONSIVE_BROWSER_TESTS") != "1":
    pytest.skip("Set RUN_RESPONSIVE_BROWSER_TESTS=1 to run browser checks.", allow_module_level=True)

try:
    from playwright.sync_api import Browser, sync_playwright
except ImportError:
    pytest.skip("Install requirements-browser-tests.txt to run browser checks.", allow_module_level=True)

SITE_DIR = Path(os.environ.get("COURSE_SITE_DIR", "/tmp/course-site")).resolve()
SITE_PATHS = (
    "/",
    "/module-10/",
    "/module-10/lessons/",
    "/visual-learning-gallery/",
    "/resources/",
    "/citation-audit/",
    "/module-00/references/",
    "/module-03/references/",
    "/module-04/references/",
    "/module-09/references/",
    "/module-10/references/",
    "/module-11/",
    "/module-11/lessons/",
    "/module-11/references/",
    "/module-12/",
    "/module-12/lessons/",
    "/module-12/references/",
    "/module-13/",
    "/module-13/lessons/",
    "/module-13/references/",
    "/module-14/",
    "/module-14/lessons/",
    "/module-14/references/",
    "/module-17/",
    "/module-17/lessons-01-05/",
    "/module-17/lessons-06-10/",
    "/module-17/worked-examples/",
    "/module-17/exercises-solutions/",
    "/module-17/case-study/",
    "/module-17/assessment/",
    "/module-17/project/",
    "/module-17/references/",
)
VIEWPORTS = (
    (320, 568),   # narrow legacy phone
    (360, 800),   # compact Android phone
    (375, 667),   # small iPhone portrait
    (390, 844),   # modern phone portrait
    (430, 932),   # large phone portrait
    (568, 320),   # compact phone landscape
    (667, 375),   # phone landscape
    (768, 1024),  # tablet portrait
    (820, 1180),  # large tablet portrait
    (1024, 768),  # tablet landscape / small laptop
    (1180, 820),  # large tablet landscape
    (1280, 720),  # standard laptop
    (1366, 768),  # common laptop
    (1440, 900),  # desktop
    (1920, 1080), # full HD desktop
    (2560, 1440), # wide desktop
)


@pytest.fixture(scope="session")
def course_site_url():
    """Serve the strict MkDocs build on an ephemeral local port."""
    if not SITE_DIR.is_dir():
        pytest.fail(f"Built MkDocs site not found at {SITE_DIR}; run mkdocs build first.")

    handler = partial(SimpleHTTPRequestHandler, directory=str(SITE_DIR))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    host, port = server.server_address
    try:
        yield f"http://{host}:{port}"
    finally:
        server.shutdown()
        thread.join(timeout=5)
        server.server_close()


@pytest.fixture(scope="session")
def chromium() -> Browser:
    """Launch one headless Chromium instance for the viewport matrix."""
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        yield browser
        browser.close()


@pytest.mark.parametrize("path", SITE_PATHS)
@pytest.mark.parametrize(("width", "height"), VIEWPORTS)
def test_course_pages_fit_phone_tablet_and_desktop_viewports(
    chromium: Browser,
    course_site_url: str,
    path: str,
    width: int,
    height: int,
):
    """Check that representative course pages do not overflow at target sizes."""
    context = chromium.new_context(
        viewport={"width": width, "height": height},
        device_scale_factor=1,
        is_mobile=width <= 430,
        has_touch=width <= 430,
    )
    page = context.new_page()
    response = page.goto(f"{course_site_url}{path}", wait_until="domcontentloaded")
    assert response is not None and response.status == 200, f"{path} did not load at {width}px"
    page.locator(".md-content").wait_for()

    metrics = page.evaluate(
        """() => {
          const content = document.querySelector(".md-content");
          const typeset = document.querySelector(".md-typeset");
          const contentRect = content.getBoundingClientRect();
          const overflowingImages = [...document.querySelectorAll(".md-typeset img")]
            .filter((image) => image.getBoundingClientRect().right > document.documentElement.clientWidth + 1)
            .map((image) => image.getAttribute("src"));
          const overflowingTable = document.querySelector(".md-typeset table:not([class])");
          const tableAncestors = [];
          let ancestor = overflowingTable;
          while (ancestor && tableAncestors.length < 10) {
            const rect = ancestor.getBoundingClientRect();
            const style = getComputedStyle(ancestor);
            tableAncestors.push({
              tag: ancestor.tagName,
              className: typeof ancestor.className === "string" ? ancestor.className : "",
              left: Math.round(rect.left * 100) / 100,
              right: Math.round(rect.right * 100) / 100,
              width: Math.round(rect.width * 100) / 100,
              clientWidth: ancestor.clientWidth,
              scrollWidth: ancestor.scrollWidth,
              overflowX: style.overflowX,
              boxSizing: style.boxSizing,
              paddingLeft: style.paddingLeft,
              paddingRight: style.paddingRight,
              marginLeft: style.marginLeft,
              marginRight: style.marginRight
            });
            ancestor = ancestor.parentElement;
          }
          const overflowingElements = [...document.querySelectorAll("body *")]
            .map((element) => {
              const rect = element.getBoundingClientRect();
              const style = getComputedStyle(element);
              return {
                tag: element.tagName,
                id: element.id,
                className: typeof element.className === "string" ? element.className : "",
                left: Math.round(rect.left * 100) / 100,
                right: Math.round(rect.right * 100) / 100,
                width: Math.round(rect.width * 100) / 100,
                scrollWidth: element.scrollWidth,
                clientWidth: element.clientWidth,
                overflowX: style.overflowX,
                position: style.position
              };
            })
            .filter((element) => element.width > 0 && element.right > document.documentElement.clientWidth + 1)
            .sort((a, b) => b.right - a.right)
            .slice(0, 20);
          return {
            viewportWidth: window.innerWidth,
            viewportClientWidth: document.documentElement.clientWidth,
            bodyRect: {
              width: document.body.getBoundingClientRect().width,
              right: document.body.getBoundingClientRect().right
            },
            overflowingElements,
            tableAncestors,
            documentWidth: document.documentElement.scrollWidth,
            bodyWidth: document.body.getBoundingClientRect().width,
            contentLeft: contentRect.left,
            contentRight: contentRect.right,
            textSize: Number.parseFloat(getComputedStyle(typeset).fontSize),
            viewportMeta: document.querySelector('meta[name="viewport"]')?.content ?? "",
            overflowingImages
          };
        }"""
    )

    assert metrics["documentWidth"] <= width + 1, (
        f"{path} has horizontal page overflow at {width}x{height}: {metrics}"
    )
    assert metrics["bodyWidth"] <= width + 1, (
        f"{path} body exceeds viewport at {width}x{height}: {metrics}"
    )
    assert metrics["contentLeft"] >= -1, f"{path} content starts off-screen: {metrics}"
    assert metrics["contentRight"] <= width + 1, f"{path} content exceeds viewport: {metrics}"
    assert metrics["textSize"] >= 15.5, f"{path} body text is too small: {metrics}"
    assert "width=device-width" in metrics["viewportMeta"], metrics["viewportMeta"]
    assert not metrics["overflowingImages"], (
        f"{path} contains images wider than the viewport: {metrics['overflowingImages']}"
    )

    context.close()
