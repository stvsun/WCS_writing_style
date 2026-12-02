---
name: cmame-manuscript-critic
description: >-
  Use when reviewing or auditing computational mechanics, poromechanics, or
  SciML manuscripts against Prof. WaiChing Sun's 10-dimension CMAME rubric.
license: MIT
metadata:
  author: "WaiChing Sun"
  version: "2.0.0"
  tags:
    - peer-review
    - cmame
    - computational-mechanics
    - manuscript-audit
    - scientific-writing
---

# CMAME Manuscript Critic (`cmame-manuscript-critic`)

## Purpose

Perform a rigorous, blunt, and constructive *CMAME* Associate-Editor review or pre-submission audit of a LaTeX (`.tex`) or Markdown (`.md`) manuscript across 10 calibrated technical, mathematical, V&V, performance, and anti-LLM prose dimensions.

## Prerequisites

- **Companion Style Linter (Recommended)**: Use `style_linter.py` from the sibling `waiching-sun-writing` skill with Python 3.7+ standard library only (no API keys required).
- **Rubric Reference**: Read [references/cmame_rubric.md](./references/cmame_rubric.md) before scoring any manuscript.

## Instructions

1. **Run the Automated Style & Anti-LLM Linter First**:
   Execute the companion linter (located at `../waiching-sun-writing/scripts/style_linter.py` relative to the skill install directory):
   ```bash
   python3 -B ../waiching-sun-writing/scripts/style_linter.py check \
     --input <manuscript.tex> \
     --output /tmp/wsun_lint_report.json
   ```
   A manuscript cannot score 10/10 on **Dimension D9** unless `passed: true`, `error_count: 0`, `warning_count: 0`, and `score: 100/100`.
2. **Audit All 10 Dimensions**:
   Apply the complete rubric in [references/cmame_rubric.md](./references/cmame_rubric.md) (`D1` Narrative Structure, `D2` Literature Taxonomy, `D3` Theorem/Derivation Placement, `D4` Symbol Hygiene, `D5` Schematic & Algorithm Blocks, `D6` Two-Tier V&V, `D7` Honest-Claims Ledger, `D8` Amortization Ledger, `D9` Sun-Style & Anti-LLM Cadence, `D10` Internal Consistency).
3. **Deliver Structured Feedback**:
   Output the 4 required sections defined in [references/cmame_rubric.md](./references/cmame_rubric.md): Scorecard (`/100`), Major Criticisms (`[M1]`, ...), Symbol/Consistency Table, and Line-by-Line Rewrite Diffs.

## Examples

- **Pre-Submission Audit**: *"Use `cmame-manuscript-critic` to audit `paper/main.tex` before CMAME submission and give line-by-line rewrite diffs."* -> Outputs a scored `D1–D10` rubric, flags any undefined symbols or missing amortization tables, and supplies drop-in LaTeX diffs.

## Limitations

- Evaluates internal consistency, mathematical presentation, and claimed evidence from the manuscript text; it does not compile external simulation codes or re-run solver benchmarks.
- If a manuscript uses custom theorem-like environments or external `.sty` files, inspect those `.sty` files explicitly before flagging `D4` undefined symbols.

## Troubleshooting

- **Error handling and validation**: Validate that the target manuscript path exists before launching the linter, check for a non-zero exit code from `scripts/style_linter.py`, and treat missing equation punctuation or lint failures as blocking errors for Dimension `D9`.

| Issue | Cause | Solution |
| :--- | :--- | :--- |
| Linter script not found via relative path | `cmame-manuscript-critic` invoked standalone without sibling directory | Pass the explicit path to `waiching-sun-writing/scripts/style_linter.py` |
| Unfair `D3` deduction for Appendix proofs | Reviewer missed proofs moved out of main text | Check `\appendix` sections before scoring `D3` derivation completeness |
| Strict `D9` score despite clean phrasing | Uniform sentence lengths or repeated transitions | Check `sentence_length_stdev_words` ($\ge 3.5$) and `transition_overuse` in JSON report |
