"""Documentation, notebook and publication regression checks for Modules 13 to 16."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
NOTEBOOKS = ROOT / "notebooks"


def test_module_13_and_14_have_complete_teaching_packages():
    """Each published module must include the full course document set."""
    required = {
        "index.md", "lessons.md", "worked-examples.md",
        "exercises-solutions.md", "case-study.md", "assessment.md",
        "project.md", "references.md",
    }
    for number in (13, 14):
        module = DOCS / f"module-{number}" 
        assert required.issubset({path.name for path in module.glob("*.md")})


def test_each_new_lesson_has_objectives_practice_and_a_knowledge_check():
    """Require a learning objective, guided practice and check per lesson."""
    expected_counts = {13: 12, 14: 10}
    for number, expected in expected_counts.items():
        text = (DOCS / f"module-{number}" / "lessons.md").read_text(encoding="utf-8")
        sections = re.split(r"(?=^## Lesson \d+[:.])", text, flags=re.MULTILINE)[1:]
        assert len(sections) == expected
        for lesson_number, section in enumerate(sections, start=1):
            assert re.search(r"learning objectives", section, re.IGNORECASE), lesson_number
            assert re.search(r"guided (practice|activity)", section, re.IGNORECASE), lesson_number
            assert re.search(r"knowledge check", section, re.IGNORECASE), lesson_number


def test_new_notebooks_are_valid_clean_jupyter_documents():
    """Ensure all six candidate notebooks are valid and unexecuted in source."""
    names = [
        "37_potential_outcomes_and_confounding.ipynb",
        "38_propensity_scores_and_doubly_robust_estimation.ipynb",
        "39_quasi_experimental_designs.ipynb",
        "40_neurons_forward_pass_and_backpropagation.ipynb",
        "41_numpy_mlp_and_xor_classification.ipynb",
        "42_training_diagnostics_and_framework_comparison.ipynb",
    ]
    for name in names:
        notebook = json.loads((NOTEBOOKS / name).read_text(encoding="utf-8"))
        assert notebook["nbformat"] == 4
        assert notebook["metadata"]["kernelspec"]["name"] == "python3"
        assert len(notebook["cells"]) >= 5
        code_cells = [cell for cell in notebook["cells"] if cell["cell_type"] == "code"]
        assert code_cells
        assert all(cell["execution_count"] is None for cell in code_cells)
        assert all(not cell["outputs"] for cell in code_cells)


def test_causal_package_does_not_mislabel_binary_iv_wald_ratio():
    """The binary-IV Wald ratio has a complier/LATE interpretation."""
    init = (ROOT / "src" / "module13" / "__init__.py").read_text(encoding="utf-8")
    estimator = (ROOT / "src" / "module13" / "estimators.py").read_text(encoding="utf-8")
    notebook = (NOTEBOOKS / "39_quasi_experimental_designs.ipynb").read_text(encoding="utf-8")
    assert "wald_iv_late" in init
    assert "def wald_iv_late" in estimator
    assert "wald_iv_late" in notebook
    assert "wald_iv_ate" not in init + estimator + notebook


def test_neural_network_module_documents_its_synthetic_and_optional_framework_scope():
    """Keep the educational implementation and optional runtime explicit."""
    index = (DOCS / "module-14" / "index.md").read_text(encoding="utf-8")
    refs = (DOCS / "module-14" / "references.md").read_text(encoding="utf-8")
    assert "synthetic" in index.lower()
    assert "deep-learning" in index
    assert "BCEWithLogitsLoss" in refs

def test_homepage_reports_published_module_counts_and_release_status():
    """Keep the landing page consistent with the published curriculum registry."""
    home = (DOCS / "index.md").read_text(encoding="utf-8")
    assert "<strong>17</strong><span>published modules</span>" in home
    assert "<strong>185</strong><span>sequenced lessons</span>" in home
    assert "<strong>50</strong><span>executable notebooks</span>" in home
    assert "Module 13: Causal Machine Learning" in home
    assert "Module 14: Neural Network Foundations" in home
    assert "Module 13: Causal Machine Learning (in review)" not in home
    assert "Module 14: Neural Network Foundations (in review)" not in home
    assert "Modules 00–16 have published teaching packages" in home

    status = (DOCS / "curriculum" / "development-status.md").read_text(encoding="utf-8")
    assert "| 13 | Causal Machine Learning | Teaching package published |" in status
    assert "| 14 | Neural Network Foundations | Teaching package published |" in status

    for number in (12, 13, 14, 15, 16):
        index = (DOCS / f"module-{number}" / "index.md").read_text(encoding="utf-8")
        assert "Teaching status:** Published." in index
        assert "Teaching status:** In review." not in index
