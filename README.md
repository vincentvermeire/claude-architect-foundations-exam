# Claude Certified Architect – Foundations (CCAR-F) Exam Coach Skill

An interactive agent skill designed for developers and AI engineers already building with Claude who want to prepare thoroughly for the **Claude Certified Architect – Foundations (CCAR-F)** certification exam. Works with any coding agent that supports the `.agents` / `SKILL.md` standard (Claude Code, Antigravity, Codex, OpenCode, Cursor, etc.).

> **Exam Guide version:** Up to date with **CCAR-F Exam Guide v1.2 (December 2026)** and current Anthropic API & Claude Code documentation. Before starting your prep, check [Anthropic Partner Certifications](https://anthropic-partners.skilljar.com/page/partner-certifications) to see if a newer Exam Guide version has been published.

## What You Get

- **128 scenario-based practice questions** covering the entire CCAR-F blueprint: all **5 domains** (Agentic Architecture & Orchestration, Tool Design & MCP Integration, Claude Code Configuration & Workflows, Prompt Engineering & Structured Output, and Context Management & Reliability), all **30 task statements (`1.1`–`5.6`)**, and all **6 official production scenarios (`S1`–`S6`)**.
- **4 study modes tailored to how developers actually study:**
  - **Coach Mode:** Immediate feedback after every question with distractor breakdowns, copy-ready worked examples (JSON schemas, `output_config.format`, `.claude/settings.json` permissions & hooks, CLI commands), 1-line Exam Heuristics, and optional Transfer Checks on missed concepts.
  - **Realistic Exam Simulation (60 Qs):** Mirrors the real Pearson VUE exam — randomly draws **4 of the 6 official scenarios**, weights 60 questions to the official domain blueprint (`D1: 16`, `D2: 11`, `D3: 12`, `D4: 12`, `D5: 9`), groups them into 4 scenario blocks, hides live scores until the end, and gives 120-minute pacing checkpoints every 15 items.
  - **Targeted Domain / Weak-Spot Drill:** Focus on a single domain, scenario, or specific task statements you want to sharpen.
  - **Concept Clinic / Cram Review:** Guided walkthrough of the Four Golden Rules, side-by-side decision matrices, recurring exam traps, and quick Socratic checks from the companion study guide.
- **Authentic Pearson VUE exam ergonomics:**
  - Presents each question once in a single self-contained native multiple-choice card in verbatim exam prose — concealing Domain and Task tags until after you answer so you build real reading stamina without hints.
  - Supports live learner controls: **misclick recovery** (resets and swaps in an unseen sibling question on the same task), **"Why?" pauses** for mid-quiz deep dives without losing queue position, and **Fragile Mastery** tagging so lucky guesses still surface in your review plan.
- **Diagnostic post-session debrief:** Raw and scaled score (`100–1,000`, pass mark `720`), per-domain and per-task accuracy table, missed and fragile-mastery review, recurring architectural error-pattern diagnosis, and a targeted 15-minute study plan.
- **Psychometrically validated question bank:** Automated linter (`scripts/validate_exam_bank.py`) enforces exact `32/32/32/32` A–D letter balance, ±1.5% domain weight alignment, 30/30 task coverage, zero blueprint-ID leaks in stems, and bidirectional option-length leveling (so neither the longest nor shortest option gives away the answer).

## Repository Layout

```text
claude-architect-foundations-exam/
├── SKILL.md                      # Agent runbook & interactive session loop
├── references/
│   ├── exam-bank.md              # 128 scenario-based questions, indices & answer key
│   └── study-guide.md            # Four Golden Rules, decision matrices & worked examples
├── scripts/
│   └── validate_exam_bank.py     # Psychometric & structural validator
├── LICENSE
└── README.md
```

## Installation

Install with the skills CLI:

```bash
npx skills add vincentvermeire/claude-architect-foundations-exam
```

Or clone directly into your skills directory (for example `~/.claude/skills/claude-architect-foundations-exam` or `~/.agents/skills/claude-architect-foundations-exam`):

```bash
git clone https://github.com/vincentvermeire/claude-architect-foundations-exam.git ~/.claude/skills/claude-architect-foundations-exam
```

## Usage

Invoke the skill in your agent session:

- `/claude-architect-foundations-exam` — interactive mode, length, and domain picker
- `/claude-architect-foundations-exam simulation` — launch a 60-question, 4-scenario realistic exam simulation immediately
- `/claude-architect-foundations-exam 20 D4` — run a 20-question Domain 4 drill
- `/claude-architect-foundations-exam clinic` — walk through decision matrices and recurring traps in Concept Clinic mode

## Validating the Question Bank

After editing `references/exam-bank.md`, run:

```bash
python scripts/validate_exam_bank.py
```

## Attribution & Disclaimer

Expanded from the 77-question MIT-licensed community base by Olivier Legris to 128 scenario-tagged, psychometrically balanced questions with an accompanying worked-example study guide and validator.

Not an official Anthropic product.
