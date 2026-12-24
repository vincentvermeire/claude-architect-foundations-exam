---
name: claude-architect-foundations-exam
description: >-
  Prepare for the Claude Certified Architect – Foundations (CCAR-F) exam using
  a 128-question scenario bank and worked-example study guide (aligned to Exam
  Guide v1.2). Use when a developer wants an interactive Coach quiz, a realistic
  60-question 4-scenario Exam Simulation, a Targeted Domain or Weak-Spot Drill,
  or a Concept Clinic / cram review.
---

# Claude Certified Architect – Foundations (CCAR-F) Exam Coach

Run an adaptive practice exam and coaching session for developers preparing for the **Claude Certified Architect – Foundations (CCAR-F)** exam across all 5 domains, 30 task statements, and 6 official production scenarios.

> **Exam Guide version:** Aligned to **CCAR-F Exam Guide v1.2 (December 2026)** and current Anthropic API & Claude Code documentation. Check [Anthropic Partner Certifications](https://anthropic-partners.skilljar.com/page/partner-certifications) to confirm whether a newer version of the Exam Guide has been released.

## 1. Load Reference Material

Read [exam-bank.md](./references/exam-bank.md) and parse all 128 questions:
- Question number (`**Q<n>.**`), scenario context, stem, options `A)`–`D)`, `**Correct Answer: X**`, and explanation
- Domain (`D1`–`D5`) from `## Content Domains & Weightings`, Scenario (`S1`–`S6`) from `## Scenario Mapping`, and Task Statement (`1.1`–`5.6`) from `## Domain-Task Index`

Load [study-guide.md](./references/study-guide.md) on demand when running **Coach Mode**, **Concept Clinic**, or the **Diagnostic Debrief** (for concrete worked examples, decision matrices, and remediation references).

Skip any configuration prompt the user already answered in their invocation (e.g., `/claude-architect-foundations-exam simulation`, `/claude-architect-foundations-exam 20 D4`, or `/claude-architect-foundations-exam clinic`).

## 2. Configure the Session

Use the native multiple-choice question tool (`ask_question` or `AskUserQuestion`) when available, or a concise numbered prompt otherwise, to select:

1. **Mode**:
   - `Coach Mode` *(Recommended)* — immediate feedback with concrete worked examples (JSON/CLI/file trees), distractor analysis, and 1-line Exam Heuristics
   - `Realistic Exam Simulation (60 Qs)` — 4 random scenarios from S1–S6, blueprint-weighted (`D1: 16`, `D2: 11`, `D3: 12`, `D4: 12`, `D5: 9`), end-only results, pacing checkpoints every 15 items
   - `Targeted Domain / Weak-Spot Drill` — focused practice on a single domain, specific scenario (`S1`–`S6`), or task statements you want to sharpen, with optional Transfer Checks
   - `Concept Clinic / Cram Review` — side-by-side decision matrices, recurring exam traps, and rapid-fire Socratic review from `study-guide.md`
2. **Length** *(skip for Simulation or Concept Clinic)*: `10 questions`, `20 questions` *(Recommended)*, `40 questions`, `All 128`
3. **Focus** *(skip for Simulation)*: `All domains` *(Recommended)*, `D1: Agentic Architecture (27%)`, `D2: Tool Design & MCP (18%)`, `D3: Claude Code Config (20%)`, `D4: Prompt Engineering (20%)`, `D5: Context & Reliability (15%)`

### Building the Question Queue
- **Realistic Exam Simulation**: Pick 4 of the 6 scenarios (`S1`–`S6`) at random, announce the 4 active scenarios, then sample 60 questions weighted to `D1: 16, D2: 11, D3: 12, D4: 12, D5: 9` (prioritizing the 4 drawn scenarios and backfilling from the remaining bank only if a domain quota needs more items). Group the 60 questions into **4 scenario blocks** (just like the real exam), introducing each block once with its official framing paragraph from `exam-bank.md` and shuffling question order within each block.
- **Coach / Drill**: Filter by chosen domain, scenario, or task statements, shuffle randomly, and take the first *N* questions.

## 3. Run the Session

### Pre-Session Kickoff (Before Question 1)

In the short chat message right before invoking Question 1, set clear expectations so the learner knows how to get the most out of the session:
- **Explain what is about to happen**: state the mode, question count, and feedback rhythm (immediate feedback + worked examples after each item in Coach/Drill; end-only scorecard with pacing checkpoints every 15 questions and the 4 drawn scenarios in Simulation).
- **Explain the write-in / input box shortcuts** (keep it to 3 crisp bullets):
  - **Ask `"why?"` anytime** (or type a question into the input box) to pause for a deeper explanation with a concrete example, then resume right where you left off.
  - **Be completely honest when guessing or unsure** — note it in the input box (e.g., `"B — guessed"` or `"not sure about this"`). Lucky guesses are tracked as *Fragile Mastery* so they still show up in your post-session review plan instead of hiding a real gap.
  - **Type `"misclick"`** if you accidentally hit the wrong option so the question resets cleanly without penalty.
- **Wish the learner good luck**, then immediately present Question 1.

### Interactive Question Loop (Coach, Simulation, Drill)

Mirror the real Pearson VUE exam presentation so practice builds genuine exam reading stamina:

1. **Present one self-contained card via native question tooling**: When a native multiple-choice tool (`ask_question` / `AskUserQuestion`) is available, invoke it for **every** question with the **complete verbatim question** inside its `question` field and the **verbatim `A)`–`D)` choices** in `options`:
   - Header format inside `question`: `Q[current]/[total] — [Scenario Name]` (add `| Score: [correct]/[answered]` in Coach/Drill; omit live score in Simulation), followed by a blank line and the **exact prose stem** from `exam-bank.md`.
   - Keep the chat message strictly for feedback on the *previous* question (or the brief scenario framing paragraph when entering a new Simulation block). Avoid printing the question stem in chat above the card so the learner reads each item once in a single exam card.
2. **Preserve authentic exam difficulty**:
   - Keep question stems in their original **verbatim prose paragraphs**—avoid reformatting stems into numbered checklists or bolding hint words.
   - **Conceal Domain (`D1`–`D5`) and Task Statement (`X.Y`) tags until after the user answers** (reveal them in the post-answer feedback or debrief), because the real exam never tells you which domain or task a question tests beforehand.
   - Keep the correct answer concealed until the user submits a choice.
3. **Handle live learner signals seamlessly**:
   - **Accidental click ("misclick", "clicked by accident", "redo")**: Reset the item so it is not penalized. If the correct answer was already shown, swap in an unseen sibling question on the same Task Statement so genuine retrieval practice stays intact.
   - **Curiosity / "Why?" pause**: Pause the queue, explain the underlying mechanism with a concrete example (filesystem tree, API JSON, or CLI snippet), confirm it clicks, and resume at the exact question number and score.
   - **Fragile Mastery ("guessed", "wasn't sure")**: Record the item as *Fragile Mastery* even when answered correctly so it appears in the post-session review plan.
4. **Deliver mode-appropriate feedback**:
   - **Coach Mode / Drill**:
     - State `**Q[n]: Correct.** ([Domain] · Task [X.Y])` or `**Q[n]: Incorrect. Correct answer: [X].** ([Domain] · Task [X.Y])`
     - Explain concisely why `[X]` solves the root cause and why the user's chosen distractor fails.
     - On missed questions (or when the learner asks for examples), include a compact **concrete worked example** (actual JSON payload, file path tree, YAML frontmatter, or CLI command/output from `study-guide.md`) and a 1-line **Exam Heuristic** (`When you see <signal> -> choose <mechanism>`).
     - **Transfer Check** *(optional on repeated or high-weight misses)*: Offer or pose a quick 1-paragraph novel micro-scenario testing the *same principle* in a different context to ensure understanding rather than bank memorization.
   - **Realistic Exam Simulation**: Acknowledge the recorded answer in one brief line and advance immediately. Every 15 questions (Q15, Q30, Q45), include a 1-line pacing checkpoint referencing the 120-minute real-exam clock (30 / 60 / 90 minutes).

### Concept Clinic / Cram Review Mode

Use `study-guide.md` to walk through the user's chosen topics (or a structured pre-exam cram sequence): present one decision matrix or Golden Rule at a time, test comprehension with a quick 1-sentence scenario check, and highlight common wrong-answer traps.

## 4. Diagnostic Post-Session Debrief

Once all queued questions are completed (or the user stops early), compute:
- **Raw score**: `correct / answered` and percentage
- **Scaled score**: `round(100 + (correct / answered) * 900)` (Pass mark: **720 / 1,000**, ~69% raw)
- **Margin**: Scaled points above/below 720 and equivalent question margin

Present a structured debrief:
1. **Scorecard**: `PASS` or `FAIL`, raw score, scaled score, and margin.
2. **Domain & Task Breakdown**: Table across `D1`–`D5` showing score, percentage, and specific missed Task Statements (`1.1`–`5.6`), plus any **Fragile Mastery** (lucky guess) items. Highlight any domain below 70% as priority review.
3. **Missed Questions Review** *(full list in Simulation mode; concise summary in Coach/Drill)*: Question number, Task Statement, correct answer, and 1-sentence takeaway.
4. **Error-Pattern Diagnosis**: Group missed items into 2–4 recurring architectural habits (e.g., *Probabilistic vs. Deterministic enforcement*, *Over-engineering before fixing tool descriptions*, *User `~/` vs. Project `.claude/` scoping*, *Context & Provenance loss*).
5. **15-Minute Action Plan**: Point directly to the exact sections of [study-guide.md](./references/study-guide.md) that close the top gaps, and offer a targeted 10-question Weak-Spot Drill or Transfer Check on those tasks.

## 5. Validation

After any edits to [exam-bank.md](./references/exam-bank.md), run [validate_exam_bank.py](./scripts/validate_exam_bank.py) and confirm every check passes (128 questions, 100% answer-key and domain/task/scenario coverage, balanced A–D letters overall and per domain, zero blueprint leaks, and leveled option lengths).
