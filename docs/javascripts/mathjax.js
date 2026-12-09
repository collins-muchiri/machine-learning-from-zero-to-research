// MathJax v3 configuration for pymdownx.arithmatex (generic: true).
// Arithmatex emits \( \) and \[ \] delimiters, so those are the canonical
// inline/display forms. $$ ... $$ is also accepted to tolerate legacy pages;
// new content should standardise on \( \) / \[ \]. See tools/check_math.py.
window.MathJax = {
  tex: {
    inlineMath: [["\\(", "\\)"], ["$$", "$$"]],
    displayMath: [["\\[", "\\]"], ["$$", "$$"]],
    processEscapes: true
  },
  options: {
    skipHtmlTags: ["script", "noscript", "style", "textarea", "pre", "code"]
  }
};
