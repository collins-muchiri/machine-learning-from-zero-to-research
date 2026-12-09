from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def test_published_modules_have_complete_navigation_pages():
    for number in range(12):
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
    for number in range(11):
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
    for number in range(11):
        path = DOCS / f"module-{number:02d}" / "worked-examples.md"
        text = path.read_text(encoding="utf-8")
        assert "## Complete worked walkthroughs" in text, (
            f"Module {number:02d} needs complete worked walkthroughs"
        )


def test_visual_learning_gallery_covers_all_published_modules():
    gallery = DOCS / "visual-learning-gallery.md"
    assert gallery.is_file()
    text = gallery.read_text(encoding="utf-8")

    for number in range(11):
        module = f"Module {number:02d}:"
        assert module in text, f"Visual gallery is missing {module}"


def test_course_navigation_uses_clear_published_and_future_groups():
    config_text = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    assert "Foundations (Modules 00–05)" in config_text
    assert "Classical ML (Modules 06–13)" in config_text
    assert "Deep learning (Modules 14–20)" in config_text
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
    assert gallery_text.count('class="visual-learning-card"') == 13


def test_module_overview_and_lesson_pages_have_next_previous_navigation():
    for number in range(11):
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


def _lesson_sections(module_number):
    lesson_path = DOCS / f"module-{module_number:02d}" / "lessons.md"
    text = lesson_path.read_text(encoding="utf-8")
    headings = list(
        re.finditer(
            r"^#{2,4}\s+Lesson\s+\d+[^\n]*",
            text,
            re.MULTILINE,
        )
    )
    return [
        text[
            match.start():
            headings[index + 1].start() if index + 1 < len(headings) else len(text)
        ]
        for index, match in enumerate(headings)
    ]


def test_every_published_lesson_teaches_demonstrates_and_checks_the_concept():
    total_lessons = 0
    for number in range(11):
        sections = _lesson_sections(number)
        assert sections, f"Module {number:02d} has no lesson sections"
        total_lessons += len(sections)
        for index, section in enumerate(sections, start=1):
            assert re.search(r"\bworked example\b", section, re.IGNORECASE), (
                f"Module {number:02d}, lesson {index} needs a worked example"
            )
            assert re.search(
                r"\bactivity\b|\bpractical task\b|\bpractical activity\b|\bguided practice\b",
                section,
                re.IGNORECASE,
            ), f"Module {number:02d}, lesson {index} needs a learner activity"
            assert re.search(
                r"\bcheck your understanding\b|\bknowledge check\b|\*\*check:\*\*",
                section,
                re.IGNORECASE,
            ), f"Module {number:02d}, lesson {index} needs a knowledge check"
    assert total_lessons == 123


def test_beginner_learning_guide_is_linked_from_all_published_modules():
    guide = DOCS / "beginner-learning-guide.md"
    assert guide.is_file()
    mkdocs = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    study_guide = (DOCS / "study-guide.md").read_text(encoding="utf-8")
    assert "beginner-learning-guide.md" in mkdocs
    assert "beginner-learning-guide.md" in study_guide

    for number in range(11):
        module = DOCS / f"module-{number:02d}"
        assert "beginner-learning-guide.md" in (module / "index.md").read_text(encoding="utf-8")
        assert "beginner-learning-guide.md" in (module / "lessons.md").read_text(encoding="utf-8")


def test_module03_function_families_explains_origin_and_recognition():
    lesson = (DOCS / "module-03" / "lessons.md").read_text(encoding="utf-8")
    section_start = lesson.index("### 1.2 Function families")
    section_end = lesson.index("### 1.3 Limits", section_start)
    section = lesson[section_start:section_end]

    for phrase in [
        "Why do these families exist?",
        "Where do the formulas come from?",
        "Derivation from a simple situation",
        "How to identify it",
        "Try identifying the function form",
        "Compare the families at a glance",
    ]:
        assert phrase in section, f"Function-family lesson is missing: {phrase}"

    assert "module-03-function-families.svg" in section
    assert (DOCS / "assets" / "learning" / "module-03-function-families.svg").is_file()


def test_beginner_guide_function_family_link_uses_the_documented_heading():
    guide = (DOCS / "beginner-learning-guide.md").read_text(encoding="utf-8")
    lesson = (DOCS / "module-03" / "lessons.md").read_text(encoding="utf-8")
    assert "module-03/lessons.md#12-function-families-what-they-mean-and-how-to-recognise-them" in guide
    assert "### 1.2 Function families: what they mean and how to recognise them" in lesson
