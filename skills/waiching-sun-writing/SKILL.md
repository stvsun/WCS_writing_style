---
name: waiching-sun-writing
description: >-
  Draft or revise mechanics papers, conference and seminar abstracts, grant
  proposals, and student drafts in Prof. WaiChing Sun's scholarly voice.
license: MIT
metadata:
  author: "WaiChing Sun"
  version: "2.0.0"
  tags:
    - academic-writing
    - computational-mechanics
    - grant-proposals
    - latex
    - scientific-communication
---

# Prof. WaiChing Sun Academic Writing & Revision Skill (`waiching-sun-writing`)

## Purpose

Draft, structure, and revise academic journal manuscripts, research grant proposals (DoD ARO/AFOSR/ONR, NSF CMMI/OAC/CAREER, DOE ASCR/BES), white papers, reviewer responses, and student/co-author drafts in the scholarly voice of **Prof. WaiChing Sun** (Columbia University). This skill preserves Prof. Sun's authentic intellectual strengths—bold conceptual reframing, physical-threshold openings, and candid technical rigor—while enforcing *The Elements of Style*, *The Craft of Research*, and anti-LLM prose discipline.

## Prerequisites

- **Runtime**: Python 3.9+ standard library only (`scripts/style_linter.py` and `scripts/corpus_analyzer.py` require no external packages or API keys).
- **Optional CLI**: `pdftotext` (Poppler) if ingesting PDF files via `corpus_analyzer.py`.

## Available Scripts

| Script | Purpose | Arguments |
| :--- | :--- | :--- |
| [scripts/style_linter.py](./scripts/style_linter.py) | Audit `.tex` or `.md` drafts for sentence length, burstiness, anti-LLM patterns, and equation punctuation | `check --input <draft_path> --output <report.json>` |
| [scripts/corpus_analyzer.py](./scripts/corpus_analyzer.py) | Extract LaTeX macros, stylometrics, and before/after diffs from user-designated folders | `ingest \| extract-latex \| analyze-style \| compare-drafts` |

Use `run_script` (or `python3`) with relative paths inside this skill folder:

```bash
# Audit any LaTeX or Markdown draft
run_script("scripts/style_linter.py", ["check", "--input", "<draft_path>", "--output", "/tmp/wsun_lint_report.json"])
```

```bash
# Direct Python CLI invocation from this skill directory
python3 -B scripts/style_linter.py check --input draft.tex --output /tmp/wsun_lint_report.json
python3 -B scripts/corpus_analyzer.py ingest --paths "/path/to/papers" --output /tmp/wsun_manifest.json
```

## Instructions

Read **only** the reference files needed for the task before writing or editing:

For **conference submissions and seminar abstracts**, use the two voice references below and [references/talk_abstracts.md](./references/talk_abstracts.md). Follow the invitation's format and word limit. The journal blueprint applies to a paper abstract.

1. **Always Read First**:
   - [references/voice_and_rhetoric.md](./references/voice_and_rhetoric.md) — Concise 15–22 word sentence target, natural burstiness (`SD >= 3.5`), Two-Sentence Split Rule, 3-Tier Audience Calibration, and Anti-LLM structure rules.
   - [references/author_signature_examples.md](./references/author_signature_examples.md) — Prof. Sun's five authentic strengths and calibrated Before/After revisions grounded in real manuscripts and proposals.
2. **Equations, Formulations, or LaTeX**:
   - [references/math_and_mechanics_notation.md](./references/math_and_mechanics_notation.md) — Continuum/poromechanics/SciML notation, equation punctuation, and `Remark`/`Proposition`/`Algorithm` usage.
   - [assets/wsun_macros.sty](./assets/wsun_macros.sty) — Standard LaTeX macro definitions (`\ten`, `\bsigma`, `\bsigmap`, `\beps`, `\Ctan`).
3. **Journal Manuscripts** (*CMAME*, *JMPS*, *IJNME*, *JCP*, *IJNAMG*, *Acta Geotechnica*, *WRR*):
   - [references/journal_blueprints.md](./references/journal_blueprints.md) and [assets/journal_skeleton.tex](./assets/journal_skeleton.tex).
4. **Grant Proposals & White Papers** (*DoD ARO/AFOSR/ONR*, *NSF CMMI/OAC/CAREER*, *DOE ASCR/BES*):
   - [references/proposal_blueprints.md](./references/proposal_blueprints.md), [assets/proposal_skeleton_dod.tex](./assets/proposal_skeleton_dod.tex), and [assets/proposal_skeleton_nsf.tex](./assets/proposal_skeleton_nsf.tex).
5. **Revising Student or Co-Author Drafts**:
   - [references/student_revision_playbook.md](./references/student_revision_playbook.md) — 4-step revision protocol and fixes for 6 common student draft failure modes.

### Core Workflows

1. **Journal & Proposal Drafting**: Select the audience tier (Tier 1 specialist, Tier 2 cross-disciplinary warrant, Tier 3 Program Manager), draft with concrete physical subjects in the first 6–7 words, punctuate every equation, and vary sentence length naturally (`SD >= 3.5`, hard ceiling 30 words).
2. **Student / Co-Author Draft Revision**: Run `scripts/style_linter.py`, diagnose structural/mechanistic gaps, rewrite while preserving all technical facts and Prof. Sun's conceptual framing, re-lint to `100/100`, and append a brief **Revision Summary**.
3. **Corpus Calibration**: Run `scripts/corpus_analyzer.py` (`ingest` $\to$ `extract-latex` $\to$ `analyze-style` $\to$ `compare-drafts`) strictly on folders explicitly designated by the user.
4. **Mandatory Verification Gate**: For file drafts, run `python3 -B scripts/style_linter.py check --input <draft> --output <report.json>`. For chat-only drafts, call `lint_text(text, is_tex=False)` in memory for plain text, or use `is_tex=True` for LaTeX. Resolve flagged issues until `passed: true` and `score: 100`, preserving measurements, assumptions and qualifications. For full manuscripts, audit against `cmame-manuscript-critic`.

## Examples

- **Proposal Revision**: *"Use `waiching-sun-writing` (Tier 3) to tighten this NSF CAREER summary while preserving the directed multi-graph and meta-modeling game analogies."* -> Produces a 16–20 word/sentence revision eliminating 50-word multi-clause chains without diluting the conceptual leap.
- **Plot Interpretation**:
  - *Before*: *"Figure 6 shows the blue line drops after the peak while the red line stays stable."*
  - *After*: *"Figure 6 compares drained triaxial responses from $L_2$-trained and $H^1$-trained surrogates. Beyond peak stress, the $L_2$ surrogate oscillates spuriously because noisy tangent moduli trigger global Newton–Raphson divergence. Supervising derivatives in the $H^1$ Sobolev norm regularizes the acoustic tensor and recovers the reference softening branch."*

## Limitations

- Automated linting cannot verify mathematical proof validity or physical boundary-condition realism; pair `style_linter.py` with `cmame-manuscript-critic` or domain review.
- `corpus_analyzer.py` skips scanned image-only PDFs if `pdftotext` extracts no text layer.
- Always run `python3 -B` (or delete `__pycache__/`) when executing scripts in-place so packaged skill folders never retain bytecode artifacts.

## Troubleshooting

| Error / Symptom | Likely Cause | Solution |
| :--- | :--- | :--- |
| `[WARN] pdftotext failed` during `ingest` | Poppler is missing or PDF is scanned | Install Poppler (`brew install poppler`) or ingest source `.tex`/`.docx` files instead |
| `long_sentence` or `low_burstiness` warnings | Over-packed clauses or uniform 18-word LLM rhythm | Split $>30$-word sentences via Old Before New and add 6–12 word punchline sentences |
| `transition_overuse` warning | Repeated `"However,"` / `"Consequently,"` openers | Link sentences through repeated concrete subjects instead of transition adverbs |
| `equation_punctuation` warning | Display math block missing trailing `,` or `.` | Add `,` or `.` immediately before `\end{equation}` / `\end{align}` |
