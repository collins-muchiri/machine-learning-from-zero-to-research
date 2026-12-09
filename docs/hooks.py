"""MkDocs build hooks.

Injects schema.org Course structured data (JSON-LD) into the home page
<head> so search engines can surface the curriculum as a free online
course. Uses on_post_page, which fires once per rendered page with the
final HTML string; theme-level templates never see a ``page`` in
context, so they pass through untouched.
"""
from __future__ import annotations

import json

SITE_URL = "https://collins-muchiri.github.io/machine-learning-from-zero-to-research/"

COURSE_DATA = {
    "@context": "https://schema.org",
    "@type": "Course",
    "name": "Machine Learning: From Zero to Research",
    "description": (
        "A free, project-led machine learning curriculum covering Python, "
        "linear algebra, calculus, probability, supervised and unsupervised "
        "learning, model evaluation, ensembles and probabilistic methods, "
        "with 123 sequenced lessons and 32 executable notebooks."
    ),
    "url": SITE_URL,
    "inLanguage": "en",
    "isAccessibleForFree": True,
    "provider": {
        "@type": "Organization",
        "name": "Collins Muchiri",
        "sameAs": "https://github.com/collins-muchiri",
    },
    "hasCourseInstance": {
        "@type": "CourseInstance",
        "courseMode": "online",
        "courseWorkload": "PT40H",
    },
}


def on_post_page(output, *, config, page=None, **kwargs):
    """Add Course JSON-LD to the site home page only."""
    if page is None or str(getattr(page.file, "src_uri", "")) != "index.md":
        return output
    payload = ('<script type="application/ld+json">'
               + json.dumps(COURSE_DATA, separators=(",", ":"))
               + "</script>")
    if "</head>" in output:
        return output.replace("</head>", payload + "</head>", 1)
    return output
