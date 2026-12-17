---
type: llm
weight: 1
---

PASS if semantic tokens (e.g. text, background, primary) reference base tokens with aliases in curly braces like {color.green.700}, and the answer states contrast ratios for the main text/background pairs in both themes.
FAIL if there are no aliases, or no contrast figures.
