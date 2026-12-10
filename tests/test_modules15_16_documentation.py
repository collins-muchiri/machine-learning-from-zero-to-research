import re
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


def _module_lesson_files(module_number: int) -> tuple[Path, Path]:
    module = DOCS / f"module-{module_number}"
    return module / "lessons-01-05.md", module / "lessons-06-10.md"


def test_modules_15_and_16_follow_module14_lesson_instructional_sequence() -> None:
    for module_number in (15, 16):
        lesson_files = _module_lesson_files(module_number)
        for lesson_file in lesson_files:
            content = lesson_file.read_text(encoding="utf-8")
            headings = list(re.finditer(r"^## Lesson \d{2}:", content, re.MULTILINE))
            assert len(headings) == 5, f"{lesson_file} should contain five lessons"
            for index, heading in enumerate(headings):
                end = headings[index + 1].start() if index + 1 < len(headings) else len(content)
                section = content[heading.start():end]
                for required in (
                    "### Learning objectives",
                    "### Worked example",
                    "### Guided activity",
                    "### Knowledge check",
                    "**Answer guidance:**",
                ):
                    assert required in section, (
                        f"Module {module_number}, lesson {index + 1} is missing {required}"
                    )


def test_modules_15_and_16_have_matching_assessment_case_study_and_source_map_components() -> None:
    for module_number in (15, 16):
        module = DOCS / f"module-{module_number}"
        assessment = (module / "assessment.md").read_text(encoding="utf-8")
        case_study = (module / "case-study.md").read_text(encoding="utf-8")
        references = (module / "references.md").read_text(encoding="utf-8")
        project = (module / "project.md").read_text(encoding="utf-8")
        for phrase in ("Assessment structure", "Knowledge assessment: 25 points", "Practical implementation: 40 points", "Capstone: 30 points", "Non-compensable errors", "Feedback guidance"):
            assert phrase in assessment
        for phrase in ("Scenario", "Investigation questions", "Required deliverables", "Responsible use"):
            assert phrase in case_study
        assert "Lesson-to-source map" in references
        assert "Acceptance criteria" in project
        assert "Suggested submission" in project


def test_modules_15_and_16_have_accessible_visual_workflow_diagrams() -> None:
    expected = {
        15: "module-15-vision-workflow.svg",
        16: "module-16-language-workflow.svg",
    }
    for module_number, filename in expected.items():
        asset = DOCS / "assets" / "learning" / filename
        index = (DOCS / f"module-{module_number}" / "index.md").read_text(encoding="utf-8")
        assert asset.is_file()
        svg = asset.read_text(encoding="utf-8")
        assert 'role="img"' in svg and "<title" in svg and "<desc" in svg
        assert filename in index


def test_deep_learning_roadmap_matches_published_modules_15_and_16() -> None:
    roadmap = (DOCS / "curriculum" / "deep-learning.md").read_text(encoding="utf-8")
    start15 = roadmap.index("## Module 15: Computer Vision")
    start16 = roadmap.index("## Module 16: Sequence Models and Natural Language Processing")
    start17 = roadmap.index("## Module 17: Generative Modelling")
    module15 = roadmap[start15:start16]
    module16 = roadmap[start16:start17]

    for phrase in (
        "Image representation, colour spaces and preprocessing",
        "Convolution and pooling",
        "CNN architectures and receptive fields",
        "Transfer learning and fine-tuning",
        "Image classification",
        "Object detection",
        "Semantic and instance segmentation",
        "Data augmentation and robustness",
        "Vision transformers",
        "Evaluation, dataset shift and responsible image use",
        "../module-15/index.md",
    ):
        assert phrase in module15

    for phrase in (
        "Text normalisation and tokenisation",
        "Vocabulary construction, subwords and embeddings",
        "Sequence representation and recurrent neural networks",
        "Long short-term memory and gated recurrent units",
        "Language modelling and next-token prediction",
        "Attention mechanisms",
        "Transformer architecture and positional information",
        "Document classification and evaluation",
        "Information retrieval and semantic search",
        "Responsible language systems",
        "../module-16/index.md",
    ):
        assert phrase in module16
