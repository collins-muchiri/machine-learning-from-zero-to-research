"""Strict documentation checks for the Module 10 teaching package."""

import ast
import io
import json
import re
import tokenize
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs" / "module-10"
NOTEBOOKS = [
    ROOT / "notebooks" / "28_likelihood_and_mle.ipynb",
    ROOT / "notebooks" / "29_bayesian_updating.ipynb",
    ROOT / "notebooks" / "30_calibration_and_conformal.ipynb",
]


def test_module_10_has_all_required_teaching_documents():
    """Ensure the lesson, practice, case and assessment pages exist."""
    required = ["index.md", "lessons.md", "worked-examples.md",
                "exercises-solutions.md", "case-study.md", "assessment.md", "project.md"]
    assert all((DOCS / name).is_file() for name in required)


def test_each_lesson_has_explanation_example_activity_and_check():
    """Require a worked example, learner activity and check in all 12 lessons."""
    text = (DOCS / "lessons.md").read_text(encoding="utf-8")
    sections = re.split(r"(?=^## Lesson \d+\.)", text, flags=re.MULTILINE)[1:]
    assert len(sections) == 12
    for number, section in enumerate(sections, start=1):
        assert re.search(r"worked example", section, re.IGNORECASE), number
        assert "**Guided practice:**" in section, number
        assert "**Knowledge check:**" in section or "**Check:**" in section, number


def test_worked_examples_are_step_by_step():
    """Check the worked-example page identifies complete walkthroughs."""
    text = (DOCS / "worked-examples.md").read_text(encoding="utf-8")
    assert "## Complete worked walkthroughs" in text
    assert text.count("## Example ") >= 5


def test_each_notebook_has_purpose_requirements_docstrings_comments_and_assertions():
    """Check teaching metadata and executable code quality in each notebook."""
    for path in NOTEBOOKS:
        notebook = json.loads(path.read_text(encoding="utf-8"))
        markdown = "\n".join("".join(cell.get("source", [])) for cell in notebook["cells"] if cell["cell_type"] == "markdown")
        code_cells = ["".join(cell.get("source", [])) for cell in notebook["cells"] if cell["cell_type"] == "code"]
        assert "**Purpose:**" in markdown, path.name
        assert "**Requirements:**" in markdown, path.name
        source = "\n".join(code_cells)
        assert "assert " in source, path.name
        assert any(tok.type == tokenize.COMMENT for tok in tokenize.generate_tokens(io.StringIO(source).readline)), path.name
        tree = ast.parse(source)
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                assert ast.get_docstring(node), f"{path.name}: {node.name} needs a docstring"


def test_modules_10_to_14_are_marked_as_published():
    """Ensure the latest published packages are recorded accurately."""
    status = (ROOT / "docs" / "curriculum" / "development-status.md").read_text(encoding="utf-8")
    assert "| 10 | Advanced Statistical and Probabilistic Learning | Teaching package published |" in status
    assert "| 11 | Advanced Optimisation | Teaching package published |" in status
    assert "| 12 | Feature Engineering and Representation Learning | Teaching package published |" in status
    assert "| 13 | Causal Machine Learning | Teaching package published |" in status
    assert "| 14 | Neural Network Foundations | Teaching package published |" in status
    assert "Published through [pull request #19]" in status
    assert "pull request #22" in status
    assert "Modules 13 and 14 are not included in published counts until release." not in status
