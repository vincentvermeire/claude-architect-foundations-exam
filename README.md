# Claude Certified Architect – Foundations (CCAR-F v1.2) Exam Coach Skill

An interactive agent skill for preparing for the **Claude Certified Architect – Foundations (CCAR-F, Exam Guide v1.2)** certification exam. Built for coding agents that follow the `.agents` / `SKILL.md` standard (Claude Code, Antigravity, Codex, OpenCode, Cursor, etc.).

## Features

- **128 scenario-based practice questions** across all **5 official domains**, **30 task statements (`1.1`–`5.6`)**, and **6 production scenarios (`S1`–`S6`)**, aligned to Exam Guide v1.2 and current 2026 Anthropic API & Claude Code documentation (including native Structured Outputs via `output_config.format`, `strict: true` tool use, structured-output truncation split-and-merge, `ClaudeAgentOptions` vs `AgentDefinition`, unified `context: fork` frontmatter for Skills and slash commands, `settings.json` permissions & hooks, `REVIEW.md`, and CI/CD CLI flags).
- **4 study modes:**
  - **Coach Mode:** Immediate feedback after every question with distractor analysis, concrete worked examples (JSON schemas, CLI commands, config trees), 1-line Exam Heuristics, and optional Transfer Checks on missed concepts.
  - **Realistic Exam Simulation (60 Qs):** Randomly selects **4 of the 6 official scenarios**, samples 60 blueprint-weighted questions (`D1: 16`, `D2: 11`, `D3: 12`, `D4: 12`, `D5: 9`), groups them into 4 scenario blocks, hides live scores until the end, and gives 120-minute pacing checkpoints every 15 questions.
  - **Weak-Spot / v1.2 Drill:** Targeted practice on a single domain, specific task statements, or the newest v1.2 & 2026 API additions.
  - **Concept Clinic / Cram Review:** Guided walkthrough of decision matrices, the Four Golden Rules, recurring traps, and quick Socratic checks from the companion study guide.
- **Authentic Pearson VUE exam ergonomics:**
  - Presents each question once in a single self-contained native multiple-choice card with verbatim prose (no pre-answer Domain/Task tags, no bullet-list hints).
  - Supports live learner signals: **misclick recovery** (resets and swaps in an unseen sibling question on the same task), **"Why?" pauses** for deep dives without losing queue position, and **Fragile Mastery** tagging for lucky guesses.
- **Diagnostic post-session debrief:** Raw and scaled score (100–1,000, pass mark 720), per-domain and per-task breakdown, missed and fragile-mastery review, recurring error-pattern diagnosis, and a targeted 15-minute study plan.
- **Psychometrically validated bank:** Automated validator (`scripts/validate_exam_bank.py`) enforces exact `32/32/32/32` A–D letter balance, ±1.5% domain weight alignment, 30/30 task coverage, zero blueprint-ID leaks in stems, and bidirectional option-length leveling (so neither the longest nor shortest option gives away the answer).

## Repository Layout

```text
claude-architect-foundations-exam/
├── SKILL.md                      # Agent instructions & interactive session loop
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
- `/claude-architect-foundations-exam v1.2` — drill the newest v1.2 and 2026 API questions

## Validating the Question Bank

After editing `references/exam-bank.md`, run:

```bash
python scripts/validate_exam_bank.py
```

## Attribution & Disclaimer

Expanded from the 77-question MIT-licensed community base by Olivier Legris to 128 scenario-tagged, psychometrically balanced questions with an accompanying worked-example study guide and validator.

Not an official Anthropic product.
