from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def test_module17_contains_ten_complete_lesson_sections():
    for lesson_file in ("lessons-01-05.md", "lessons-06-10.md"):
        content = (DOCS / "module-17" / lesson_file).read_text(encoding="utf-8")
        sections = list(re.finditer(r"^## Lesson \d{2}:", content, re.MULTILINE))
        assert len(sections) == 5
        for index, heading in enumerate(sections):
            end = sections[index + 1].start() if index + 1 < len(sections) else len(content)
            section = content[heading.start():end]
            for required in (
                "### Learning objectives",
                "### Why this matters",
                "### Concept and intuition",
                "### Worked example",
                "### Guided activity",
                "### Knowledge check",
                "**Answer guidance:**",
                "### Apply and continue",
            ):
                assert required in section, f"{lesson_file}: {required}"


def test_module17_support_pages_and_references_are_linked():
    module = DOCS / "module-17"
    index = (module / "index.md").read_text(encoding="utf-8")
    for filename in (
        "worked-examples.md", "exercises-solutions.md", "case-study.md",
        "assessment.md", "project.md", "references.md",
    ):
        assert (module / filename).is_file()
        assert filename in index
    assert "Lesson-to-source map" in (module / "references.md").read_text(encoding="utf-8")
    assert "Acceptance criteria" in (module / "project.md").read_text(encoding="utf-8")
    assert "Non-compensable errors" in (module / "assessment.md").read_text(encoding="utf-8")


def test_module17_visual_assets_and_notebooks_exist():
    index = (DOCS / "module-17" / "index.md").read_text(encoding="utf-8")
    asset = DOCS / "assets" / "learning" / "module-17-generative-workflow.svg"
    assert asset.is_file()
    svg = asset.read_text(encoding="utf-8")
    assert 'role="img"' in svg and "<title" in svg and "<desc" in svg
    assert "module-17-generative-workflow.svg" in index
    for notebook in (
        "49_generative_objectives_and_autoregression.ipynb",
        "50_vae_gan_and_normalising_flows.ipynb",
        "51_diffusion_evaluation_and_provenance.ipynb",
    ):
        assert (ROOT / "notebooks" / notebook).is_file()
        assert notebook in index


def test_module17_roadmap_and_status_are_consistent():
    roadmap = (DOCS / "curriculum" / "deep-learning.md").read_text(encoding="utf-8")
    status = (DOCS / "curriculum" / "development-status.md").read_text(encoding="utf-8")
    assert "## Module 17: Generative Modelling" in roadmap
    assert "Published teaching package" in roadmap
    assert "| 17 | Generative Modelling | Teaching package published |" in status
    assert "Modules 00–17" in status

def test_module17_vae_lesson_distinguishes_model_posterior_from_prior_kl():
    lesson = (DOCS / "module-17" / "lessons-01-05.md").read_text(encoding="utf-8")
    assert "true posterior" in lesson
    assert "p_\\theta(z\\mid x)" in lesson
    assert "tractable lower bound" in lesson
