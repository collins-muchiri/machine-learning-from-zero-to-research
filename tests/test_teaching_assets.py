from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def test_published_modules_have_complete_navigation_pages():
    for number in range(9):
        module = DOCS / f"module-{number:02d}"
        required = [
            "index.md",
            "lessons.md",
            "worked-examples.md",
            "case-study.md",
            "assessment.md",
            "exercises-solutions.md",
        ]
        required.append("portfolio.md" if number == 0 else "project.md")

        missing = [name for name in required if not (module / name).is_file()]
        assert not missing, f"Module {number:02d} is missing: {missing}"


def test_each_published_module_has_a_diagram_and_accessible_chart():
    for number in range(9):
        lesson_path = DOCS / f"module-{number:02d}" / "lessons.md"
        text = lesson_path.read_text(encoding="utf-8")

        assert "~~~mermaid" in text, f"Module {number:02d} is missing a Mermaid concept map"
        images = re.findall(r"!\[([^\]]+)\]\(([^)]+\.svg)\)", text)
        assert images, f"Module {number:02d} is missing an SVG chart"
        assert all(alt.strip() for alt, _ in images), f"Module {number:02d} has a chart without alt text"

        for _, relative_path in images:
            asset_path = (lesson_path.parent / relative_path).resolve()
            assert asset_path.is_file(), f"Missing visual asset: {asset_path}"


def test_all_worked_example_pages_include_step_by_step_walkthroughs():
    for number in range(9):
        path = DOCS / f"module-{number:02d}" / "worked-examples.md"
        text = path.read_text(encoding="utf-8")
        assert "## Complete worked walkthroughs" in text, (
            f"Module {number:02d} needs complete worked walkthroughs"
        )


def test_visual_learning_gallery_covers_all_published_modules():
    gallery = DOCS / "visual-learning-gallery.md"
    assert gallery.is_file()
    text = gallery.read_text(encoding="utf-8")

    for number in range(9):
        module = f"Module {number:02d}:"
        assert module in text, f"Visual gallery is missing {module}"


def test_course_navigation_uses_clear_published_and_future_groups():
    config_text = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    assert "Foundations (Modules 00–05)" in config_text
    assert "Classical ML (Modules 06–08)" in config_text
    assert "Future curriculum outlines" in config_text
    assert "visual-learning-gallery.md" in config_text


def test_module_00_exercise_page_is_linked_from_its_landing_page():
    index_text = (DOCS / "module-00" / "index.md").read_text(encoding="utf-8")
    assert "exercises-solutions.md" in index_text
    assert (DOCS / "module-00" / "exercises-solutions.md").is_file()


def test_course_homepage_gallery_and_responsive_theme_are_integrated():
    stylesheet = DOCS / "stylesheets" / "extra.css"
    homepage = DOCS / "index.md"
    gallery = DOCS / "visual-learning-gallery.md"
    mkdocs = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")

    assert stylesheet.is_file()
    css = stylesheet.read_text(encoding="utf-8")
    for marker in [
        ".course-hero",
        ".course-stats",
        ".visual-learning-card",
        ".module-path-nav",
        "@media (max-width: 700px)",
        "@media (prefers-reduced-motion: reduce)",
        ":focus-visible",
    ]:
        assert marker in css, f"Missing UI styling: {marker}"

    assert "extra_css:" in mkdocs and "stylesheets/extra.css" in mkdocs
    assert "course-hero" in homepage.read_text(encoding="utf-8")
    gallery_text = gallery.read_text(encoding="utf-8")
    assert gallery_text.count('class="visual-learning-card"') == 9


def test_module_overview_and_lesson_pages_have_next_previous_navigation():
    for number in range(9):
        for filename in ["index.md", "lessons.md"]:
            path = DOCS / f"module-{number:02d}" / filename
            text = path.read_text(encoding="utf-8")
            assert "## Continue through the course" in text, (
                f"{path} is missing the course navigation block"
            )
            assert 'class="module-path-nav"' in text, (
                f"{path} is missing the styled navigation component"
            )

def test_modules_05_and_06_have_a_worked_example_in_every_lesson():
    for number in [5, 6]:
        path = DOCS / f"module-{number:02d}" / "lessons.md"
        text = path.read_text(encoding="utf-8")
        assert text.count("**Worked example**") == 12, (
            f"Module {number:02d} should have one worked example for each of its 12 lessons"
        )

    module06 = (DOCS / "module-06" / "lessons.md").read_text(encoding="utf-8")
    assert module06.count('??? question "Check your understanding"') == 11
