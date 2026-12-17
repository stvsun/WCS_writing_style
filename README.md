# `WCS_writing_style` (`waiching-sun-writing` & `cmame-manuscript-critic`)

This repository houses Prof. **WaiChing Sun's** academic writing, revision, and *CMAME* manuscript review skills for **Google Antigravity**, **Claude Code**, and **OpenAI Codex**. It is designed to draft, structure, and revise academic journal manuscripts, research grant proposals (DoD ARO/AFOSR/ONR, NSF CMMI/OAC/CAREER, DOE ASCR/BES), and student/co-author drafts in the authentic writing style, mathematical notation, and anti-LLM prose discipline of **Prof. WaiChing Sun** (Columbia University).

---

## Global Installation Across All Computers (Antigravity + Claude Code + Codex)

Running `./install.sh` installs **both** `waiching-sun-writing` and `cmame-manuscript-critic` globally for all three agents:
1. **Google Antigravity**: `~/.gemini/config/plugins/waiching-sun-writing`
2. **Claude Code**: `~/.claude/skills/waiching-sun-writing` and `~/.claude/skills/cmame-manuscript-critic`
3. **OpenAI Codex**: `~/.codex/skills/waiching-sun-writing` and `~/.codex/skills/cmame-manuscript-critic`

### Option A: Clone from GitHub
```bash
git clone https://github.com/stvsun/WCS_writing_style.git
cd WCS_writing_style
./install.sh
```
*(Or via `gh` CLI: `gh repo clone stvsun/WCS_writing_style && cd WCS_writing_style && ./install.sh`)*

To pull future updates on any computer:
```bash
cd WCS_writing_style
git pull
./install.sh
```

### Option B: Via Google Drive / Shared Cloud Folder
Sync this folder via Google Drive or Dropbox, open a terminal inside it on any Mac or Linux machine, and run `./install.sh`.

---

## Repository Structure

```text
.
├── install.sh                                # Global installer for Antigravity, Claude Code & Codex
├── plugin.json                               # Antigravity plugin manifest (v2.0.0)
├── LICENSE                                   # MIT License
├── CLAUDE.md                                 # Claude Code repository instructions
├── AGENTS.md                                 # Codex & Antigravity repository instructions
├── agents/
│   └── cmame-manuscript-critic.md            # Subagent critic definition
└── skills/
    ├── waiching-sun-writing/
    │   ├── SKILL.md                          # Main writing & revision skill
    │   ├── agents/openai.yaml                # Codex metadata ($waiching-sun-writing)
    │   ├── scripts/
    │   │   ├── corpus_analyzer.py            # CLI for style metrics & LaTeX macro extraction
    │   │   └── style_linter.py               # Anti-LLM, cadence, burstiness & LaTeX linter
    │   ├── tests/
    │   │   └── test_scripts.py               # Unit tests (run with python3 -B -m unittest)
    │   ├── references/
    │   │   ├── author_signature_examples.md  # Authentic Prof. Sun samples & Before/After pairs
    │   │   ├── voice_and_rhetoric.md         # 15-22 word cadence, burstiness & anti-LLM rules
    │   │   ├── math_and_mechanics_notation.md
    │   │   ├── journal_blueprints.md
    │   │   ├── talk_abstracts.md             # Conference submissions and invited seminars
    │   │   ├── proposal_blueprints.md
    │   │   └── student_revision_playbook.md
    │   └── assets/
    │       ├── wsun_macros.sty
    │       ├── journal_skeleton.tex
    │       ├── proposal_skeleton_dod.tex
    │       └── proposal_skeleton_nsf.tex
    └── cmame-manuscript-critic/
        ├── SKILL.md                          # 10-dimension CMAME pre-submission critic skill
        └── references/
            └── cmame_rubric.md
```

---

## Conference and seminar abstracts

Give the writing skill the invitation, a source for the technical results, and
any prior abstracts you want it to use as style examples. The
[talk abstract guide](skills/waiching-sun-writing/references/talk_abstracts.md)
keeps the venue's requirements separate from journal conventions.

> Use `$waiching-sun-writing` to draft a conference abstract from the supplied
> paper. Follow the invitation's word limit and the voice of my two seminar
> abstracts. Show the draft here and explain two stylistic choices.

## Verification & NVIDIA SkillEvaluator Audits

Run unit tests and the style linter without generating `__pycache__` bytecode:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest discover -s skills/waiching-sun-writing/tests -v
python3 -B skills/waiching-sun-writing/scripts/style_linter.py check \
  --input skills/waiching-sun-writing/assets/journal_skeleton.tex \
  --output /tmp/lint_report.json
```

Validate both skills locally with NVIDIA `skillevaluator`:

```bash
skillevaluator tier1 skills/waiching-sun-writing -r cli -r json -o /tmp/skilleval_waiching
skillevaluator tier1 skills/cmame-manuscript-critic -r cli -r json -o /tmp/skilleval_critic
```
