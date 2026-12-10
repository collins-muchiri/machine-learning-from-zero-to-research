from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def test_module_15_has_ten_lessons_and_all_support_pages() -> None:
    index = (DOCS / "module-15" / "index.md").read_text(encoding="utf-8")
    lessons = (
        (DOCS / "module-15" / "lessons-01-05.md").read_text(encoding="utf-8")
        + (DOCS / "module-15" / "lessons-06-10.md").read_text(encoding="utf-8")
    )
    assert "Lessons | 10" in index
    for lesson in range(1, 11):
        assert f"Lesson {lesson:02d}" in lessons
    for page in ("worked-examples.md", "exercises-solutions.md", "case-study.md", "assessment.md", "project.md", "references.md"):
        assert (DOCS / "module-15" / page).is_file()


def test_module_16_has_ten_lessons_and_all_support_pages() -> None:
    index = (DOCS / "module-16" / "index.md").read_text(encoding="utf-8")
    lessons = (
        (DOCS / "module-16" / "lessons-01-05.md").read_text(encoding="utf-8")
        + (DOCS / "module-16" / "lessons-06-10.md").read_text(encoding="utf-8")
    )
    assert "Lessons | 10" in index
    for phrase in ("Text normalisation", "Vocabulary", "recurrent", "Long short-term", "Language modelling", "Attention", "Transformer", "Document classification", "Information retrieval", "Responsible language"):
        assert phrase.lower() in lessons.lower()
    for page in ("worked-examples.md", "exercises-solutions.md", "case-study.md", "assessment.md", "project.md", "references.md"):
        assert (DOCS / "module-16" / page).is_file()


def test_six_new_notebooks_are_registered_as_files() -> None:
    for number in range(43, 49):
        assert list((ROOT / "notebooks").glob(f"{number}_*.ipynb"))



def test_published_curriculum_counts_and_status_are_current() -> None:
    homepage = (DOCS / "index.md").read_text(encoding="utf-8")
    development = (DOCS / "curriculum" / "development-status.md").read_text(encoding="utf-8")
    for expected in (
        "<strong>17</strong><span>published modules",
        "<strong>185</strong><span>sequenced lessons",
        "<strong>50</strong><span>executable notebooks",
    ):
        assert expected in homepage
    assert "Modules 00–16 have published teaching packages" in homepage
    assert "185 sequenced lessons and 50 executable course notebooks" in development
    assert "| 15 | Computer Vision | Teaching package published |" in development
    assert "| 16 | Sequence Models and Natural Language Processing | Teaching package published |" in development
    for module in (15, 16):
        module_index = (DOCS / f"module-{module}" / "index.md").read_text(encoding="utf-8")
        assert "Teaching status:** Published." in module_index


def test_modules_15_and_16_are_nested_under_deep_learning_navigation() -> None:
    config = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    start = config.index("      - Deep learning (Modules 14–20):")
    end = config.index("      - Future curriculum outlines:", start)
    deep_learning = config[start:end]

    for module in (15, 16):
        assert f"          - Module {module}:" in deep_learning
        assert config.count(f"module-{module}/index.md") == 1
        assert f"\n  - Module {module}:" not in config
