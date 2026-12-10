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
