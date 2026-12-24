# Claude Certified Architect – Foundations (CCAR-F) Study Guide

Reference companion for `claude-architect-foundations-exam`, written for developers and AI engineers preparing for the **Claude Certified Architect – Foundations (CCAR-F)** exam. Load this file on demand during **Coach Mode** (for concrete worked examples), **Concept Clinic / Cram Review**, and **Post-Session Debriefs**.

> **Exam Guide version:** Aligned to **CCAR-F Exam Guide v1.2 (December 2026)** and current Anthropic API & Claude Code docs. Check [Anthropic Partner Certifications](https://anthropic-partners.skilljar.com/page/partner-certifications) to verify whether a newer Exam Guide version is available.

---

## 1. The Four Golden Rules of CCAR-F

Nearly every scenario question tests architectural judgment against four core principles:

1. **Deterministic > Probabilistic.** Whenever a stem says *always*, *never*, *guarantee*, *compliance*, or involves financial/security risk, choose a programmatic mechanism (prerequisite gate, `PreToolUse`/`PostToolUse` hook, `settings.json` `permissions.deny`, native Structured Outputs `output_config.format` or `tool_use` with `strict: true`, `--max-turns`/`--max-budget-usd`)—never stronger prompt wording, more few-shot examples, or uncalibrated confidence scores.
2. **Fix the Root Cause, Not the Symptom.** Before adding classifiers, larger models, extra context windows, or post-processing scripts, fix the underlying lever:
   - Misrouted tools with thin descriptions -> **expand/differentiate tool descriptions** (and check system prompt for keyword overrides).
   - Noisy code review findings -> **explicit inclusion/exclusion criteria + code examples** (disable noisy category while fixing).
   - Inconsistent output formatting -> **2–4 concrete few-shot examples**.
   - Single-pass PR review contradictions -> **per-file local passes + separate cross-file integration pass**.
   - Duplicate tests in CI -> **document fixtures & instruct Claude in `CLAUDE.md` to read existing test files**.
3. **Proportionate First Step.** The exam frequently pairs one simple, high-leverage first fix with a plausible but over-engineered alternative (e.g., training a separate escalation classifier before writing explicit escalation criteria). Pick the proportionate fix that directly solves the stated root cause.
4. **Explicit Context, Isolation & Provenance.** Subagents share zero memory with the coordinator. Pass complete findings and structured claim-source metadata explicitly, pin exact transactional facts outside summarized history, and distinguish access failures from valid empty results.

### Recurring Wrong-Answer Traps ("Good Idea, Wrong Place")
- *"Upgrade to a larger model / larger context window"* — rarely fixes attention dilution, vague criteria, or missing enforcement.
- *"Increase `max_tokens`"* — controls **output** length only (never input context capacity), and pushing `max_tokens` beyond practical limits does not fix large structured-output truncation (`stop_reason: "max_tokens"`); split large tasks into smaller scoped API calls and merge results instead.
- *"Ask Claude to self-report a 1–10 confidence score and threshold directly"* — raw LLM confidence is uncalibrated; only valid after calibrating against a **labeled validation set**.
- *"Use sentiment analysis to trigger escalation"* — frustration does not equal complexity; honor explicit human requests immediately, otherwise check policy scope.
- *"Run 3 passes and keep majority-vote findings"* — suppresses real bugs caught intermittently.
- *"Catch errors and return `results: []` with `status: success`"* — silently masks outages and breaks coordinator recovery.

---

## 2. High-Leverage Decision Matrices

### A. Enforcement Ladder (D1 Tasks 1.4–1.5 & D3 Task 3.1)

| Requirement Type | Mechanism | Location | Guarantee | Example |
|---|---|---|---|---|
| Style preference / team convention | `CLAUDE.md` or `.claude/rules/*.md` | Repo root, `.claude/`, or subdir | Advisory (probabilistic) | "Prefer named exports in TypeScript" |
| Hard prohibition / access boundary | `permissions.deny` (eval order: **Deny -> Ask -> Allow**) | `.claude/settings.json` | Deterministic block | Block `rm -rf`, `.env.production` reads |
| Action that must run every time / compliance gate | **Hooks** (`PreToolUse` / `PostToolUse`) | `.claude/settings.json` or Agent SDK | Deterministic code | Auto-run Prettier after edits; block refunds > $500; normalize Unix timestamps |
| Required tool ordering | Programmatic prerequisite gate / hook (or forced `tool_choice` turn 1) | Agent SDK | Deterministic | Block `process_refund` until `get_customer` returns verified ID |

### B. Claude Code Filesystem & Scoping Map (D2 Task 2.4 & D3 Tasks 3.1–3.3, 3.6)

Remember: **`~/` is always the developer's personal OS home directory** (never committed to git, never shared with teammates).

```text
~/.claude/                           # PERSONAL (local machine only, NOT in git)
├── CLAUDE.md                        # Personal preferences across all repos
├── settings.json                    # Personal permissions & hooks
├── commands/                        # Personal slash commands
└── skills/<my-variant>/SKILL.md     # Personal skill variants (use distinct name!)
~/.claude.json                       # Personal/experimental MCP servers

<repo-root>/                         # PROJECT-SCOPED (committed to git -> shared by whole team)
├── CLAUDE.md                        # Universal team coding/testing standards (supports @import)
├── REVIEW.md                        # Code-review-ONLY rules (what CI review flags/skips)
├── .mcp.json                        # Shared team MCP servers (use ${ENV_VAR} for secrets!)
├── .claude/
│   ├── settings.json                # Team permissions (allow/ask/deny) & lifecycle hooks
│   ├── commands/review.md           # Team slash commands (/review)
│   ├── rules/
│   │   └── terraform.md             # Path-scoped rules via YAML frontmatter `paths: ["infra/**/*.tf"]`
│   └── skills/
│       └── scaffold/SKILL.md        # On-demand workflow skill (`context: fork`, `allowed-tools`, `argument-hint`)
└── packages/api/CLAUDE.md           # Directory-scoped package instructions (only for that dir tree)
```

- **Subdirectory `CLAUDE.md` vs `.claude/rules/` with `paths:`**: Use subdirectory `CLAUDE.md` for self-contained packages; use `.claude/rules/` with glob patterns (`paths: ["**/*.test.tsx"]`) whenever conventions span files scattered across many directories (`@import` in root `CLAUDE.md` loads everywhere, max depth 4).
- **Diagnosing loaded memory**: Run `/memory` inside Claude Code (Exam Guide v1.2; in newer Claude Code releases, `/context` also displays the exact loaded **Memory files** list while `/memory` opens memory files and settings).
- **Commands & Skills (unified frontmatter)**: `CLAUDE.md` loads automatically every session; Commands (`.claude/commands/*.md`) and Skills (`.claude/skills/<name>/SKILL.md`) load on demand and **both** support YAML frontmatter including `context: fork` (isolated subagent execution), `allowed-tools`, and `argument-hint` (autocomplete hint). Skills are preferred for packaged multi-file workflows.
- **MCP scoping & verification**: Precedence is **local (`~/.claude.json` per-project) > project (`.mcp.json`) > user (`~/.claude.json`)** (whole-entry override). Both `${ENV_VAR}` and `${ENV_VAR:-default}` expand in `.mcp.json`. Verify active servers and discovered tools with `/mcp` or `claude mcp list` / `claude mcp get <name>`.
- **Settings precedence**: Managed > CLI flags > `.claude/settings.local.json` > `.claude/settings.json` > `~/.claude/settings.json`; permission rules evaluate **Deny -> Ask -> Allow** (first match wins).

### C. Claude Code CI/CD CLI Flags (D3 Task 3.6)

| Flag / File | Purpose | Common Exam Distinction |
|---|---|---|
| `-p` / `--print` | Non-interactive headless mode | Prevents CI jobs from hanging waiting for TTY input (`CLAUDE_HEADLESS` / `--batch` do not exist); note `-p` loads project `.mcp.json`/hooks without interactive trust prompts (use `--bare` to skip them) |
| `--permission-mode dontAsk` + `--allowedTools` | Deterministic CI tool permissions | `dontAsk` auto-denies unapproved tools instead of hanging; `--allowedTools "Read,Grep,Glob"` (camelCase) grants a tight allowlist |
| `--output-format json` + `--json-schema '...'` | Machine-parseable structured CI findings | `--output-format json` alone wraps prose in an envelope; adding `--json-schema` enforces exact fields and returns validated JSON under `structured_output` |
| `--max-turns <N>` | Caps agentic tool-use iterations | Stops runaway loops inside Claude Code itself |
| `--max-budget-usd <amt>` | Caps estimated API spend for a `-p` run | Prevents runaway CI spend without relying on prompt instructions |
| `--system-prompt` vs `--append-system-prompt` | **Replaces** vs **extends** default system prompt | Use `--append-system-prompt` to add a CI role without stripping Claude Code's built-in tool/coding instructions |
| `REVIEW.md` | Repo instructions for **code review only** (read from base branch) | Keeps review skip/nit rules out of general `CLAUDE.md` |
| Prior findings in context | Re-running review after new commits | Instruct Claude to report only **new or still-unaddressed** issues to prevent duplicate PR comments |

### D. Prompting, Structured Output & Batch Matrix (Domain 4)

| Problem Symptom | Best Solution | Why Alternatives Fall Short |
|---|---|---|
| High false positives; "be conservative" failed | Explicit inclusion/exclusion criteria + concrete code examples (disable noisy category while tuning) | Vague confidence directives don't define positive boundaries |
| Accurate content, inconsistent prose format or weak edge-case format | **2–4 targeted few-shot examples** showing desired format or ambiguous reasoning | Stronger prose repeats what already failed; post-processing can't invent missing fields |
| ~3% JSON syntax errors on direct document extraction (no tools needed) | **Native Structured Outputs (`output_config.format` with `type: "json_schema"`)** (replaces deprecated beta `output_format`; requires `additionalProperties: false` & all properties in `required`) | Guarantees final JSON response via constrained decoding; assistant prefilling (`"{"`) is deprecated/unsupported (HTTP 400 on Claude 4.6+) and incompatible with `output_config.format` |
| Agentic tool calls need guaranteed schema-compliant arguments | **`tool_use` with JSON Schema (`input_schema` + `"strict": true`)** | Constrained decoding eliminates syntax errors on tool arguments; plain retries only reduce frequency |
| Model replies in text instead of calling one of N extraction tools | `tool_choice: "any"` (or forced `{"type":"tool","name":"..."}` for one required tool; note newer Claude models prefer `auto` + `strict: true` or `output_config.format` when forced `tool_choice` is restricted) | `tool_choice: "auto"` without `output_config.format` allows prose responses |
| Structured output truncated mid-JSON (`stop_reason: "max_tokens"`) on large PR/doc | **Split into smaller scoped API calls and merge resulting data structures** | Pushing `max_tokens` beyond practical limits still suffers attention dilution and truncation |
| Model fabricates `"PO-00000"` for missing fields | Make potentially absent fields **optional & nullable** (`["string", "null"]`) | Required non-nullable schemas force fabrication |
| Ambiguous or extensible categories | Add `"unclear"` to enum + `"other"` with companion `other_detail` string | Open strings lose schema discipline; rigid enums force misclassification |
| Valid JSON, wrong math (`line_items != total`) | **Retry-with-error-feedback** (original doc + failed output + exact mismatch); also extract `stated_total` + `calculated_total` + `conflict_detected` | Blind retries repeat the mistake; silently overwriting `total` hides misread line items |
| Field still `null` after 3 retries with error feedback | **Check if the info exists in the source document** (e.g., only in an external exhibit) | Retries cannot extract data absent from the input |
| Cost reduction: blocking vs overnight jobs | **Message Batches API** (50% off, up to 24h window, `custom_id` partial-failure retry) for non-blocking jobs only; keep real-time API for blocking pre-merge checks | No latency SLA; **no multi-turn tool calling**; tune prompts on a small sample first; SLA math: 4h window + 24h batch = 28h <= 30h SLA |
| Same session misses bugs in code it just wrote | **Second independent Claude instance** (clean context, no generation bias) | Self-review retains generation assumptions |

### E. Orchestration, Loops & Workflow Patterns (Domain 1 & D3 Tasks 3.4–3.5)

- **Agentic Loop Control**: Branch explicitly on `stop_reason`: continue while `"tool_use"`, parse normal completion on `"end_turn"`, handle truncation on `"max_tokens"`, and handle safety refusals on `"refusal"`. Never terminate on assistant text presence (Claude emits text *alongside* `tool_use` blocks) or prose phrases ("I have completed"). Iteration caps are safety guardrails only, never the primary stopping mechanism.
- **Hub-and-Spoke Multi-Agent (`ClaudeAgentOptions` vs `AgentDefinition`)**: Coordinator's `ClaudeAgentOptions.allowedTools` must include `"Task"` (renamed `"Agent"` in newer SDK releases) and map subagents in `agents`. Each subagent's `AgentDefinition` defines `description` (tells coordinator *when* to delegate), `prompt` (system prompt), `tools` (explicit allowlist—**omitting `tools` inherits all coordinator tools!**), and optional `model`. Emit multiple spawning calls in **one coordinator response** for parallel subagents, partition scope by subtopic/source type, give goals and quality criteria rather than rigid scripts, and pass complete prior findings explicitly.
- **Prompt Chaining vs Dynamic Decomposition**:
  - Predictable, fixed aspects (security -> style -> perf; per-file -> cross-file integration) -> **Prompt Chaining**.
  - Unknown scope / open-ended (incident root-cause, adding tests to legacy repo) -> **Dynamic Adaptive Decomposition**.
- **Plan Mode vs Direct Execution**:
  - Multi-file architectural change / migration / multiple valid approaches -> **Plan Mode** (+ **Explore subagent** to isolate verbose discovery output from main context).
  - Localized single-file fix with clear scope -> **Direct Execution**.
- **Session Management**:
  - Continue work after a few known files changed -> `--resume <name>` + explicitly tell Claude which files changed.
  - Explore two divergent strategies from one baseline -> `fork_session`.
  - Major refactor invalidated most prior tool outputs -> **New session + injected structured summary**.
- **Iterative Refinement**:
  - Inconsistent transformations -> 2–3 concrete input/output examples.
  - Unfamiliar domain / hidden edge cases -> **Interview pattern** (Claude asks questions before implementing).
  - **Interacting bugs** -> bundle in **one message**; **independent issues** -> fix and verify **sequentially**.

### F. MCP & Built-In Tools (Domain 2)

- **Tool Budget**: Keep each subagent to ~4–5 role-specific tools (18 tools degrades selection and invites cross-role misuse). Give a scoped cross-role tool (e.g., `verify_fact`) for 85% high-frequency simple lookups while routing complex 15% cases through the coordinator. Constrain broad tools (`fetch_url` -> `load_document` with URL validation).
- **MCP Error Taxonomy**: Always keep `isError: true` on real failures (never mask timeouts as `results: []`, `status: "success"`!). Return:
  - `errorCategory`: `"transient"` | `"validation"` | `"business"` | `"permission"`
  - `isRetryable`: `true` (transient) vs `false` (validation/business/permission)
  - Human-readable / customer-safe explanation.
  - Subagents handle bounded local retries for transient failures and propagate unresolved errors with partial results + attempted queries.
- **MCP Tools vs MCP Resources**: **Tools** execute actions/queries; **Resources** expose read-only content catalogs (schemas, doc hierarchies, issue summaries) accessible via `@server:protocol://path` or MCP resource listing/reading to avoid repeated ad-hoc discovery tool calls.
- **Built-In Tools**: `Glob` = file path patterns (`**/*.test.tsx`); `Grep` = file content search (ripgrep); `Edit` requires a prior `Read` and a unique `old_string` (or `replace_all: true`); `Read` + `Write` = CCAR-F fallback when repeated identical blocks still prevent a unique anchor; explore incrementally (`Grep` entry points -> `Read` imports; for wrapper modules, list all exported/aliased names first then `Grep` each name).

### G. Context Management, Escalation & Provenance (Domain 5)

- **Context Preservation (4 Named Strategies: Summarization, Sliding Windows, Structured State Objects, Selective Retention)**:
  - **Structured state objects:** Pin exact amounts, dates, order IDs, and statuses in a persistent **`case_facts` block** outside summarized history.
  - **Selective retention & trimming:** Trim 40+ field tool payloads down to the 5 needed fields, have upstream subagents return dense structured facts instead of verbose prose, and keep API tool definitions lean (tool schemas consume context every turn on Messages API calls; note Claude Code defers MCP tool definitions via tool search by default).
  - **Sliding windows & targeted summarization:** Keep recent turns verbatim in a sliding window while summarizing older turns without losing pinned `case_facts`.
  - **Position-aware ordering ("lost in the middle"):** Put key summaries and instructions at the top with explicit section headers.
  - Extended codebase exploration -> **scratchpad files** at phase boundaries; crash recovery -> **structured state exports + coordinator manifest**; `/compact` when context fills with verbose discovery output.
- **Escalation Rules**:
  - Customer **explicitly asks for a human** -> **escalate immediately** (even if agent can solve it in 2 steps!).
  - Customer is **frustrated** (no explicit human demand) & issue is within policy -> acknowledge frustration, offer resolution; escalate if they reiterate.
  - Policy is **silent/ambiguous** (e.g., competitor price match) or no progress -> **escalate** with structured handoff summary (customer ID, root cause, amount, recommended action).
  - Tool returns **multiple customer matches** -> **ask for additional identifiers** (never guess heuristically).
- **Human Review & Provenance**:
  - Always check accuracy **by document type and field segment** (aggregate 97% hides 72% on one claim type).
  - Calibrate field-level confidence thresholds on a **labeled validation set** + run ongoing **stratified random sampling** of high-confidence outputs to catch drift.
  - Require structured **claim-source mappings** (`claim`, `url`/`doc`, `excerpt`, `publication_date`, `methodology`). Annotate conflicting credible sources rather than picking one arbitrarily. Annotate coverage gaps on partial failures. Render financial data as tables, news as prose, technical findings as structured lists.

---

## 3. Concrete Worked Examples (For Coach Mode)

Use these concise snippets when explaining *why* an answer works in practice.

### Structured MCP Error Payload (Task 2.2)
```json
{
  "isError": true,
  "errorCategory": "business",
  "isRetryable": false,
  "message": "Refund blocked by fraud review policy. Inform the customer that a specialist must review this request."
}
```

### Path-Scoped Rule File (`.claude/rules/terraform.md`, Task 3.3)
```markdown
---
paths:
  - "infra/**/*.tf"
---
- Name all resources `<env>_<service>_<resource>`.
- Never hardcode AWS account IDs; use variables.
```

### Isolated Skill Frontmatter (`.claude/skills/release-notes/SKILL.md`, Task 3.2)
```yaml
---
name: release-notes
description: Generate changelog entries from git commits.
context: fork
allowed-tools:
  - Read
  - Write
  - Bash(git log:*)
argument-hint: "<version-tag>"
---
```

### Non-Interactive CI Command with Guardrails (Task 3.6)
```bash
claude -p "Review this PR diff for security and logic bugs" \
  --permission-mode dontAsk \
  --allowedTools "Read,Grep,Glob,Bash(git diff *)" \
  --append-system-prompt "Focus on SQL injection and transaction boundaries." \
  --output-format json \
  --json-schema '{"type":"object","properties":{"findings":{"type":"array","items":{"type":"object","properties":{"file":{"type":"string"},"line":{"type":"integer"},"severity":{"type":"string"},"detected_pattern":{"type":"string"},"comment":{"type":"string"}},"required":["file","line","severity","detected_pattern","comment"],"additionalProperties":false}}},"required":["findings"],"additionalProperties":false}' \
  --max-turns 12 \
  --max-budget-usd 1.50
```

### Enforced Settings (`permissions` + `PostToolUse` hook, `.claude/settings.json`, Task 3.1)
```json
{
  "permissions": {
    "deny": ["Bash(rm -rf *)", "Read(.env.production)"]
  },
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "jq -r '.tool_input.file_path // empty' | xargs -r npx prettier --write"
          }
        ]
      }
    ]
  }
}
```
*(Hooks receive JSON on stdin—`tool_input.file_path` holds the edited path; exiting with code `2` from a `PreToolUse` hook blocks the tool call.)*

### Native Structured Outputs (`output_config.format`, Task 4.3)
```json
{
  "model": "claude-sonnet-4-6",
  "max_tokens": 2048,
  "output_config": {
    "format": {
      "type": "json_schema",
      "schema": {
        "type": "object",
        "properties": {
          "purchase_order_number": { "type": ["string", "null"] },
          "category": { "type": "string", "enum": ["travel", "meals", "software", "unclear", "other"] },
          "other_detail": { "type": ["string", "null"] },
          "stated_total": { "type": "number" },
          "calculated_total": { "type": "number" },
          "conflict_detected": { "type": "boolean" }
        },
        "required": [
          "purchase_order_number",
          "category",
          "other_detail",
          "stated_total",
          "calculated_total",
          "conflict_detected"
        ],
        "additionalProperties": false
      }
    }
  }
}
```
*(For agentic tool calls instead of direct JSON responses, pass the same strict schema in a tool's `input_schema` with `"strict": true` at the top level of the tool definition.)*

---

## 4. Exam Logistics, Out-of-Scope Boundaries & Official Resources

- **Official Specs (v1.2, Dec 2026):** 60 single-select scenario items (4 of 6 scenarios) · 120 minutes (2 min/item) · Passing scaled score 720 / 1,000 (~42/60) · Valid 12 months (free non-proctored renewal if on time) · Retake waits: 14d / 30d / 90d (max 4 attempts per 12 months) · OnVUE online reschedule/cancel up to 1h prior (test center: 48h prior).
- **Out-of-Scope Topics (do not waste study time):** Fine-tuning/training models, API auth/billing/OAuth/key rotation, hosting/deploying MCP server infrastructure, model weights/RLHF/Constitutional AI, embeddings/vector DB internals, Computer Use, Vision/image analysis, SSE streaming implementation, rate-limit math/pricing formulas, AWS/GCP/Azure cloud config, prompt caching internals, tokenization algorithms.
- **Official Anthropic Partner Academy Prep Courses (`anthropic-partners.skilljar.com`):**
  1. *Building with the Claude API* (D1, D4, D5)
  2. *Claude Code in Action* (D3, D2.5)
  3. *Introduction to Model Context Protocol* (D2)
  4. *AI Fluency: Framework & Foundations* & *Claude 101* (foundational)
  5. *Claude with Amazon Bedrock* & *Claude on Google Cloud* (platform context; cloud specifics out of scope for CCAR-F)
- **Curated Community Resources:**
  - Official Exam Guide v1.2 PDF (primary source of truth)
  - `claudecertprep.com` (domain breakdowns, flashcards, anti-pattern drills)
  - `github.com/scholarly360/claude-certified-architect-foundations` (unofficial architectural pattern notes)
