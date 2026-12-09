import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs" / "module-12"
NOTEBOOKS = [
    ROOT / "notebooks" / "34_feature_types_missingness_and_encoding.ipynb",
    ROOT / "notebooks" / "35_transformations_interactions_and_temporal_features.ipynb",
    ROOT / "notebooks" / "36_pipelines_embeddings_drift_and_manifests.ipynb",
]


def test_module_12_has_complete_teaching_documents() -> None:
    required = [
        "index.md",
        "lessons.md",
        "worked-examples.md",
        "exercises-solutions.md",
        "case-study.md",
        "assessment.md",
        "project.md",
        "references.md",
    ]
    assert all((DOCS / name).is_file() for name in required)


def test_all_ten_lessons_include_practice_and_a_knowledge_check() -> None:
    text = (DOCS / "lessons.md").read_text(encoding="utf-8")
    sections = re.split(r"(?=^## Lesson \d+:)", text, flags=re.MULTILINE)[1:]
    assert len(sections) == 10
    for number, section in enumerate(sections, start=1):
        assert "### Learning objectives" in section, number
        assert "### Guided activity" in section, number
        assert "### Knowledge check" in section, number


def test_notebooks_have_metadata_comments_assertions_and_docstrings() -> None:
    for path in NOTEBOOKS:
        notebook = json.loads(path.read_text(encoding="utf-8"))
        markdown = "\n".join(
            "".join(cell.get("source", []))
            for cell in notebook["cells"]
            if cell["cell_type"] == "markdown"
        )
        source = "\n".join(
            "".join(cell.get("source", []))
            for cell in notebook["cells"]
            if cell["cell_type"] == "code"
        )
        assert "**Purpose:**" in markdown, path.name
        assert "**Requirements:**" in markdown, path.name
        assert "assert " in source, path.name
        assert "#" in source, path.name
        assert "import " in source, path.name


def test_course_navigation_includes_module_12() -> None:
    config = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    assert "Module 12:" in config
    assert "module-12/lessons.md" in config
    assert "module-12/references.md" in config
