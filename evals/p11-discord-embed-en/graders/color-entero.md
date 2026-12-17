---
type: llm
weight: 1
---

PASS if it explains the embed color is an integer (decimal or 0xRRGGBB) and that the color strip must not be the only way to tell reminder types apart (also text or emoji), and that it should look fine on Discord's dark and light themes.
FAIL if it treats color as the only signal or ignores the integer format.
