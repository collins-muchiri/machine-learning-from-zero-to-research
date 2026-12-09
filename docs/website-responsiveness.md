# Responsive website layout

The learning site uses a fluid content container rather than a fixed page width. The layout is designed to keep lesson text readable while allowing wide technical material to remain accessible on smaller screens.

## Layout rules

- The main content area can use the available screen width and is capped at 1,200px on large displays.
- Long-form paragraphs and list items are limited to approximately 78 characters per line.
- Base reading text is 16px with generous line spacing.
- Images scale to the width of their content container.
- Code blocks and data tables scroll horizontally within their own containers instead of widening the whole page.
- Navigation and course cards collapse using the MkDocs Material responsive navigation at small widths.
- The stylesheet defines phone, tablet and desktop ranges, including a separate tablet breakpoint.

## Browser verification matrix

The automated Chromium suite in tests/test_responsive_site.py builds and serves the real MkDocs output, then checks the home page, Module 10 overview and lessons, Module 11 overview, lessons and references, Module 12 overview, lessons and references, visual gallery, resources, the citation audit and representative module reference pages. The Module 12 routes are part of the in-review candidate. The current suite checks 17 pages across 16 viewports (272 page/viewport combinations). It tests these representative viewport sizes:

| Device class | Widths and heights (CSS pixels) |
|---|---|
| Narrow and compact phones | 320×568, 360×800, 375×667 |
| Standard and large phones | 390×844, 430×932 |
| Phone landscape | 568×320, 667×375 |
| Tablet portrait | 768×1024, 820×1180 |
| Tablet landscape | 1024×768, 1180×820 |
| Laptop | 1280×720, 1366×768 |
| Desktop and wide desktop | 1440×900, 1920×1080, 2560×1440 |

For each page and viewport, the test checks successful page loading, viewport metadata, document and content widths, image overflow and minimum reading text size. This is a representative automated matrix, not a claim that every physical device or browser has been exhaustively tested.

## Manual release checks

Before a major website release, also inspect at least one real iOS or Android browser, tablet orientation changes, keyboard navigation, browser zoom at 200%, reduced-motion preferences and print layout. Verify that wide equations, code and tables can be scrolled without forcing horizontal scrolling on the entire page.
