# Claude Certified Architect – Foundations (CCAR-F): Practice Exam Bank

> 128 scenario-based questions across 5 domains and 30 task statements | Exam Guide v1.2 (December 2026) | Passing score: 720 (scaled 100–1,000)
>
> *Aligned to the official Claude Certified Architect – Foundations Exam Guide (v1.2, December 2026) and current 2026 Anthropic API & Claude Code docs. Expanded from the 77-question community base (Olivier Legris, MIT) to 128 questions with balanced A–D distribution (32/32/32/32), leveled option lengths, scenario tagging (S1–S6), and full v1.2 + native Structured Outputs (`output_config.format`) coverage.*

---

## Exam Format (Official v1.2 Blueprint)

- **Items on real exam:** 60 scenario-based multiple-choice questions (4 options per item, single select)
- **Structure:** 4 scenarios drawn at random from the 6 official production scenarios
- **Time limit:** 120 minutes (~2 minutes per question)
- **Unanswered questions:** Scored as incorrect; no penalty for guessing
- **Scoring:** Scaled score 100–1,000; criterion-referenced passing standard of **720** (~69% raw)
- **Validity:** 12 months (free non-proctored renewal assessment if renewed on time)

Questions are grounded in realistic production deployments across Claude Code, the Claude Agent SDK, the Claude API, and Model Context Protocol (MCP). Candidates are tested on architectural judgment, configuration accuracy, and production tradeoffs rather than rote memorization.

---

## Content Domains & Weightings

| Domain | Topic | Official Weight | Questions | Count (Bank Share) |
|--------|-------|-----------------|-----------|--------------------|
| 1 | Agentic Architecture & Orchestration | 27% | Q1, Q7-Q9, Q13-Q29, Q78-Q88, Q121-Q122 | 34 (26.6%) |
| 2 | Tool Design & MCP Integration | 18% | Q2, Q30-Q40, Q89-Q98, Q123 | 23 (18.0%) |
| 3 | Claude Code Configuration & Workflows | 20% | Q4-Q6, Q10, Q41-Q54, Q99-Q104, Q124-Q125 | 26 (20.3%) |
| 4 | Prompt Engineering & Structured Output | 20% | Q11-Q12, Q55-Q68, Q105-Q112, Q126-Q127 | 26 (20.3%) |
| 5 | Context Management & Reliability | 15% | Q3, Q69-Q77, Q113-Q120, Q128 | 19 (14.8%) |

---

## Scenario Mapping

Use this mapping for **Realistic Exam Simulation** mode (draw 4 of the 6 scenarios at random and sample 60 domain-weighted questions).

| Scenario | Production Context | Primary Domains | Questions |
|----------|--------------------|-----------------|-----------|
| S1 | Customer Support Resolution Agent | D1, D2, D5 | Q1-Q3, Q13, Q21-Q24, Q30-Q32, Q34, Q36, Q69, Q71, Q78-Q79, Q85-Q86, Q90, Q92, Q113, Q115-Q116, Q122, Q128 |
| S2 | Code Generation with Claude Code | D3, D5 | Q4-Q6, Q41-Q49, Q51-Q52, Q54, Q99-Q101, Q124 |
| S3 | Multi-Agent Research System | D1, D2, D5 | Q7-Q9, Q15-Q20, Q29, Q33, Q35, Q70, Q72, Q77, Q80-Q84, Q89, Q91, Q93, Q114, Q117, Q120, Q121 |
| S4 | Developer Productivity with Claude | D2, D3, D1, D5 | Q14, Q25, Q27-Q28, Q37-Q40, Q73-Q74, Q87-Q88, Q95-Q98, Q118, Q123 |
| S5 | Claude Code for Continuous Integration | D3, D4, D1 | Q10-Q12, Q26, Q50, Q53, Q55-Q58, Q64, Q66, Q68, Q102-Q106, Q125, Q127 |
| S6 | Structured Data Extraction | D4, D5, D2 | Q59-Q63, Q65, Q67, Q75-Q76, Q94, Q107-Q112, Q119, Q126 |

---

## Domain-Task Index

### Domain 1: Agentic Architecture & Orchestration (27%)

| Task | Description | Questions |
|------|-------------|-----------|
| 1.1 | Agentic loops for autonomous task execution | Q13, Q14, Q15, Q78, Q79, Q122 |
| 1.2 | Multi-agent coordinator-subagent patterns | Q7, Q16, Q17, Q80, Q81, Q82 |
| 1.3 | Subagent invocation, context passing, spawning | Q18, Q19, Q20, Q83, Q84, Q121 |
| 1.4 | Multi-step workflows with enforcement and handoff | Q1, Q21, Q22, Q85 |
| 1.5 | Agent SDK hooks for tool call interception | Q23, Q24, Q25, Q86 |
| 1.6 | Task decomposition strategies | Q26, Q27, Q87 |
| 1.7 | Session state, resumption, and forking | Q28, Q29, Q88 |

### Domain 2: Tool Design & MCP Integration (18%)

| Task | Description | Questions |
|------|-------------|-----------|
| 2.1 | Tool interface design with clear descriptions | Q2, Q30, Q31, Q89, Q90 |
| 2.2 | Structured error responses for MCP tools | Q8, Q32, Q33, Q34, Q91, Q92 |
| 2.3 | Tool distribution across agents and tool_choice | Q9, Q35, Q36, Q93, Q94 |
| 2.4 | MCP server integration into Claude Code | Q37, Q38, Q95, Q96, Q97, Q123 |
| 2.5 | Built-in tools (Read, Write, Edit, Bash, Grep, Glob) | Q39, Q40, Q98 |

### Domain 3: Claude Code Configuration & Workflows (20%)

| Task | Description | Questions |
|------|-------------|-----------|
| 3.1 | CLAUDE.md hierarchy, scoping, permissions & hooks | Q41, Q42, Q54, Q99, Q100 |
| 3.2 | Custom slash commands and skills | Q4, Q43, Q101, Q124 |
| 3.3 | Path-specific rules for conditional convention loading | Q6, Q44 |
| 3.4 | Plan mode vs direct execution | Q5, Q45, Q46 |
| 3.5 | Iterative refinement techniques | Q47, Q48, Q49, Q51, Q52 |
| 3.6 | Claude Code in CI/CD pipelines | Q10, Q50, Q53, Q102, Q103, Q104, Q125 |

### Domain 4: Prompt Engineering & Structured Output (20%)

| Task | Description | Questions |
|------|-------------|-----------|
| 4.1 | Explicit criteria for precision and false positive reduction | Q55, Q56, Q57, Q105 |
| 4.2 | Few-shot prompting for consistency and quality | Q58, Q59, Q60, Q106 |
| 4.3 | Structured output using JSON schemas and tool use | Q61, Q62, Q107, Q108, Q112, Q126 |
| 4.4 | Validation, retry, and feedback loops | Q63, Q64, Q67, Q109 |
| 4.5 | Batch processing strategies | Q11, Q65, Q110, Q111 |
| 4.6 | Multi-instance and multi-pass review architectures | Q12, Q66, Q68, Q127 |

### Domain 5: Context Management & Reliability (15%)

| Task | Description | Questions |
|------|-------------|-----------|
| 5.1 | Conversation context preservation & token budgets | Q69, Q70, Q113, Q114, Q128 |
| 5.2 | Escalation and ambiguity resolution | Q3, Q71, Q115, Q116 |
| 5.3 | Error propagation across multi-agent systems | Q72, Q117 |
| 5.4 | Context management in large codebase exploration | Q73, Q74, Q118 |
| 5.5 | Human review workflows and confidence calibration | Q75, Q76, Q119 |
| 5.6 | Information provenance and uncertainty | Q77, Q120 |

---

## Exam Scenarios

4 of the 6 scenarios below are selected at random for each exam. Each scenario frames a set of questions.

### Scenario 1: Customer Support Resolution Agent
You are building a customer support resolution agent using the Claude Agent SDK. The agent handles high-ambiguity requests like returns, billing disputes, and account issues. It has access to your backend systems through custom MCP tools (`get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`). Target: 80%+ first-contact resolution while knowing when to escalate.

**Primary domains:** Domain 1, Domain 2, Domain 5

---

### Scenario 2: Code Generation with Claude Code
You are using Claude Code to accelerate software development for code generation, refactoring, debugging, and documentation. You need to integrate it with custom slash commands, CLAUDE.md configurations, and understand when to use plan mode vs direct execution.

**Primary domains:** Domain 3, Domain 5

---

### Scenario 3: Multi-Agent Research System
You are building a multi-agent research system using the Claude Agent SDK. A coordinator agent delegates to specialized subagents: web search, document analysis, synthesis, and report generation. The system produces comprehensive cited reports.

**Primary domains:** Domain 1, Domain 2, Domain 5

---

### Scenario 4: Developer Productivity with Claude
You are building developer productivity tools using the Claude Agent SDK. The agent helps engineers explore unfamiliar codebases, understand legacy systems, generate boilerplate, and automate repetitive tasks. Uses built-in tools (Read, Write, Bash, Grep, Glob) and MCP servers.

**Primary domains:** Domain 2, Domain 3, Domain 1

---

### Scenario 5: Claude Code for Continuous Integration
You are integrating Claude Code into CI/CD pipelines. The system runs automated code reviews, generates test cases, and provides pull request feedback. You need prompts that provide actionable feedback and minimize false positives.

**Primary domains:** Domain 3, Domain 4

---

### Scenario 6: Structured Data Extraction
You are building a structured data extraction system using Claude. The system extracts information from unstructured documents, validates output using JSON schemas, and maintains high accuracy. Must handle edge cases gracefully and integrate with downstream systems.

**Primary domains:** Domain 4, Domain 5

---

## Domain 1: Agentic Architecture & Orchestration

### Task 1.1: Design and implement agentic loops for autonomous task execution

**Q1.** Production data shows that in 12% of cases, your agent skips `get_customer` entirely and calls `lookup_order` using only the customer's stated name, occasionally leading to misidentified accounts and incorrect refunds. What change would most effectively address this reliability issue?

A) Implement a routing classifier that analyzes each request and enables only the subset of tools appropriate for that request type.
B) Add few-shot examples showing the agent always calling `get_customer` first, even when customers volunteer order details.
C) Enhance the system prompt to state that customer verification via `get_customer` is mandatory before any order operations.
D) Add a programmatic prerequisite that blocks `lookup_order` and `process_refund` calls until `get_customer` has returned a verified customer ID.

**Correct Answer: D**
When a specific tool sequence is required for critical business logic, programmatic enforcement provides deterministic guarantees that prompt-based approaches cannot. Options B and C rely on probabilistic LLM compliance. Option A addresses tool availability rather than tool ordering.

---

**Q13.** You are building a customer support agent using the Claude Agent SDK. The agent processes billing disputes by calling tools like `lookup_order`, `get_invoice`, and `process_refund`. A code review notes that after each tool call, your loop checks whether Claude's response text contains the phrase "I have completed" to decide whether to stop.

What is the primary problem with this loop termination approach?

A) Natural language phrases in assistant text are unreliable termination signals; inspect `stop_reason` and stop only when it equals `"end_turn"`.
B) The loop should exit immediately whenever any tool call returns an error, since continuing past a failure corrupts the conversation history.
C) The loop will never terminate because `process_refund` emits a structured success payload that suppresses "I have completed" from the assistant's text.
D) Checking response text for completion signals only works in synchronous loops; async Claude Agent SDK streams require an `on_complete` callback hook for termination.

**Correct Answer: A**
Inspecting `stop_reason` is the canonical method for agentic loop control: continue iterating when `stop_reason` is `"tool_use"`, stop when it is `"end_turn"`. Natural language phrases like "I have completed" are not reliable termination signals because Claude's phrasing varies across responses and prompt updates. Options B and C are based on incorrect assumptions about how tools interact with response text. Option D conflates asynchronous execution patterns with loop control logic.

---

**Q14.** A developer productivity agent investigates bug reports by calling `search_codebase`, `read_file`, and `run_tests`. During a code review, a colleague proposes adding an iteration cap: if the loop has not finished after 15 tool calls, terminate with a generic "investigation incomplete" response.

What is the correct characterization of this design?

A) Iteration caps serve as a sensible safety guardrail against runaway loops, while `stop_reason: "end_turn"` remains the primary termination signal.
B) The iteration cap should be replaced with a strict token-budget threshold, since cumulative token usage measures task completion more reliably than tool call counts.
C) Iteration caps are the recommended primary stopping mechanism because they bound production inference costs and prevent runaway agent loops.
D) Iteration caps are unnecessary if the system prompt instructs the agent to batch file reads and invoke only the minimum number of tools required.

**Correct Answer: A**
The agentic loop should terminate primarily when `stop_reason` equals `"end_turn"`, which signals that the model has finished its task. An iteration cap can serve as a safety guardrail against runaway loops, but treating it as the primary stopping mechanism means the loop may cut off legitimate multi-step investigations. Options B and C misstate recommended practice. Option D conflates prompt-based guidance with loop control: even a well-prompted agent may legitimately need many tool calls for complex investigations.

---

**Q15.** Your multi-agent research system's agentic loop appends each tool result to the conversation history before sending the next request. A teammate suggests instead storing all tool results in a separate database and providing only a summary to the model at each iteration, rather than the full result.

Under what condition would this change most likely degrade agent performance?

A) When sessions exceed 10 tool calls, because querying an external database for summaries introduces serialization latency that degrades API throughput.
B) When the model must reason across multiple prior tool outputs simultaneously to choose its next step, as summaries can omit needed details.
C) When tool outputs include binary payloads such as screenshots, charts, or file attachments that cannot be represented in text summaries.
D) When tools return results in under 200ms, since low-latency responses make appending full tool outputs to the conversation history redundant.

**Correct Answer: B**
The agentic loop depends on tool results being present in conversation history so the model can reason about what it has already discovered before deciding its next action. Summaries may omit field values, error codes, or conditional data the model needs to make correct decisions. Option C is a valid concern but not the primary performance risk for text-based research tasks. Options A and D are not recognized failure modes for this architecture.

---

**Q78.** Your customer support agent's loop checks whether the assistant response contains any `text` content block and terminates as soon as text is present. In production, the agent frequently stops mid-task after outputting "Let me look up your order right now" without ever executing the requested `lookup_order` tool.

What causes this bug, and how should the loop control logic be fixed?

A) Claude suppresses tool calls whenever a system prompt encourages conversational acknowledgments; instruct the model to emit silent tool calls with zero explanatory text.
B) Assistant turns frequently include both text and `tool_use` blocks; control the loop via `stop_reason` (`"tool_use"` vs `"end_turn"`), not text presence.
C) The Claude API splits text and tool requests across two sequential turns; add a second follow-up call whenever a response contains introductory prose before the tool payload.
D) Checking for text blocks only works when `tool_choice` is set to `"any"`; switch `tool_choice` from `"auto"` to `"any"` so the model stops emitting intermediate status messages.

**Correct Answer: B**
A single Claude response frequently includes both an assistant `text` block (e.g., explaining what it is about to check) and one or more `tool_use` blocks. Checking for text presence as a completion indicator terminates the loop prematurely before tools run. The canonical control condition is `stop_reason`: continue executing tools while `stop_reason == "tool_use"` and stop only when `stop_reason == "end_turn"`. Option A attempts a fragile prompt workaround for a loop bug. Option C misstates API behavior. Option D would trap the agent in endless tool calls and still fail to fix loop termination.

---

**Q79.** You are designing a customer support agent that handles returns, partial refunds, damaged replacements, and billing disputes. Requests are often ambiguous and depend on order history and account status discovered mid-conversation. A colleague proposes encoding every possible support path in a rigid, pre-configured decision tree that calls backend tools in a fixed sequence.

Why is a model-driven agentic loop better suited than a rigid decision tree here?

A) Pre-configured decision trees cannot invoke MCP servers because the Model Context Protocol requires an LLM to serialize every outgoing JSON-RPC tool payload dynamically.
B) Rigid decision trees consume significantly more input tokens per turn than an agentic loop because every conditional branch must be serialized into the conversation history.
C) A model-driven loop lets Claude inspect intermediate tool results in context and select the next tool dynamically across unanticipated request combinations.
D) An agentic loop eliminates the need for programmatic compliance checks because model-driven reasoning guarantees policy rules are applied in the correct order every time.

**Correct Answer: C**
High-ambiguity customer requests rarely fit cleanly into static, pre-configured tool sequences. In a model-driven agentic loop, Claude inspects each returned tool result in context and chooses the next tool based on what it actually discovered. Option A is false; MCP tools can be called programmatically. Option B confuses orchestration code with prompt tokens. Option D overstates model-driven loops: critical business rules still require programmatic enforcement via hooks or prerequisite gates.

---

**Q122.** Your customer support service uses the Messages API inside an agentic loop that also parses a final structured JSON resolution payload once tool calls finish. After a busy week, logs show two silent parser crashes: one response was cut off mid-JSON when a long multi-item refund hit the output limit, and another returned a safety refusal instead of JSON. Currently, the loop only checks `stop_reason == "tool_use"` and unconditionally passes every non-tool response to `json.loads()`.

How should you harden the loop's termination and response handling?

A) Branch explicitly on `stop_reason` (`"tool_use"`, `"end_turn"`, `"max_tokens"`, `"refusal"`) and parse JSON only when `"end_turn"` completes normally.
B) Wrap `json.loads()` in a generic `try/except` block that appends `"}"` to truncated payloads and returns an empty refund record on refusal.
C) Remove `stop_reason` checks completely and detect completion by checking whether the assistant's final text block starts with `"{"` and ends with `"}"`.
D) Set `max_tokens` to the model's absolute maximum ceiling on every turn so truncation and refusal responses can never reach the downstream parser.

**Correct Answer: A**
Production loops must inspect `stop_reason` explicitly before parsing final outputs: continue on `"tool_use"`, parse normal completion on `"end_turn"`, handle truncation cleanly on `"max_tokens"` (for example by splitting the work), and handle safety refusals on `"refusal"` rather than feeding invalid text to a JSON parser. Option B corrupts partial data. Option C is brittle and breaks on nested or truncated JSON. Option D cannot prevent refusals and does not replace explicit `stop_reason` branching.

---

### Task 1.2: Orchestrate multi-agent systems with coordinator-subagent patterns

**Q7.** After running on "impact of AI on creative industries," each subagent completes successfully but the final reports cover only visual arts, missing music, writing, and film production. The coordinator decomposed the topic into: "AI in digital art creation," "AI in graphic design," and "AI in photography." What is the most likely root cause?

A) The document analysis agent is filtering out sources related to non-visual creative industries due to overly restrictive relevance criteria.
B) The coordinator agent's task decomposition is too narrow, resulting in subagent assignments that don't cover all relevant domains.
C) The web search agent's queries are not comprehensive enough and need to be expanded to cover more creative industry sectors.
D) The synthesis agent lacks instructions for identifying coverage gaps in the findings it receives from other agents.

**Correct Answer: B**
The coordinator's logs reveal the root cause directly: it decomposed "creative industries" into only visual arts subtasks. The subagents executed their assigned tasks correctly. The problem is what they were assigned.

---

**Q16.** Your multi-agent research system uses a coordinator that always routes every query through all four subagents (web search, document analysis, synthesis, and report generation) regardless of query complexity. For a simple factual question like "What year was the Anthropic API released?", the system takes 45 seconds and incurs unnecessary cost.

What design change most directly addresses this?

A) Replace the coordinator with a deterministic routing table that maps detected query keywords and regex patterns to fixed subagent execution pipelines.
B) Consolidate the four-agent pipeline down to two generalists by merging web search and document analysis into a single retrieval subagent.
C) Configure each subagent to inspect the incoming query independently and self-select into or out of the execution pipeline based on confidence.
D) Update the coordinator to dynamically invoke only the subagents required for each query's complexity and type instead of the full pipeline.

**Correct Answer: D**
A coordinator that always runs the full pipeline regardless of query complexity wastes resources and adds latency for simple requests. The correct design is a coordinator that evaluates the query and selects only the subagents needed for that specific task. Option A replaces adaptive intelligence with a brittle keyword table. Option C distributes coordination logic across subagents, breaking the hub-and-spoke pattern and reducing observability. Option B reduces capability unnecessarily instead of improving routing logic.

---

**Q17.** A coordinator agent in your research system has delegated document analysis to a subagent. After the subagent finishes, the coordinator notices the findings are incomplete: the subagent covered only three of the five specified sources. The coordinator needs to get the remaining two sources analyzed.

What is the correct approach for re-delegating this work?

A) The coordinator should re-invoke the document analysis subagent with an explicit prompt specifying only the two missing sources, including the previously completed findings as context.
B) Send all five sources again to a new document analysis subagent instance, which will re-analyze the three already-completed sources along with the two missing ones.
C) Invoke the synthesis agent with the partial findings and instruct it to infer what the missing sources likely contain based on patterns from the three completed analyses.
D) Let the coordinator generate its own analysis of the remaining two sources directly, rather than spawning another subagent delegation.

**Correct Answer: A**
The coordinator's role includes evaluating output for gaps and re-delegating targeted work to close those gaps. Re-invoking the subagent with only the unfinished sources and providing the completed findings as context is efficient and correct. Option C asks synthesis to fabricate content, which undermines report accuracy. Option B wastes resources by re-processing already-completed sources. Option D bypasses the coordinator-subagent architecture and ignores the subagent's specialization.

---

**Q80.** In your multi-agent research system, the coordinator clarifies the user's constraints over three turns (requiring European regulatory sources from 2024 onward) and then delegates research to the web search subagent with the prompt "Search for AI compliance trends." The subagent returns US articles from 2021.

Why did the subagent ignore the user's stated constraints?

A) Subagents run in isolated context and do not inherit coordinator history; pass every user constraint explicitly inside the delegation prompt.
B) The coordinator forgot to enable the `inherit_history: true` flag on the subagent's `AgentDefinition`, which defaults to false for web search agents.
C) Subagent context inheritance only propagates the most recent user message, so constraints established three turns earlier were truncated before delegation.
D) The web search MCP server filters out geographic and temporal parameters unless they are supplied in a project-level `.mcp.json` environment block.

**Correct Answer: A**
In the Claude Agent SDK, subagents execute in completely isolated contexts and do not automatically inherit parent conversation history or share memory across invocations. Every constraint, goal, or prior finding a subagent needs must be passed explicitly in its prompt. Options B and C invent nonexistent inheritance behaviors. Option D confuses server configuration with task-level delegation context.

---

**Q81.** Your coordinator spawns three parallel web search subagents to research "enterprise adoption of cloud-native databases." When all three finish, 70% of the returned articles are duplicates because each subagent ran nearly identical broad queries.

How should the coordinator change its delegation strategy?

A) Switch from parallel `Task` tool calls to sequential execution so each subagent can inspect prior URLs before issuing its own search queries.
B) Keep identical broad prompts across all three subagents, but add a post-processing deduplication hook on the coordinator to strip duplicate URLs afterward.
C) Restrict the research pipeline to a single web search subagent with a higher iteration limit so one search history naturally prevents query overlap.
D) Partition the research scope across parallel subagents by distinct subtopics or source types so each worker covers non-overlapping ground.

**Correct Answer: D**
Effective coordinator decomposition partitions scope across parallel subagents—by distinct subtopics, dimensions, or source types—so each worker covers non-overlapping ground without sacrificing parallelism. Option A throws away parallel latency gains. Option B wastes search calls and tokens on redundant work before discarding 70% of it. Option C eliminates the throughput and specialization benefits of parallel research.

---

**Q82.** A teammate building your multi-agent research pipeline proposes letting the web search subagent send its findings directly to the document analysis subagent, which then calls the synthesis subagent directly—bypassing the coordinator after the initial prompt to save round trips.

What is the main risk of replacing hub-and-spoke coordination with direct subagent-to-subagent chaining?

A) Direct subagent-to-subagent delegation is rejected at runtime by the Claude Agent SDK because only root-level agents are permitted to hold the `"Task"` tool.
B) Bypassing the coordinator weakens observability, consistent error handling, and controlled routing—making coverage gaps and partial failures harder to manage.
C) Chaining subagents directly causes each downstream agent to inherit the full raw tool history of every upstream agent, rapidly exhausting the synthesis context window.
D) Removing the coordinator prevents parallel execution inside each subagent because `tool_choice` defaults to sequential mode outside a hub-and-spoke topology.

**Correct Answer: B**
In a hub-and-spoke architecture, routing all inter-subagent communication through the coordinator provides centralized observability, uniform error recovery, gap evaluation, and controlled context passing. Direct peer chaining fragments error handling and hides intermediate failures or incomplete coverage from the orchestrator. Options A, C, and D misstate SDK mechanics.

---

### Task 1.3: Configure subagent invocation, context passing, and spawning

**Q18.** You are building a coordinator that delegates research tasks to subagents using the `Task` tool (named `Agent` in newer Claude Agent SDK releases). When you test the system, the coordinator cannot invoke any subagents. Reviewing the coordinator's `ClaudeAgentOptions`, you notice `allowedTools` is set to `["web_search", "read_document"]`.

What is the most likely cause of the failure?

A) The `Task` tool requires an explicit `subagent_endpoint` configuration before it can be invoked.
B) The coordinator's system prompt does not include instructions to use the `Task` tool, so the model never attempts to call it.
C) `"Task"` is not included in the coordinator's `allowedTools`, so it cannot spawn subagents.
D) Subagent invocation requires the coordinator to be running in plan mode rather than direct execution mode.

**Correct Answer: C**
For a coordinator to spawn subagents in the Claude Agent SDK, the subagent spawning tool (`"Task"`, renamed `"Agent"` in newer SDK releases) must be explicitly included in the coordinator's `ClaudeAgentOptions.allowedTools` (whereas individual subagents inside `agents` use `AgentDefinition.tools` to scope their own tools). Option A describes a nonexistent parameter. Option B conflates prompt instructions with capability gating. Option D conflates plan mode with subagent spawning.

---

**Q19.** Your multi-agent research system has a web search subagent that consistently returns findings without identifying which sources correspond to which claims. When the synthesis agent receives these findings, it cannot produce properly cited reports.

What is the correct fix during context passing from the web search subagent to the synthesis agent?

A) Use structured output separating claim content from metadata (source URLs, publication dates, page numbers) and pass it to the synthesis agent.
B) Configure the web search subagent to return only raw source URLs and have the synthesis agent fetch each page directly to reconstruct the claims.
C) Instruct the synthesis agent to execute targeted web searches during report drafting so it can verify and re-locate the original source URLs.
D) Have the coordinator concatenate all subagent text outputs into a single transcript block, allowing the synthesis agent to infer citations from context.

**Correct Answer: A**
Structured data formats that separate content from metadata ensure that claim-source mappings survive the handoff between agents. When context is passed as unstructured text, citation information is easily lost. Option C introduces redundant work and potentially different search results. Option D risks losing the claim-source associations during concatenation. Option B is extremely inefficient and requires the synthesis agent to redo retrieval work.

---

**Q20.** A coordinator needs to research three independent subtopics in parallel: market trends, competitor analysis, and regulatory environment. Each requires a separate web search subagent. How should the coordinator spawn these subagents to maximize throughput?

A) Use a single subagent with three separate prompts in sequence, passing prior results as context for each subsequent prompt.
B) Route all three subtopics through a single subagent sequentially, sharing context between them to reduce total memory usage.
C) Emit all three `Task` tool calls in a single coordinator response, which allows the subagents to run in parallel.
D) Spawn the subtopics sequentially: start the first subagent, wait for its result, then start the second, and so on, to avoid context conflicts.

**Correct Answer: C**
The Claude Agent SDK supports parallel subagent execution by emitting multiple `Task` tool calls in a single coordinator response. This maximizes throughput for independent subtopics that do not depend on each other's results. Option D introduces unnecessary serial latency. Option B assumes a dependency that the question does not establish. Option A collapses three specialists into one sequential process, eliminating parallelism.

---

**Q83.** Your research coordinator's delegation prompt gives the web search subagent a rigid 12-step script: exact query strings to run, exact number of pages to open per query, and exact order to inspect results. Whenever an initial query returns sparse or unexpected results, the subagent mechanically finishes the script instead of pivoting to better terms, producing thin research.

How should you redesign the coordinator's delegation prompts?

A) Expand the rigid script with conditional fallback branches covering every anticipated empty-result or low-relevance search scenario in advance.
B) Remove all guidance from the delegation prompt except the bare topic title so the subagent has unconstrained freedom to choose its own research scope and format.
C) Specify research goals, scope boundaries, and quality criteria rather than step-by-step scripts so the subagent can adapt to findings.
D) Move the 12-step search script into the subagent's static `AgentDefinition` system prompt and pass only the topic keyword at runtime.

**Correct Answer: C**
Coordinator prompts work best when they specify clear objectives, scope boundaries, and quality criteria rather than micro-managing step-by-step procedures. Goal-oriented delegation lets the subagent adapt its queries and follow promising leads based on what it actually discovers. Options A and D preserve the brittle procedural approach. Option B omits the scope and quality bar needed to keep research focused.

---

**Q84.** In your multi-agent research pipeline, the web search subagent finishes first and returns 12 structured findings, followed by the document analysis subagent returning 8 extracted tables. When the coordinator then invokes the synthesis subagent with "Combine the findings into an executive report," the synthesis agent replies that it has no findings to synthesize.

What did the coordinator fail to do?

A) Include the complete web search and document analysis findings directly in the synthesis subagent's prompt, since subagents share no memory.
B) Invoke all three subagents inside a single `fork_session` call so the synthesis agent can read the search and analysis tool outputs from the shared branch history.
C) Grant the synthesis subagent `"Task"` in its `allowedTools` array so it can pull completed transcripts directly from the web search and document analysis subagents.
D) Enable persistent cross-agent memory in `.claude/settings.json` so outputs from completed `Task` tool calls are automatically mounted into subsequent subagents.

**Correct Answer: A**
Because each subagent runs with isolated context and no automatic shared memory, the coordinator must pass complete prior findings directly into the synthesis subagent's prompt. Option B misuses `fork_session`, which branches from a shared baseline rather than merging independent subagent results. Option C breaks hub-and-spoke isolation. Option D describes a nonexistent settings feature.

---

**Q121.** Your multi-agent research coordinator registers a `citation_verifier` subagent in `ClaudeAgentOptions.agents` using an `AgentDefinition` containing `description: "General helper"` and `prompt: "Verify citations in the draft report."` — leaving the `tools` field omitted. In staging, two problems appear: the coordinator rarely delegates verification to `citation_verifier`, and when it does, the subagent unexpectedly runs `Bash` and `Write` tools that belong only to the coordinator.

What explains both issues, and how should you fix the `AgentDefinition`?

A) `AgentDefinition` defaults to read-only mode unless `model: "opus"` is set; add `model: "opus"` and move `citation_verifier` into `.mcp.json` so the coordinator discovers it.
B) Omitting `tools` inherits all coordinator tools and a vague `description` hurts routing; set an explicit read-only `tools` list and a specific `description`.
C) `AgentDefinition` requires `allowedTools: []` to block shell access and a `PreToolUse` hook inside the coordinator to rewrite every generic subagent description at runtime.
D) The coordinator ignores subagent `description` fields entirely and routes strictly by dictionary key order; rename the key to `01_verify` and disable `Bash` globally.

**Correct Answer: B**
In the Claude Agent SDK, `AgentDefinition.description` tells the coordinator *when* to delegate to that subagent (so `"General helper"` causes missed routing), and omitting `AgentDefinition.tools` causes the subagent to inherit **all** tools from the parent coordinator (violating least privilege). Providing a clear, specific `description` and an explicit read-only `tools` allowlist resolves both issues cleanly. Options A, C, and D misstate `AgentDefinition` fields and routing behavior.

---

### Task 1.4: Implement multi-step workflows with enforcement and handoff patterns

**Q21.** Your customer support agent handles account closure requests. The workflow requires: (1) verify customer identity via `get_customer`, (2) check for active subscriptions via `check_subscriptions`, (3) process closure via `close_account`. Production logs show the agent occasionally calls `close_account` before completing the identity verification step, resulting in unauthorized account closures.

A colleague suggests adding a system prompt instruction: "Always verify identity before closing accounts." What is the most effective approach?

A) The system prompt instruction is sufficient because it explicitly specifies the required ordering constraint.
B) Deploy a lightweight routing classifier upstream of the agent loop that inspects intent and pre-filters the available tool schema to relevant tools per turn.
C) Add a few-shot sequence in the system prompt illustrating `get_customer`, `check_subscriptions`, and `close_account` in order alongside explicit ordering rules.
D) Enforce a programmatic prerequisite blocking `close_account` until `get_customer` returns a verified customer ID.

**Correct Answer: D**
When a tool ordering requirement has serious consequences (unauthorized account closures), programmatic enforcement provides deterministic guarantees. Prompt instructions have a non-zero failure rate even when explicit. Option A relies on probabilistic compliance, which the logs already show is insufficient. Option C improves the odds but still does not guarantee compliance. Option B addresses tool selection rather than ordering enforcement.

---

**Q22.** A customer contacts your support agent about three issues in a single message: a billing charge dispute, a missing order, and a request to update their email address. The agent processes these sequentially, taking 3-4 minutes per request. A senior architect suggests you redesign the handling approach.

What design change would most improve efficiency while maintaining accuracy?

A) Delegate all three issues to a single specialized "multi-issue" subagent that handles complex requests with multiple concerns.
B) Instruct the agent to address only the highest-priority issue per conversation turn and ask the customer to submit separate tickets for the remaining issues.
C) Decompose the three concerns into distinct investigation items and process each in parallel using shared customer context, then compile a unified response.
D) Process the three issues sequentially but cache intermediate results so subsequent issues benefit from data already retrieved.

**Correct Answer: C**
When a customer presents multiple independent concerns, decomposing them into parallel investigation items dramatically reduces latency. Each concern can be investigated simultaneously using the shared customer context already retrieved. Option B creates a poor customer experience and extra work for the customer. Option D improves caching but does not eliminate the serial bottleneck. Option A creates an undifferentiated subagent that doesn't reflect the coordinator-subagent specialization pattern.

---

**Q85.** Your customer support agent escalates a complex billing dispute mid-conversation by calling `escalate_to_human`. Human support specialists work in a separate ticketing queue and do not have access to the raw AI conversation transcript. Currently, the escalation payload only sends `{"reason": "needs human review"}`, forcing specialists to ask the customer to repeat everything from scratch.

What should the escalation handoff protocol include?

A) The full raw JSON array of every MCP tool request and response from the session so specialists can manually inspect backend payloads for anomalies.
B) Only the customer's verified email address and order number, allowing the specialist to re-run the entire investigation fresh without inheriting potential AI errors.
C) A sentiment score and customer frustration rating alongside the final user message so specialists can prioritize tone before re-gathering account details.
D) A structured handoff summary containing customer details (verified ID), root cause analysis, relevant figures (such as refund amount), and recommended next actions.

**Correct Answer: D**
When human agents lack access to the conversation transcript, a structured handoff summary gives them everything needed to pick up seamlessly: verified customer details, root cause analysis, concrete amounts/statuses, and recommended actions. Option A dumps noisy raw tool payloads that are slow to parse. Options B and C omit the diagnostic work already completed, forcing customers to repeat themselves.

---

### Task 1.5: Apply Agent SDK hooks for tool call interception and data normalization

**Q23.** Your customer support agent integrates with three backend MCP tools: a legacy billing system returning Unix timestamps, an order management system returning ISO 8601 dates, and a subscription service returning numeric status codes (1=active, 2=paused, 3=cancelled). The agent frequently misinterprets these heterogeneous formats when reasoning about customer records.

What is the most appropriate architectural fix?

A) Update each backend microservice to emit uniform ISO 8601 dates and string status labels before exposing them via MCP.
B) Add `PostToolUse` hooks to intercept each tool's output and normalize dates, timestamps, and status codes before the model reads them.
C) Document each backend's exact payload schema—Unix epoch offsets, ISO 8601 strings, and integer enum mappings—inside the system prompt with conversion examples for the model to follow.
D) Attach an output-validation pass after the agent generates its final customer reply to parse and reformat any inconsistent dates or numeric status codes before delivery.

**Correct Answer: B**
`PostToolUse` hooks are the correct mechanism for intercepting and transforming tool results before the model processes them. This ensures the model always sees normalized data regardless of backend heterogeneity. Option A requires backend changes that may not be feasible and introduces coupling. Option C relies on probabilistic compliance and adds token overhead. Option D applies normalization after the model has already reasoned on inconsistent data, which cannot repair any incorrect conclusions already made.

---

**Q24.** Your customer support agent has a policy: refunds above $500 require manager approval and must not be processed autonomously. Your system prompt states "Do not process refunds above $500 without manager approval." Production logs show this rule is violated in approximately 3% of cases.

What is the most effective way to guarantee compliance?

A) Configure an asynchronous post-execution audit hook that inspects completed `process_refund` payloads and automatically issues a reversal transaction whenever an amount exceeds $500.
B) Provide 10 multi-turn few-shot examples in the system prompt showing edge cases around the $500 boundary where the agent halts autonomous execution and escalates for manager sign-off.
C) Strengthen the system prompt language: "You are strictly forbidden from processing refunds above $500 without explicit manager approval under any circumstances."
D) Intercept `process_refund` calls with a hook that checks the amount and blocks execution or routes to manager approval when it exceeds $500.

**Correct Answer: D**
Business rules that require guaranteed compliance must be enforced programmatically, not through prompt instructions alone. A hook that intercepts `process_refund` calls before execution provides deterministic enforcement regardless of how the model interprets the system prompt. Options B and C both improve adherence probabilistically but cannot guarantee zero violations. Option A runs after the action has already been taken, which means the policy violation has already occurred.

---

**Q25.** A developer productivity agent has a `PostToolUse` hook that transforms raw Bash output. Currently the hook appends a formatted summary but also preserves the full raw output in the result passed to the model. Sessions exploring large codebases are hitting context limits faster than expected.

What change would most effectively reduce unnecessary context consumption from tool results?

A) Disable the `PostToolUse` hook entirely and let the model parse raw Bash stdout directly.
B) Replace the `PostToolUse` hook with a `PreToolUse` command rewriter that appends flags like `--quiet` or `| head` to every Bash invocation before execution.
C) Increase the model's `max_tokens` output limit and allocate a larger completion budget so the request can accommodate both raw stdout and formatted summaries.
D) Update the hook to return only the formatted summary to the model, stripping out the verbose raw Bash output.

**Correct Answer: D**
`PostToolUse` hooks can trim verbose tool outputs to only the relevant data before the model processes them. Keeping both raw and summary output doubles the context consumption from each tool call. Modifying the hook to return only the formatted summary addresses the root cause directly. Option A removes normalization benefits. Option C increases output capacity but does not address the growing input context. Option B would require significant changes to tool invocation patterns and may not be feasible for all commands.

---

**Q86.** Your billing support agent can issue courtesy account credits via `apply_credit`. Compliance requires that credits never be applied to accounts with an active fraud hold, and any such attempt must redirect to a human compliance specialist. Prompt instructions alone still fail on 2% of edge-case conversations.

Which approach provides the required guarantee?

A) Add a pre-execution tool-call interception hook that checks fraud-hold status before `apply_credit` runs, blocking execution and redirecting to escalation.
B) Add a `PostToolUse` hook on `apply_credit` that inspects the credit confirmation receipt and automatically emails the compliance team whenever an account has a fraud hold.
C) Set `tool_choice: "auto"` and expand the `apply_credit` tool description with bold compliance warnings instructing Claude to call `escalate_to_human` on held accounts.
D) Run a second independent Claude instance after the conversation concludes to audit whether `apply_credit` was improperly invoked on any fraud-held accounts.

**Correct Answer: A**
Deterministic compliance rules that must never fail require a pre-execution tool-call interception hook that blocks the policy-violating action before it executes and redirects to the escalation workflow. Options B and D only detect violations after the credit has already been issued. Option C relies on probabilistic prompt/description adherence, which still carries a non-zero failure rate.

---

### Task 1.6: Design task decomposition strategies for complex workflows

**Q26.** You are building an automated code review system using Claude. The review must cover three aspects for every pull request: security vulnerabilities, style compliance, and performance implications. Each aspect has clear, defined criteria documented in your engineering handbook.

Which decomposition strategy is most appropriate?

A) Spawn three fully independent agents without shared context, then merge their outputs in a final aggregation step.
B) A single comprehensive pass that examines all three aspects simultaneously to capture cross-cutting concerns.
C) Prompt chaining with sequential focused passes: one pass per review aspect (security, style, performance), each with dedicated criteria.
D) Dynamic adaptive decomposition: have the agent start by scanning the full PR and generate a review plan based on what it finds.

**Correct Answer: C**
When a workflow has predictable, well-defined aspects that must each be covered, prompt chaining with sequential focused passes is the appropriate pattern. Each pass dedicates full attention to one concern rather than dividing attention across all three. Option D uses dynamic decomposition for a workflow whose structure is already known, adding unnecessary overhead. Option B suffers from the attention dilution problem that prompt chaining is designed to solve. Option A loses cross-file integration context by fully isolating the three agents.

---

**Q27.** An engineering team asks you to design a Claude-based system to investigate a production incident. The system must root-cause a bug that was introduced somewhere in the past two weeks across an unknown set of files and services. The scope of the investigation cannot be known in advance.

Which decomposition approach is most appropriate?

A) Run a single-pass search across all commits and file diffs from the past two weeks, then emit a static ranked list of suspect files for an engineer to inspect manually.
B) Use dynamic adaptive decomposition: map affected services and timelines first, then generate and reprioritize subtasks as findings emerge.
C) Use prompt chaining with a fixed pipeline of diagnostic stages—fetching error logs, inspecting recent config diffs, and tracing RPC calls—executed strictly in predefined order.
D) Split the work between two independent agents—one reading logs and one reading source code—that report separate findings to a human operator.

**Correct Answer: B**
Open-ended investigation tasks with unknown scope require dynamic adaptive decomposition, where the agent builds its investigation plan based on intermediate findings rather than following a fixed sequence. A static prompt chain cannot adapt when the investigation reveals unexpected service dependencies or anomalous patterns. Option C is appropriate for predictable multi-aspect reviews, not exploratory investigations. Option D removes the coordinating intelligence and requires human intervention for synthesis. Option A is a single-pass heuristic that does not apply the model's reasoning capability.

---

**Q87.** You are tasked with using a Claude Agent SDK developer tool to "add comprehensive tests to a poorly documented legacy codebase" spanning 180 modules with unknown coupling.

Which task decomposition strategy should the agent follow?

A) Iterate alphabetically through all 180 files in a fixed prompt chain, generating unit tests for each file in isolation before moving to the next module.
B) First map the repository structure and identify high-impact areas, then build a prioritized test plan that adapts as hidden dependencies are discovered.
C) Instruct the agent to read all 180 source files into a single upfront context window so it can generate the entire integration test suite in one coherent pass.
D) Spawn 180 parallel subagents—one per module—without shared context so every file receives unit tests simultaneously in minimal wall-clock time.

**Correct Answer: B**
Open-ended engineering goals like adding tests to an unfamiliar legacy codebase require adaptive decomposition: map structure first, target high-impact areas, and refine the plan as real module dependencies emerge. Option A wastes effort on low-value code and ignores coupling. Option C overflows context and triggers severe attention dilution. Option D duplicates setup/fixture work and misses cross-module dependencies.

---

### Task 1.7: Manage session state, resumption, and forking

**Q28.** A developer has been using Claude Code to investigate a legacy authentication service. After several hours, they have built up a detailed session with findings about the service's token validation logic. They need to step away and return tomorrow. Three core files in the authentication module will be modified overnight by another team.

What is the most reliable approach for resuming the investigation productively the next day?

A) Run `--resume <session-name>` and inform the agent which specific files changed overnight so it re-analyzes them with prior context.
B) Discard the existing session and start a clean one from scratch, since any overnight repository modification invalidates all cached tool outputs and breaks session continuity.
C) Resume the named session without mentioning file changes; the agent automatically detects modified files when it next reads them.
D) Invoke `fork_session` at the end of the workday to snapshot the investigation state onto a separate branch, then resume that forked session the next morning without extra context.

**Correct Answer: A**
When resuming a session after code modifications, the correct approach is to use `--resume <session-name>` to continue the named session and explicitly inform the agent about which files changed so it can target re-analysis appropriately. Option B is overly conservative: starting fresh is appropriate when prior tool results are broadly stale, but when only a few known files changed, resumption with targeted context about those changes is more efficient. Option C is incorrect because the agent does not automatically detect file changes on resume. Option D misuses `fork_session`, which is designed for exploring divergent approaches from a shared baseline, not for session continuity across time gaps.

---

**Q29.** You are leading a research investigation using Claude Code. You have completed an initial analysis of a competitor's public API documentation and want to explore two divergent architectural approaches for your response strategy: one focused on feature parity, one focused on differentiation. You want both explorations to start from the same analysis baseline.

Which session management approach best fits this scenario?

A) Run two separate new sessions, each with a copy of the analysis findings injected as context in the initial prompt.
B) Use `--resume` to resume the current session twice in parallel, once for each exploration direction.
C) Use `fork_session` to create two independent branches from the current session, then explore each approach in its respective branch.
D) Continue in the same session, exploring one approach, then using `/compact` to clear context before exploring the second approach.

**Correct Answer: C**
`fork_session` is designed precisely for this scenario: creating independent branches from a shared analysis baseline to explore divergent approaches. Each branch inherits the common findings and can be explored independently without contaminating the other. Option A requires duplicating context and does not preserve the live session state. Option B describes a mechanism that does not work this way: `--resume` continues a single session sequentially, not in parallel branches. Option D uses `/compact` destructively, losing the baseline context needed for the second exploration.

---

**Q88.** Last week, you ran a long Claude Code investigation session named `billing-audit` that read 40 files and captured dozens of tool outputs. Over the weekend, another team merged a major refactor that renamed directories, split core services, and altered database schemas across almost all of those files. You need to continue auditing the billing domain today.

Should you resume the old session or start a fresh one?

A) Run `--resume billing-audit` and immediately continue asking questions; Claude Code refreshes all prior tool results automatically from disk on startup.
B) Call `fork_session` on `billing-audit` so the stale tool outputs stay isolated in the parent branch while the fork operates against the refactored codebase.
C) Start a fresh session seeded with a concise structured summary of still-valid findings rather than resuming broadly stale tool results.
D) Run `--resume billing-audit` and execute `/compact` twice to purge outdated file reads while keeping the original conversation thread intact.

**Correct Answer: C**
Use `--resume` when prior context is mostly valid (and only a few known files changed, which you explicitly list). When a broad refactor invalidates most earlier tool outputs, starting a fresh session with an injected structured summary is far more reliable than letting stale tool results mislead the agent. Option A is false; resumed sessions retain cached prior tool results. Option B copies the same stale baseline into the fork. Option D compresses stale data into summaries rather than replacing it with current code.

---

## Domain 2: Tool Design & MCP Integration

### Task 2.1: Design effective tool interfaces with clear descriptions and boundaries

**Q2.** Production logs show the agent frequently calls `get_customer` when users ask about orders, instead of calling `lookup_order`. Both tools have minimal descriptions and accept similar identifier formats. What's the most effective first step to improve tool selection reliability?

A) Add 5-8 few-shot conversation examples to the system prompt demonstrating correct tool selection when users supply ambiguous identifiers.
B) Implement a pre-processing routing layer that parses each user message before the model turn and injects only the keyword-matched tool definition.
C) Expand tool descriptions with input formats, example queries, edge cases, and clear boundaries on when to choose each over similar tools.
D) Consolidate both functions into a single unified `lookup_entity` tool that accepts any identifier string and routes queries internally at runtime.

**Correct Answer: C**
Tool descriptions are the primary mechanism LLMs use for tool selection. Option C directly addresses the root cause. Few-shot examples (A) add token overhead without fixing the underlying issue. A routing layer (B) is over-engineered. Consolidating tools (D) requires more effort than a "first step" warrants.

---

**Q30.** Your customer support agent has a `lookup_order` tool that is called at the right times, but frequently returns errors. Logs show the agent passes free-text descriptions like "order from last Tuesday" instead of the required ISO-8601 timestamp format. The tool description reads: "Retrieves order details given a date or identifier." No examples or format constraints are provided.

What change to the tool definition would most directly reduce these input format errors?

A) Add strict JSON Schema validation on the MCP server to reject free-text date strings and return a descriptive validation error so the model retries with ISO-8601.
B) Add explicit input format constraints, accepted value formats, and concrete examples directly to the tool description.
C) Split `lookup_order` into separate `lookup_order_by_id` and `lookup_order_by_date` tools to reduce parameter ambiguity.
D) Add a dedicated formatting directive to the system prompt reminding the model to convert relative date expressions like "last Tuesday" into ISO-8601 timestamps before calling `lookup_order`.

**Correct Answer: B**
Tool descriptions are the primary mechanism the model uses to understand how to call a tool. Adding format constraints and examples directly to the description gives the model the information it needs at decision time. Option D adds token overhead in the system prompt but is more fragile than a tool-specific description. Option A adds validation but does not prevent the model from sending malformed inputs in the first place, creating unnecessary error cycles. Option C addresses a different problem (disambiguation) rather than the format guidance issue.

---

**Q31.** Your customer support agent has three tools with overlapping names and descriptions: `get_account_info` ("Get information about the account"), `fetch_account_details` ("Fetch account details"), and `retrieve_customer_record` ("Retrieve customer information"). All three call different backend systems with different data. The agent frequently picks the wrong tool.

Which approach most effectively resolves the misrouting?

A) Keep the existing tool definitions, query them sequentially on each customer turn, and merge their payloads in a post-processing step.
B) Consolidate all three backend integrations into a single unified `lookup_customer` tool that accepts an enum `source` parameter specifying which underlying system to query.
C) Add a routing table in the system prompt that maps specific customer inquiry patterns to `get_account_info`, `fetch_account_details`, or `retrieve_customer_record` while keeping the tool definitions unchanged.
D) Rename each tool after its backend data source and rewrite its description to clarify returned fields, origin, and intended use case.

**Correct Answer: D**
Ambiguous or overlapping tool names and descriptions cause misrouting. Renaming tools to reflect their distinct backends and writing descriptions that explain what each one returns, where its data comes from, and when to use it are the right fixes. Option C may reduce misrouting but does not fix the root problem: the tool descriptions themselves are indistinguishable. Option B collapses three specialized tools into one generic tool with a parameter, which shifts the burden of correct routing back to the model in a less structured way. Option A is not a viable architecture.

---

**Q89.** Your research agent exposes a single generic MCP tool named `analyze_document` that takes a `mode` string and attempts to extract statistics, summarize prose, or fact-check claims depending on vague caller text. Logs show frequent parameter mismatches and inconsistent output schemas across tasks.

How should you redesign this tool interface?

A) Split `analyze_document` into purpose-specific tools (`extract_data_points`, `summarize_content`, `verify_claim_against_source`) with distinct contracts.
B) Keep `analyze_document` as a single generic endpoint and append a 500-word mode reference table to the system prompt detailing each supported analysis behavior.
C) Replace the `mode` string with a raw free-text `instructions` parameter so the model can describe the exact analysis behavior dynamically on every invocation.
D) Add a `PostToolUse` hook that inspects the returned payload from `analyze_document` and automatically retries the call whenever the output shape looks unexpected.

**Correct Answer: A**
Splitting an overloaded generic tool into focused, purpose-specific tools with explicit input/output contracts eliminates parameter ambiguity and gives Claude crisp selection boundaries. Option B bloats the system prompt without fixing the overloaded schema. Option C makes the contract even looser. Option D treats symptoms after bad tool calls instead of fixing the interface design.

---

**Q90.** You recently rewrote the tool descriptions for `get_customer` and `lookup_order` with crisp input formats, boundaries, and examples. Despite clean descriptions, the support agent still routes every message containing the word "account" to `get_customer`—even when the user says "check the shipping status on my account's latest order."

What overlooked source is most likely overriding your improved tool descriptions?

A) Claude ignores MCP tool descriptions whenever a session exceeds five turns, falling back to alphabetical tool name matching on later messages.
B) The MCP server is stripping custom descriptions during JSON-RPC handshake serialization unless `strict_descriptions: true` is declared in `.mcp.json`.
C) Keyword-sensitive wording in the system prompt is creating an unintended tool association that overrides your updated tool descriptions.
D) Setting `tool_choice: "auto"` causes Claude to match user prompt nouns directly against tool parameter names instead of reading tool description text.

**Correct Answer: C**
System prompt wording strongly influences tool selection: rigid, keyword-sensitive rules (e.g., mapping the word "account" to `get_customer`) can create unintended associations that override even well-written tool descriptions. Auditing and aligning the system prompt resolves the conflict. Options A, B, and D describe fabricated mechanics.

---

### Task 2.2: Implement structured error responses for MCP tools

**Q8.** The web search subagent times out while researching a complex topic. You need to design how this failure information flows back to the coordinator agent. Which error propagation approach best enables intelligent recovery?

A) Propagate the timeout exception directly to a top-level handler that terminates the entire research workflow.
B) Return structured error context to the coordinator including the failure type, the attempted query, any partial results, and potential alternative approaches.
C) Implement automatic retry logic with exponential backoff within the subagent, returning a generic "search unavailable" status only after all retries are exhausted.
D) Catch the timeout within the subagent and return an empty result set marked as successful.

**Correct Answer: B**
Structured error context gives the coordinator the information it needs to make intelligent recovery decisions. Option C's generic status hides valuable context. Option D suppresses the error, preventing any recovery. Option A terminates the entire workflow unnecessarily.

---

**Q32.** Your customer support MCP tool `process_refund` returns the same error response for all failures: `{"status": "error", "message": "Operation failed"}`. The agent currently handles all errors by apologizing to the customer and ending the conversation. Logs show this response is triggered by: network timeouts, invalid refund amounts, refunds blocked by fraud detection, and expired order IDs.

What error response design would most improve the agent's ability to recover appropriately?

A) Return a numeric error code and maintain a lookup table in the system prompt mapping each code to a recovery step.
B) Map each backend failure mode to a distinct HTTP status code (e.g., 400, 403, 409, 504) in the MCP payload and instruct the agent to infer retry and escalation behavior from the code.
C) Return structured error metadata containing `errorCategory` (transient/validation/permission/business), `isRetryable`, and a specific explanation.
D) Include the complete backend exception stack trace, request payload, and service state snapshot in the error message so the model can diagnose the exact failure independently.

**Correct Answer: C**
Structured error metadata gives the agent the information it needs to choose the correct recovery path: retry a transient failure, ask the customer for corrected input on a validation failure, or explain a policy block on a business rule violation. Option B relies on HTTP semantics that may not map cleanly to all failure categories and are not as expressive as structured fields. Option D provides excessive detail that consumes context without improving decision quality. Option A encodes recovery logic in the system prompt rather than in a principled error structure, making it harder to maintain.

---

**Q33.** A web search subagent in your research system calls `search_web` and receives the following response: `{"results": [], "status": "success"}`. The subagent reports to the coordinator: "Web search was successful but no relevant results were found." Later you discover the search API was actually down and returning empty results for all queries.

What change to the MCP tool's error handling would prevent this confusion?

A) Include a numeric `confidence` score alongside the empty `results` array so the subagent can heuristically estimate whether zero hits indicates a real miss or an upstream outage.
B) Return synthetic fallback records in the results array whenever the upstream search backend returns empty.
C) Wrap the search client in an internal exponential-backoff retry loop inside the MCP server so empty responses are only returned after multiple consecutive attempts fail.
D) Use `isError: true` for backend access failures while reserving `{"results": [], "status": "success"}` strictly for valid empty queries.

**Correct Answer: D**
Access failures and valid empty results are fundamentally different conditions that require different agent responses. Using the `isError` flag for access failures while returning `{"results": [], "status": "success"}` only for genuine empty-result queries gives the coordinator accurate information to make retry and recovery decisions. Option B masks failures by fabricating content. Option A introduces ambiguity; a confidence score on a genuinely empty result is meaningless. Option C handles retries locally but does not solve the agent's inability to distinguish the two conditions.

---

**Q34.** Your MCP tool `check_fraud_risk` returns `{"isError": true, "message": "Refund blocked"}` when a refund is flagged by fraud detection. The agent interprets this as a transient failure and retries the refund three times before giving up. Each retry generates a separate fraud alert in your compliance system.

What is the missing element in the error response design?

A) The response should include a `retry_after` timestamp so the agent knows when to retry.
B) The tool should suppress the `isError` flag for fraud blocks and instead return the result as a successful response with a `blocked: true` field.
C) The response should include `isRetryable: false` and a customer-appropriate explanation distinguishing this business rule block from a transient system error.
D) The response should include the fraud risk score so the agent can decide whether the score is high enough to justify blocking.

**Correct Answer: C**
A business rule block from fraud detection is a non-retryable error. Including `isRetryable: false` signals to the agent that retrying will not resolve the situation, preventing redundant attempts that trigger compliance alerts. A customer-appropriate explanation helps the agent communicate the block appropriately. Option A implies the block is temporary and retriable, which is the opposite of the intended behavior. Option B hides the error nature of the response and makes recovery logic less clear. Option D provides fraud risk data to the agent that it may not be authorized to act on directly.

---

**Q91.** In your multi-agent research system, the web search subagent encounters brief 503 rate-limit blips from an external news API roughly once every ten queries. Currently, the subagent aborts immediately on the first 503 and escalates to the coordinator, causing unnecessary coordinator replanning even when a single local retry would succeed.

What is the recommended error recovery boundary between subagent and coordinator?

A) Escalate every tool failure directly to the coordinator without local retries so the coordinator maintains a centralized retry counter for every backend endpoint.
B) Retry transient failures indefinitely inside the subagent until the upstream service responds, preventing any partial failures from ever reaching the coordinator.
C) Catch transient 503 errors inside the subagent and return an empty successful result array so the coordinator continues synthesis without interruption.
D) Recover transient failures locally inside the subagent, propagating only unresolved errors along with partial results and attempted queries.

**Correct Answer: D**
Subagents should implement bounded local recovery for transient failures (such as brief rate limits or timeouts) and propagate errors to the coordinator only when local recovery fails—including structured context on what was attempted and any partial results already gathered. Option A creates unnecessary coordinator churn. Option B risks infinite hangs. Option C silently suppresses failures.

---

**Q92.** Your customer support MCP tools return structured error responses with `errorCategory`, `isRetryable`, and a human-readable explanation. In one call, `lookup_order` fails because the customer mistyped an order ID (`ORD-99` instead of `ORD-99412`). In another call, `view_vip_notes` fails because the agent's service token lacks access to executive accounts.

How should these two failures be categorized so the agent responds appropriately?

A) Mark both as `errorCategory: "transient"` with `isRetryable: true` so the agent retries each call twice before escalating the conversation to a human specialist.
B) Classify the mistyped ID as `validation` (`isRetryable: false`, ask customer to fix input) and unauthorized access as `permission` (`isRetryable: false`, escalate).
C) Mark the mistyped ID as `errorCategory: "business"` (`isRetryable: true`) and return an empty success payload for `view_vip_notes` so the agent ignores restricted executive data.
D) Mark both as `errorCategory: "permission"` with `isRetryable: false` and instruct the agent to close the ticket automatically whenever any non-retryable error occurs.

**Correct Answer: B**
Distinguishing error categories drives exact recovery behavior: a `validation` error tells the agent to request corrected input from the user without blindly retrying the bad payload, whereas a `permission` error (`isRetryable: false`) signals an authorization boundary where retrying is pointless and escalation or appropriate messaging is required. Option A wastes retries on non-transient failures. Option C misclassifies input validation and silently hides an access error. Option D conflates two distinct failure modes and terminates valid support sessions prematurely.

---

### Task 2.3: Distribute tools appropriately across agents and configure tool_choice

**Q9.** The synthesis agent frequently needs to verify specific claims while combining findings. Currently, this creates 2-3 round trips per task, increasing latency by 40%. 85% of verifications are simple fact-checks; 15% require deeper investigation. What's the most effective approach to reduce overhead while maintaining reliability?

A) Give the synthesis agent access to all web search tools so it can handle any verification need directly without round-trips.
B) Have the synthesis agent accumulate all verification needs and return them as a batch to the coordinator at the end of its pass.
C) Have the web search agent proactively cache extra context around each source during initial research, anticipating what the synthesis agent might need to verify.
D) Give the synthesis agent a scoped `verify_fact` tool for simple lookups, while complex verifications continue delegating to the web search agent through the coordinator.

**Correct Answer: D**
Option D applies the principle of least privilege by giving the synthesis agent only what it needs for the 85% common case while preserving the existing coordination pattern for complex cases. Option B creates blocking dependencies. Option A over-provisions the synthesis agent. Option C relies on speculative caching.

---

**Q35.** You are building a multi-agent research system with a synthesis agent whose sole job is combining findings from subagents and producing a structured report. You have given the synthesis agent access to all 18 tools in your system: web search, file reading, database queries, email sending, calendar access, and more, reasoning that more tools provide more flexibility.

What problem does this configuration most likely introduce?

A) The synthesis agent will enter a decision paralysis loop and decline to invoke any tools at all because 18 JSON schemas create too many competing choices.
B) Exposing out-of-scope tools degrades selection reliability, tempting the synthesis agent to run new searches instead of synthesizing.
C) Request latency increases linearly with every added tool because the model runtime must sequentially parse and score all 18 tool schemas before generating each token.
D) Passing 18 tool schemas will exceed the model's context window limit and trigger API validation errors on every request.

**Correct Answer: B**
Giving an agent access to tools outside its specialization degrades tool selection reliability. A synthesis agent with web search tools will sometimes initiate new searches rather than working with the findings already provided, breaking the intended workflow. Option A overstates the effect: the agent will still call tools, but may call the wrong ones. Option D is not a realistic failure mode for 18 tools with typical schema sizes. Option C mischaracterizes how tool descriptions affect latency.

---

**Q36.** Your customer support system requires that every response from the `draft_response` agent includes a structured JSON summary before the agent returns its output. You want to guarantee the agent calls the `generate_summary` tool on every invocation, not optionally.

Which `tool_choice` configuration achieves this?

A) Set `tool_choice: {"type": "tool", "name": "generate_summary"}` to force the model to call `generate_summary` specifically.
B) Set `tool_choice: "auto"` so the model decides when the summary tool is needed.
C) Set `tool_choice: "any"` so the model must call at least one tool, though it may choose a different tool instead.
D) Remove all other tools from the agent's tool list so `generate_summary` is the only option available.

**Correct Answer: A**
Forced tool selection via `tool_choice: {"type": "tool", "name": "generate_summary"}` guarantees the model calls that specific tool on every invocation. Option B (`"auto"`) allows the model to return text without calling any tool. Option C (`"any"`) guarantees a tool call but does not guarantee which tool, so the model might choose a different one. Option D achieves the same result indirectly but removes legitimate tools the agent may need for its other tasks.

---

**Q93.** Your document analysis subagent is only supposed to fetch approved PDF reports from your internal document repository (`docs.internal.example`). Because it currently has a generic `fetch_url` tool, it occasionally follows external hyperlinks embedded in papers and scrapes arbitrary public websites.

What is the cleanest tool-design fix?

A) Replace the generic `fetch_url` tool with a constrained `load_document` tool that validates URLs against the approved document repository before fetching.
B) Keep `fetch_url` unchanged and add a system prompt instruction reminding the subagent never to click external hyperlinks inside PDF reports.
C) Set `tool_choice: "auto"` on the subagent and add five few-shot examples demonstrating the subagent ignoring external web URLs.
D) Allow the subagent to call `fetch_url` on any domain, then instruct the synthesis agent to filter out any citations pointing outside `docs.internal.example`.

**Correct Answer: A**
Replacing an overly broad generic tool (`fetch_url`) with a constrained, role-appropriate alternative (`load_document` with URL validation) enforces scope deterministically at the tool boundary. Options B and C rely on probabilistic prompt compliance. Option D still permits unauthorized outbound fetches and wastes tokens before filtering downstream.

---

**Q94.** Your structured document pipeline must always run `extract_metadata` first to capture document type, date, and jurisdiction before deciding which downstream enrichment tools (`enrich_legal`, `enrich_financial`, `enrich_clinical`) to invoke in subsequent turns. Under `tool_choice: "auto"`, the model sometimes skips directly to an enrichment tool on turn 1.

How should you configure `tool_choice` for this multi-turn workflow?

A) Set `tool_choice: "any"` on every turn of the conversation so the model is forced to call tools continuously until all enrichment steps finish.
B) Keep `tool_choice: {"type": "tool", "name": "extract_metadata"}` permanently fixed on every turn in the loop so metadata extraction is never skipped.
C) Force `tool_choice: {"type": "tool", "name": "extract_metadata"}` on turn 1, then switch to `"auto"` (or `"any"`) for follow-up enrichment turns.
D) Remove all enrichment tools from the API request schema entirely and perform enrichment only inside a `PostToolUse` hook attached to `extract_metadata`.

**Correct Answer: C**
Forced tool selection (`{"type": "tool", "name": "extract_metadata"}`) guarantees the required first step runs on turn 1, after which switching `tool_choice` to `"auto"` (or `"any"`) lets Claude dynamically invoke the appropriate enrichment tools based on the extracted metadata. Option A guarantees *a* tool call but not `extract_metadata` specifically. Option B traps the loop calling `extract_metadata` forever. Option D eliminates Claude's ability to choose enrichment tools dynamically.

---

### Task 2.4: Integrate MCP servers into Claude Code and agent workflows

**Q37.** Your team is setting up a shared GitHub MCP server for all engineers on a project. The server requires a GitHub API token for authentication. You want every engineer who clones the repository to have the MCP server available without each person having to manually configure it, and you want to avoid committing the actual token to version control.

What is the correct configuration approach?

A) Define the server in project-scoped `.mcp.json` using environment variable expansion (e.g., `${GITHUB_TOKEN}`) and commit that file.
B) Have each engineer register the GitHub MCP server in their user-level `~/.claude.json` file with their personal access token configured directly in the server `env` block.
C) Declare the MCP server configuration inside the repository root `CLAUDE.md` file under an `[mcp_servers]` heading.
D) Commit a shell bootstrap script to the repository that each developer runs after cloning to inject the MCP server definition and their token into `~/.claude.json`.

**Correct Answer: A**
Project-scoped `.mcp.json` with environment variable expansion is the correct pattern for shared MCP servers: it is committed to the repository so all team members get the configuration automatically, and tokens are injected via environment variables at runtime rather than committed as plaintext. Option B requires manual per-person setup and hardcodes tokens. Option C describes a configuration mechanism that does not exist in CLAUDE.md. Option D also requires manual setup and does not solve the commit-to-version-control problem.

---

**Q38.** A developer productivity agent frequently makes multiple exploratory tool calls to discover what data sources are available in your MCP server before it can answer user questions. This pattern increases latency and consumes context for routine requests.

What architectural change to the MCP server most directly addresses this discovery overhead?

A) Merge related endpoints into fewer coarse-grained MCP tools to shrink the server's discovery surface.
B) Register a dedicated `list_available_sources` meta-tool on the MCP server that returns a complete directory of dataset names, schemas, and query parameters on demand.
C) Introduce a persistent cross-session response cache in the MCP server that memoizes previous discovery tool outputs and replays them across future conversations.
D) Expose content catalogs as MCP resources so the agent sees available data at connection time without exploratory calls.

**Correct Answer: D**
MCP resources are designed to expose read-only content catalogs (schemas, doc hierarchies, issue summaries) so agents can reference or list available data directly (e.g., via `@server:protocol://path` or MCP resource listing/reading) instead of burning repeated ad-hoc exploratory tool calls. Option B still requires a custom action tool for discovery. Option A degrades functionality. Option C treats the symptom and risks stale cross-session catalog data.

---

**Q95.** Your repository already commits a shared `.mcp.json` configuring the team's GitHub and Postgres MCP servers. One engineer wants to try an experimental personal notes MCP server without affecting teammates, while still using the shared GitHub and Postgres servers in the same Claude Code session.

Where should the engineer configure the experimental server, and how will tools be exposed?

A) Add the experimental server to the project's `.mcp.json` under an `"experimental": true` block so Claude Code ignores it for teammates by default.
B) Copy the shared GitHub and Postgres definitions into `~/.claude.json` alongside the experimental server, because user-level config overrides and replaces `.mcp.json`.
C) Declare the experimental server inside `~/.claude/CLAUDE.md` so it stays user-scoped and does not conflict with the project `.mcp.json` file.
D) Configure the personal server in user-scoped `~/.claude.json`; Claude Code discovers project `.mcp.json` and user `~/.claude.json` tools simultaneously.

**Correct Answer: D**
Project-scoped `.mcp.json` is for shared team servers committed to git, while user-scoped `~/.claude.json` is for personal or experimental servers. Tools from all configured MCP servers across both scopes are discovered at connection time and available simultaneously—no duplication or override is needed. Options A, B, and C misstate Claude Code's MCP configuration model.

---

**Q96.** Your team integrated a custom CodeGraph MCP server that accurately traces cross-service API callers and dependency graphs. However, Claude Code keeps falling back to running basic `Grep` searches instead of calling the CodeGraph MCP tool, which currently has the one-line description `"Query CodeGraph"`.

What is the most effective change to drive adoption of the MCP tool?

A) Add `Grep` to `permissions.deny` in `.claude/settings.json` so Claude Code has no choice but to use the CodeGraph MCP server for every search.
B) Expand the CodeGraph MCP tool description to detail its capabilities, structured outputs, and when to prefer it over `Grep` for dependency tracing.
C) Move the CodeGraph MCP server from project `.mcp.json` into user `~/.claude.json` because user-scoped MCP tools receive higher selection priority than built-in tools.
D) Set `tool_choice: "any"` in `.mcp.json` so Claude Code prioritizes MCP servers ahead of built-in filesystem tools on every turn.

**Correct Answer: B**
When an MCP tool has a minimal description (`"Query CodeGraph"`), Claude naturally favors familiar built-in tools like `Grep` whose capabilities it knows well. Enhancing the MCP tool's description with concrete capabilities, outputs, and guidance on when it beats `Grep` directly fixes tool selection. Option A breaks legitimate local text searches. Options C and D describe nonexistent prioritization mechanics.

---

**Q97.** Your engineering organization wants Claude Code agents to query Jira tickets and also interact with a proprietary internal deployment approval API that has custom compliance workflows. A developer proposes building custom MCP servers from scratch for both systems to keep everything in one codebase.

How should you evaluate this proposal?

A) Use an existing community MCP server for standard Jira integration, and build a custom MCP server only for the proprietary internal deployment approval workflow.
B) Build custom MCP servers from scratch for both Jira and the internal API, because community MCP servers cannot run alongside custom servers in the same `.mcp.json`.
C) Avoid MCP servers for both systems and instead wrap `curl` commands inside a `.claude/skills/` file so Claude runs them through the built-in `Bash` tool.
D) Use a community MCP server for Jira and paste the internal deployment API's OpenAPI spec into `CLAUDE.md` instead of building any custom MCP server.

**Correct Answer: A**
Best practice for MCP adoption is to leverage existing community MCP servers for standard third-party integrations (such as Jira or GitHub) and reserve custom MCP server development for team-specific or proprietary internal workflows. Option B is false—multiple MCP servers coexist cleanly in `.mcp.json`. Options C and D sacrifice structured MCP tool contracts and error handling.

---

**Q123.** Your team commits a shared `.mcp.json` defining a `postgres` server that uses `"DATABASE_URL": "${PG_RO_URL:-postgres://localhost:5432/dev}"` so developers get a safe local default while CI overrides `PG_RO_URL`. One engineer also defines a differently configured `postgres` server in their local project entry inside `~/.claude.json`, and reports that Claude Code isn't exposing the team's newly added query tools.

What explains the mismatch, and how should the engineer verify which MCP servers and tools are actually active?

A) `.mcp.json` ignores `${VAR:-default}` syntax and silently drops the server; remove the fallback value and verify loaded tools by reading `~/.claude/CLAUDE.md`.
B) Project `.mcp.json` always overrides local entries in `~/.claude.json` field-by-field; delete `.mcp.json` and run `git status` to confirm tool discovery.
C) Local scope in `~/.claude.json` takes precedence over project `.mcp.json` for matching server names; run `/mcp` or `claude mcp list` to verify active servers and tools.
D) Claude Code caches MCP tool schemas permanently on first install; reinstall the CLI binary and pass `--reload-mcp` before every interactive session.

**Correct Answer: C**
Claude Code supports `${ENV_VAR}` and `${ENV_VAR:-default}` expansion in `.mcp.json`, and resolves duplicate server names using **local > project > user** scope precedence (whole-entry override, not field merge). Running `/mcp` inside Claude Code (or `claude mcp list` / `claude mcp get <name>` from the CLI) directly verifies which server definition is active and which tools were discovered. Options A, B, and D misstate env-var expansion, scope precedence, and MCP verification.

---

### Task 2.5: Select and apply built-in tools (Read, Write, Edit, Bash, Grep, Glob) effectively

**Q39.** A developer productivity agent needs to find all TypeScript files in a project that import from a deprecated module named `legacy-auth`. The project has thousands of files across many directories.

Which combination of built-in tools is most appropriate for this task?

A) Use `Grep` to search for the import pattern across all TypeScript files in the codebase.
B) Use `Glob` to find all `.ts` files, then use `Read` to open each file and check whether it contains the import.
C) Use `Bash` to run `find . -name "*.ts"` and then `Bash` again to run `grep` on each file found.
D) Use `Read` on the project root directory to get a file listing, then recursively `Read` each subdirectory.

**Correct Answer: A**
`Grep` is the correct built-in tool for searching file contents across a codebase. It efficiently searches all TypeScript files for the import pattern without requiring separate file enumeration. Option C uses Bash shell commands that should be replaced by dedicated tools when those tools are available. Option B uses `Glob` for enumeration and then `Read` on each file, which is far less efficient than `Grep` for a content search. Option D uses `Read` for directory traversal, which is not a supported use of that tool.

---

**Q40.** A developer productivity agent needs to update one line inside a generated configuration file that contains dozens of identical repeated blocks. Even after reading surrounding lines, `Edit` cannot find a unique text anchor and fails with `"Match not unique"`.

What is the reliable fallback approach using built-in tools?

A) Use `Bash` with `sed -i` to perform an inline regular-expression substitution across the configuration file.
B) Use `Read` to load the full file contents into context, apply the targeted change, and use `Write` to save the updated file reliably.
C) Call `Glob` to confirm the file's canonical path and pass that absolute path back into `Edit` with `replace_all: false`.
D) Use `Grep` with line numbers enabled to locate the target block, then invoke `Edit` with an explicit `line_number` parameter to restrict the replacement.

**Correct Answer: B**
`Edit` requires a prior `Read` and a unique `old_string` match (or `replace_all: true` when you genuinely want every occurrence changed). When repeated identical blocks make a unique text anchor impossible even with surrounding context, the CCAR-F fallback is `Read` (load the full file) followed by `Write` (save the complete modified file cleanly). Option A falls back to shell `sed` and risks unintended substitutions. Option C does not resolve duplicate text inside the file. Option D references a nonexistent `line_number` parameter on `Edit`.

---

**Q98.** A developer productivity agent is asked to find every call site of a legacy `calculateTax` function across an unfamiliar 500-file repository—including places where wrapper modules re-export `calculateTax` under aliases—and locate all test files matching `*.test.tsx`.

Which built-in tool workflow is most efficient and accurate?

A) Read all 500 repository files upfront with `Read` so Claude holds the complete dependency graph in context before listing test files and call sites.
B) Use `Bash` to run a custom recursive Python AST walker script for both test file discovery and wrapper export resolution before calling any built-in tools.
C) Use `Glob` (`**/*.test.tsx`) for test paths and explore incrementally with `Grep` + `Read`, identifying wrapper exports first then `Grep`ing each name.
D) Use `Glob` to search file contents for `"calculateTax"` and `Grep` to match file path patterns ending in `.test.tsx`, avoiding `Read` calls to save context tokens.

**Correct Answer: C**
Each built-in tool has a clear role: `Glob` matches file paths/naming patterns (`**/*.test.tsx`), while `Grep` searches file contents. For unfamiliar codebases, build understanding incrementally (find entry points with `Grep`, follow imports with `Read` rather than reading every file upfront) and trace through wrapper modules by identifying all exported/aliased names first and searching for each name. Option A wastes context reading all 500 files. Option B bypasses built-in tools unnecessarily. Option D swaps the definitions of `Glob` and `Grep`.

---

## Domain 3: Claude Code Configuration & Workflows

### Task 3.1: Configure CLAUDE.md files with appropriate hierarchy, scoping, and modular organization

**Q41.** A senior engineer adds detailed coding standards and security guidelines to their `~/.claude/CLAUDE.md` file. When a new team member joins and clones the repository, they report that Claude Code behaves differently and does not appear to follow the team's documented standards. What is the most likely cause?

A) The new team member's Claude Code version is outdated and does not support shared configuration files.
B) CLAUDE.md files must be placed in the `.claude/` subdirectory to be recognized; a root-level `CLAUDE.md` is ignored.
C) The `~/.claude/CLAUDE.md` file is user-scoped and not version-controlled, so teammates do not receive it when they clone the repository.
D) The configuration hierarchy requires the project-level file to explicitly import from user-level files using `@import`.

**Correct Answer: C**
User-level configuration in `~/.claude/CLAUDE.md` applies only to the individual developer and is never committed to version control. Teammates will not see it regardless of their setup. To share standards across the team, those instructions must live in the project-level `CLAUDE.md` or `.claude/CLAUDE.md`, which are committed to the repository. Options A and D describe mechanisms that do not exist. Option B is incorrect because a root-level `CLAUDE.md` is a valid project-level location.

---

**Q42.** Your monorepo has a root `CLAUDE.md` that has grown to over 400 lines, covering Python conventions, TypeScript conventions, infrastructure rules, and testing standards. Developers report that Claude sometimes applies the wrong conventions to the wrong files, and the file is difficult to maintain. What is the best approach to reorganize this configuration?

A) Split the root `CLAUDE.md` into modular topic files and reference all of them unconditionally from the root file using `@import` directives.
B) Split rules into topic-focused files under `.claude/rules/` using path-scoped YAML frontmatter so each rule loads only for matching files.
C) Keep the root file monolithic with markdown section headers and invoke `/memory` at the start of each session to manually pin the active section.
D) Move each domain's conventions into a dedicated `CLAUDE.md` inside each top-level package directory and delete the root `CLAUDE.md` entirely, accepting manual sync for shared standards.

**Correct Answer: B**
The `.claude/rules/` directory is designed for exactly this scenario: organizing topic-specific rule files with YAML frontmatter path scoping so each rule set activates only when editing relevant files. This reduces irrelevant context and token usage. Option D would require duplicating shared rules across package directories. Option C relies on manual intervention each session and is not maintainable. Option A with unconditional `@import` addresses the maintenance concern but not the wrong-conventions problem, since all rules would still load regardless of context.

---

**Q54.** You maintain a monorepo with five packages: a Python backend, a TypeScript frontend, a Go service, shared infrastructure Terraform, and a documentation site. Each package has different linting standards, testing conventions, and framework-specific rules. The root `CLAUDE.md` has grown to 600 lines and developers report that rules intended for one package often bleed into sessions working on another. What is the most modular and maintainable solution using CLAUDE.md configuration?

A) Place package-specific rules in each package's `CLAUDE.md` and use `@import` in the root `CLAUDE.md` for conventions shared across all packages.
B) Delete the root `CLAUDE.md` completely and rely solely on isolated package-level `CLAUDE.md` files, duplicating shared linting and commit conventions into each of the five packages.
C) Consolidate all five packages' conventions into `.claude/rules/` files and add a `projects:` YAML frontmatter key specifying which subdirectory each rule targets.
D) Keep the 600-line root file but add explicit section headers and instruct developers to tell Claude which section applies at the start of each session.

**Correct Answer: A**
The `@import` syntax in CLAUDE.md is designed for exactly this modular pattern: shared conventions in the root file, package-specific rules in each package's own `CLAUDE.md`, with the root file importing common standards that apply globally. This keeps each file focused and maintainable while eliminating rule bleed between packages. Option D relies on developer discipline to manually scope rules each session, which is error-prone and does not scale. Option B eliminates the shared baseline and requires duplicating common conventions across five files, creating maintenance drift. Option C is a valid approach for path-scoped rules within a single project but does not address the need for package-level CLAUDE.md isolation.

---

**Q99.** Your team is standardizing Claude Code configuration across a repository with three distinct requirements: (1) developers prefer named exports over default exports in TypeScript, (2) Claude must never be allowed to run `rm -rf` or read `.env.production`, and (3) Prettier must automatically format every file immediately after Claude edits it.

How should you map these three requirements to Claude Code configuration mechanisms?

A) Put all three requirements in root `CLAUDE.md` under separate headings ("Preferences", "Forbidden Actions", and "Mandatory Post-Edit Steps") so every rule lives in one version-controlled file.
B) Put the export preference in `CLAUDE.md`, block `rm -rf` and `.env.production` via `.claude/settings.json` `permissions.deny`, and run Prettier via a `PostToolUse` hook.
C) Configure all three as `PreToolUse` hooks in `.claude/settings.json` because hooks are the only Claude Code mechanism that guarantees consistent behavior across team members.
D) Put the export preference and Prettier instruction in `.claude/rules/typescript.md` with `paths: ["**/*.ts"]`, and place the `.env.production` prohibition in `~/.claude/CLAUDE.md`.

**Correct Answer: B**
Match the mechanism to the enforcement need: `CLAUDE.md` holds advisory preferences and conventions (named exports), `settings.json` permission rules (`deny`) deterministically block forbidden tool calls and sensitive file reads, and Claude Code hooks (`PostToolUse`) guarantee an action runs every single time (formatting after edits). Option A relies on advisory text for security prohibitions and mandatory formatting. Option C over-engineers a style preference into a `PreToolUse` hook. Option D puts a team prohibition in user-scoped `~/.claude/` and leaves formatting probabilistic.

---

**Q100.** Two engineers on your team clone the same repository and ask Claude Code to refactor the same API module, yet one session consistently ignores the team's error-handling conventions while the other follows them. You suspect a configuration hierarchy mismatch between user, project, and subdirectory files.

What is the fastest built-in way inside Claude Code to inspect which instruction files are actually loaded in each session?

A) Run `claude --print-config` in Bash to dump the merged YAML frontmatter of every `.claude/` directory in the filesystem.
B) Inspect `~/.claude.json` on both machines, because Claude Code caches the resolved list of active `CLAUDE.md` files inside that JSON file.
C) Ask Claude directly in chat to list every file it read at startup by summarizing its own system prompt verbatim.
D) Run the `/memory` command inside each Claude Code session to verify exactly which memory and `CLAUDE.md` files are loaded.

**Correct Answer: D**
In the CCAR-F v1.2 blueprint, `/memory` is the built-in Claude Code command for inspecting loaded memory and `CLAUDE.md` files (note: in newer Claude Code releases, `/context` also displays the exact loaded **Memory files** list while `/memory` opens memory files and settings). Options A and B cite nonexistent flags/caches. Option C relies on LLM recall instead of deterministic inspection.

---

### Task 3.2: Create and configure custom slash commands and skills

**Q4.** You want to create a custom `/review` slash command that runs your team's standard code review checklist and should be available to every developer when they clone or pull the repository. Where should you create this command file?

A) In the `.claude/commands/` directory in the project repository
B) In the `CLAUDE.md` file at the project root
C) In a `.claude/config.json` file with a `commands` array
D) In `~/.claude/commands/` in each developer's home directory

**Correct Answer: A**
Project-scoped custom slash commands are stored in `.claude/commands/` within the repository, version-controlled and automatically available to all developers. Option D is for personal, non-shared commands. Option B is for project instructions, not command definitions. Option C describes a mechanism that doesn't exist.

---

**Q43.** A developer wants a `/scaffold` skill that generates boilerplate for a new microservice. The skill runs many exploratory file reads and Bash commands to understand existing patterns before generating output, producing hundreds of lines of intermediate output. Teammates complain this pollutes their main conversation context. What configuration change resolves this?

A) Set `allowed-tools: []` in the skill's frontmatter to prevent tool use during execution.
B) Move the skill file from `.claude/skills/` to `.claude/commands/` so it runs as a command rather than a skill.
C) Set `context: fork` in the skill's frontmatter to run the skill in an isolated sub-agent context that does not affect the main session.
D) Add `argument-hint: "service-name"` to the frontmatter so the skill receives a clean input without inheriting session context.

**Correct Answer: C**
The `context: fork` frontmatter option runs the workflow in an isolated subagent context (optionally paired with `agent:` to select a specific subagent type). All exploratory output and intermediate tool calls stay inside the fork so only the final result returns to the main session. Option A disables the tools the workflow needs. Option B does not isolate context—both `.claude/skills/` and `.claude/commands/` share unified frontmatter and run inline unless `context: fork` is set. Option D only provides an autocomplete argument hint.

---

**Q101.** Your team maintains an on-demand release-notes workflow that should only read git logs and write `CHANGELOG.md` (never running arbitrary edits or destructive Bash commands) and should prompt engineers for a version tag when invoked without arguments. Meanwhile, one engineer wants a personal variant with extra internal links without changing the shared skill for teammates.

How should this be configured in Claude Code?

A) Create the shared skill in `.claude/skills/` with `allowed-tools` and `argument-hint`; add a differently named personal variant inside `~/.claude/skills/`.
B) Place the release-notes workflow inside root `CLAUDE.md` so it loads on every session, and tell the engineer to override it by editing `.claude/skills/` locally without committing.
C) Put the workflow in `.claude/commands/` with a `permissions:` YAML block, and have the engineer create an identically named skill in `~/.claude/skills/` to shadow the team version.
D) Create the workflow in `~/.claude/skills/` so every developer customizes their own tool restrictions, and use `@import` in `CLAUDE.md` to supply the default `argument-hint`.

**Correct Answer: A**
Task-specific, on-demand workflows belong in skills (`.claude/skills/<name>/SKILL.md`), not always-loaded `CLAUDE.md`. `SKILL.md` frontmatter supports `allowed-tools` (limiting tools during execution to prevent destructive actions) and `argument-hint` (showing expected parameters as an autocomplete/invocation hint). Personal customizations belong in `~/.claude/skills/` under a distinct name so teammates are unaffected. Options B, C, and D mix up always-loaded vs on-demand configuration, invalid frontmatter keys, or shadowing collisions.

---

**Q124.** Your team maintains a shared custom slash command in `.claude/commands/audit-deps.md` that inspects lockfiles, runs dependency trees, and reads dozens of changelogs before producing a 10-line upgrade summary. Developers love the summary, but invoking `/audit-deps` mid-feature fills their active coding session with thousands of lines of noisy command output.

How can you keep the slash command's verbose exploration from polluting the main conversation?

A) Prefix every Bash instruction inside `.claude/commands/audit-deps.md` with `silent: true` so Claude Code suppresses intermediate tool output automatically.
B) Copy `.claude/commands/audit-deps.md` into `.claude/rules/audit-deps.md` with `paths: ["package.json"]` so it executes inside a separate background thread.
C) Add `max-tokens: 500` to the command's YAML frontmatter so Claude Code truncates intermediate lockfile reads before they reach the conversation history.
D) Add `context: fork` to the command's YAML frontmatter (or migrate it to a Skill with `context: fork`) so it runs in an isolated subagent context.

**Correct Answer: D**
In Claude Code, both custom slash commands (`.claude/commands/*.md`) and Skills (`.claude/skills/<name>/SKILL.md`) support `context: fork` in YAML frontmatter. Running with `context: fork` executes all verbose lockfile and changelog exploration inside an isolated subagent context and returns only the final summary to the main session. Options A, B, and C reference nonexistent frontmatter keys or misunderstand `.claude/rules/` behavior.

---

### Task 3.3: Apply path-specific rules for conditional convention loading

**Q6.** Your codebase has distinct areas with different conventions. Test files are spread throughout the codebase alongside the code they test. You want all tests to follow the same conventions regardless of location. What's the most maintainable way to ensure Claude automatically applies the correct conventions when generating code?

A) Create skills in `.claude/skills/` for each code type that include the relevant conventions in their `SKILL.md` files.
B) Create rule files in `.claude/rules/` with YAML frontmatter specifying glob patterns to conditionally apply conventions based on file paths.
C) Consolidate all conventions in the root `CLAUDE.md` file under headers for each area, relying on Claude to infer which section applies.
D) Place a separate `CLAUDE.md` file in each subdirectory containing that area's specific conventions.

**Correct Answer: B**
`.claude/rules/` with glob patterns (e.g., `**/*.test.tsx`) allows conventions to be automatically applied based on file paths regardless of directory location. Option C relies on inference rather than explicit matching. Option A requires manual invocation. Option D can't easily handle files spread across many directories.

---

**Q44.** Your team uses Terraform for infrastructure but only in the `infra/` directory. You want Claude to automatically apply Terraform naming conventions and module structure rules only when editing `.tf` files, without those rules appearing in unrelated Python or TypeScript sessions. What is the correct approach?

A) Create a rules file in `.claude/rules/terraform.md` with YAML frontmatter specifying `paths: ["infra/**/*"]` and listing the Terraform conventions.
B) Add the Terraform rules to the root `CLAUDE.md` under a clearly marked section, and instruct Claude in the system prompt to apply them only to `.tf` files.
C) Create a `CLAUDE.md` file inside `infra/` that contains the Terraform rules so they apply only within that subdirectory.
D) Create a skill in `.claude/skills/terraform.md` with `allowed-tools` restricted to file operations on the `infra/` directory.

**Correct Answer: A**
The `.claude/rules/` directory with YAML frontmatter path scoping is the correct mechanism for conditionally loading conventions. Setting `paths: ["infra/**/*"]` ensures the Terraform rules load only when editing files in that directory tree. Option C would work for files inside `infra/` but cannot use glob patterns to further filter by file type. Option B relies on Claude's inference rather than explicit path matching, leading to inconsistent behavior. Option D requires manual skill invocation and does not activate automatically.

---

### Task 3.4: Determine when to use plan mode vs direct execution

**Q5.** You've been assigned to restructure a monolithic application into microservices. This will involve changes across dozens of files and requires decisions about service boundaries and module dependencies. Which approach should you take?

A) Start with direct execution and make changes incrementally, letting the implementation reveal the natural service boundaries.
B) Use direct execution with comprehensive upfront instructions detailing exactly how each service should be structured.
C) Enter plan mode to explore the codebase, understand dependencies, and design an implementation approach before making changes.
D) Begin in direct execution mode and only switch to plan mode if you encounter unexpected complexity during implementation.

**Correct Answer: C**
Plan mode is designed for complex tasks involving large-scale changes, multiple valid approaches, and architectural decisions. Option A risks costly rework when dependencies are discovered late. Option B assumes you already know the right structure without exploring the code. Option D ignores that the complexity is already stated.

---

**Q45.** A developer asks Claude Code to add a single null-check to one function in a utility module. The function signature, expected behavior, and fix are all clear. Should they use plan mode or direct execution?

A) Plan mode, because scanning all upstream call sites and unit tests in read-only mode prevents Claude from making incorrect assumptions about null handling.
B) Direct execution, since the change is localized with a clear fix and needs no architectural decisions or multi-file analysis.
C) Plan mode, because even a single-line guard can alter caller behavior and warrants full codebase exploration and dependency mapping before editing.
D) Use direct execution to add the null-check, then enter plan mode afterward to audit callers for unexpected side effects before committing.

**Correct Answer: B**
Direct execution is appropriate for simple, well-understood, single-location changes with clear scope. Plan mode is designed for tasks involving large-scale changes, multiple valid approaches, architectural decisions, or multi-file modifications. A null-check to one function meets none of the criteria for plan mode. Options A and C describe an over-cautious heuristic that does not reflect the intended use of plan mode. Option D inverts the correct workflow: plan mode is used before execution to explore and decide, not after as a post-execution check.

---

**Q46.** A developer is using plan mode to explore a large codebase before deciding how to approach a library migration. During exploration, Claude generates dozens of tool results including full file reads, search outputs, and dependency traces. The developer notices the main conversation context is filling up rapidly and fears context exhaustion before the plan is complete. What is the most appropriate technique to preserve main session context during verbose exploration?

A) Instruct Claude in plan mode to read only top-level entry points and package manifests, skipping deep dependency traces to keep token usage low.
B) Invoke `/compact` manually after every major search or file-read batch to continually summarize the conversation history before the context limit is reached.
C) Exit plan mode and switch to direct execution partway through discovery so Claude starts making incremental edits instead of running read-only searches.
D) Delegate discovery to the Explore subagent so verbose tool outputs stay isolated and only a structured summary returns to the main session.

**Correct Answer: D**
The Explore subagent is specifically designed to isolate verbose discovery work from the main conversation context. It performs the exploration and returns a structured summary, preventing raw tool results from consuming the main session's context budget. Option C abandons the architectural exploration prematurely. Option B helps but running `/compact` after every tool call is operationally cumbersome and loses detail that may still be needed. Option A artificially limits the exploration and would produce an incomplete analysis for complex migrations.

---

### Task 3.5: Apply iterative refinement techniques for progressive improvement

**Q47.** A developer asks Claude Code to reformat date strings in a data pipeline. After the first attempt, the output format is partially correct but inconsistent: some dates are formatted as `YYYY-MM-DD`, others as `MM/DD/YYYY`. Prose instructions like "always use ISO 8601" have been tried twice without improvement. What technique is most likely to resolve the inconsistency?

A) Split the task into two turns by asking Claude to draft a regex-based normalization helper first and then apply that helper in a follow-up pass.
B) Rewrite the system prompt with stronger directive phrasing, uppercase constraints, and explicit prohibitions against slash-separated dates.
C) Provide 2-3 concrete input/output examples of the transformation, including edge cases like two-digit years and ambiguous formats.
D) Switch into plan mode so Claude inspects existing date-parsing utilities across the repository before generating the reformatted pipeline output.

**Correct Answer: C**
Concrete input/output examples are the most effective way to communicate expected transformations when prose instructions are interpreted inconsistently. Showing `"3/15/2024" -> "2024-03-15"` is unambiguous in a way that "use ISO 8601" is not. Option B is unlikely to improve results; emphasis does not resolve ambiguity. Option D is for architectural decisions, not formatting refinement. Option A adds complexity and still does not clarify what the correct transformation looks like.

---

**Q48.** A development team is using Claude Code to implement a new authentication module. Before any implementation begins, the team lead wants to ensure Claude surfaces potential security considerations, edge cases, and design tradeoffs that the team may not have anticipated. Which iterative refinement technique is most appropriate here?

A) Author a comprehensive upfront specification document detailing known endpoints and token lifetimes, then pass it to Claude for direct implementation.
B) Generate a minimal working authentication scaffold immediately and iteratively patch security gaps as reviewers spot them during pull request review.
C) Use the interview pattern: have Claude question the team on requirements, constraints, and assumptions before proposing a design.
D) Write an exhaustive integration test suite upfront covering expected login flows and ask Claude to iterate until every test case passes.

**Correct Answer: C**
The interview pattern is designed to surface design considerations and uncover assumptions the developer may not have anticipated before any implementation begins. It is particularly valuable in domains like security where overlooked edge cases carry high risk. Option A bypasses the opportunity to surface gaps before implementation is locked in. Option B defers the discovery of design issues until after implementation, when the cost of changes is higher. Option D (test-driven iteration) is effective for well-defined behavior but cannot surface considerations the team has not yet thought of.

---

**Q49.** Claude Code generated a data transformation function that has three separate issues: an off-by-one error in a loop, a missing null check for an optional field, and an incorrect sort order. Each issue is in a completely different part of the function and none of them interact. What is the recommended approach for addressing these issues?

A) Fix them sequentially: address each issue in a separate message and verify the fix before moving to the next.
B) Ask Claude to regenerate the entire function from scratch rather than patching the existing code.
C) Address the off-by-one error and null check together since they are in loops, then fix the sort order separately.
D) Report all three issues in a single detailed message so Claude has full context for all fixes at once.

**Correct Answer: A**
When issues are independent, sequential iteration is appropriate: fixing each one separately and verifying the fix before moving on reduces the chance of fixes interfering with each other and makes each change easier to review. The guidance for sending all issues in a single message applies when the issues interact and Claude needs full context to resolve them together. Option D is suited to interacting problems, not independent ones. Option B discards working code unnecessarily. Option C creates an arbitrary grouping not based on actual interaction.

---

**Q51.** A developer has identified three issues in a data processing module: two logic bugs that interact because they both affect the same intermediate result, and a set of five inconsistent variable names scattered across multiple files. The logic bugs produce incorrect output only when both are present; the naming violations are independent style issues. How should these issues be addressed using iterative refinement?

A) Address all eight issues one by one in eight separate sequential turns, running verification checks after each individual bug or rename.
B) Resolve all five independent variable-naming violations first to clean up the code, then report the two interacting logic bugs together in a follow-up.
C) Submit all eight issues—both interacting logic bugs and all five naming violations—in a single prompt so Claude resolves every file in one pass.
D) Bundle the two interacting logic bugs in one message to fix together, then resolve and verify the independent naming issues sequentially.

**Correct Answer: D**
The guidance for batching issues is based on whether they interact. The two logic bugs interact and Claude needs full context on both to resolve them correctly, so they should be reported together. The naming violations are independent and do not affect correctness, so sequential iteration is appropriate: fix each one and verify before moving to the next. Option C lumps all issues together, which adds noise when Claude is resolving the interacting bugs. Option B addresses ordering by complexity rather than by interaction. Option A applies sequential iteration to interacting bugs, which risks an incomplete fix.

---

**Q52.** A team is adding a caching layer to an existing microservice. The service was written two years ago by engineers who are no longer on the team, and its internal patterns for dependency injection and lifecycle management are unfamiliar to the current developer. Before writing any code, the developer wants to ensure Claude surfaces all relevant design considerations. Which iterative refinement technique is most appropriate?

A) Provide the service's entry point files to Claude and ask it to generate a caching design document for review.
B) Use the interview pattern: ask Claude to question you about the service's architecture, existing lifecycle hooks, and caching requirements before proposing any design.
C) Start with a minimal proof-of-concept cache for one endpoint and iterate by describing any failures encountered during testing.
D) Ask Claude to implement a generic Redis-based caching layer using standard patterns for the framework, then review its output for compatibility issues.

**Correct Answer: B**
The interview pattern is specifically designed for situations where the developer may not have anticipated all relevant design considerations. By asking Claude to question the developer about the service's patterns and constraints before implementing, it surfaces assumptions about lifecycle management, cache invalidation strategy, and dependency injection that the developer may not have known to specify upfront. Option D proceeds with generic patterns that may be incompatible with the unfamiliar service. Option A produces a design document but does not interactively surface considerations the developer has not yet thought of. Option C defers discovery to runtime failures rather than surfacing design issues before any code is written.

---

### Task 3.6: Integrate Claude Code into CI/CD pipelines

**Q10.** Your pipeline script runs `claude "Analyze this pull request for security issues"` but the job hangs indefinitely. Logs indicate Claude Code is waiting for interactive input. What's the correct approach?

A) Add the `-p` flag: `claude -p "Analyze this pull request for security issues"`
B) Add the `--batch` flag: `claude --batch "Analyze this pull request for security issues"`
C) Set the environment variable `CLAUDE_HEADLESS=true` before running the command
D) Redirect stdin from `/dev/null`: `claude "Analyze this pull request for security issues" < /dev/null`

**Correct Answer: A**
The `-p` (or `--print`) flag is the documented way to run Claude Code in non-interactive mode. Options B and C reference non-existent features. Option D is a Unix workaround that doesn't properly address Claude Code's command syntax.

---

**Q50.** A CI pipeline runs Claude Code to generate test cases for each pull request. The team discovers that Claude is consistently suggesting test scenarios that already exist in the existing test files, wasting review time. Which change to the CI workflow or configuration most directly addresses this problem?

A) Use `--output-format json` with `--json-schema` so that test suggestions are machine-parseable for deduplication.
B) Add the `-p` flag to the CI invocation command to prevent interactive prompts.
C) Add a post-processing script to the pipeline that compares Claude's suggestions against the existing test files and filters duplicates.
D) Document in `CLAUDE.md` the testing standards, available fixtures, and instruct Claude to review existing test files before suggesting new scenarios.

**Correct Answer: D**
Providing existing test files in context and documenting testing standards in `CLAUDE.md` directly instructs Claude to avoid duplicate suggestions at generation time. This is the most efficient fix because it addresses the root cause: Claude does not know what tests already exist. Option B prevents interactive hangs but does not affect test content. Option A improves parseability but does not prevent duplicate suggestions. Option C is a workaround that adds pipeline complexity without fixing the underlying issue.

---

**Q53.** A CI pipeline uses Claude Code to review pull requests and needs to post inline comments on specific lines in GitHub. The pipeline currently receives Claude's output as unstructured text, which requires a fragile regex parser to extract file paths, line numbers, and comment text. The parser breaks regularly as Claude's output format drifts between runs. What is the most robust solution?

A) Switch from inline comments to a single summary comment, which is easier to extract since it does not require line-level parsing.
B) Add a post-processing step that uses a second Claude call to normalize the first response into a consistent structured format.
C) Add stricter formatting instructions to the system prompt specifying the exact text structure expected, and add validation to reject any response that does not match.
D) Use `--output-format json` combined with `--json-schema` to define a schema with `file`, `line`, and `comment` fields, so each finding is machine-parseable by construction.

**Correct Answer: D**
Using `--output-format json` with `--json-schema` produces structured output that conforms to the defined schema by construction, eliminating format drift entirely. The pipeline can parse the JSON directly without a regex layer. Option C makes prompt instructions more rigid but still relies on Claude maintaining format consistency across runs, which is the root cause of the breakage. Option B adds latency and cost by introducing a second API call for normalization. Option A changes the feature behavior to work around the parsing problem rather than solving it.

---

**Q102.** Your CI pipeline runs `claude -p` to automatically triage flaky test failures on pull requests. Twice this month, an unusual build error caused Claude Code to loop through dozens of tool calls, racking up $18 in API spend before the CI runner's 45-minute job timeout finally killed the process.

What CLI configuration ensures Claude Code itself bounds iterations and spend during non-interactive CI runs?

A) Add a `PostToolUse` hook that counts shell commands in a temporary file and calls `kill -9` on the parent runner process when count exceeds ten.
B) Pass `--output-format json` alongside a system prompt instruction stating "stop after at most 8 tool calls and never exceed $1.50 in token spend."
C) Pass `--max-turns` and `--max-budget-usd` flags on the `claude -p` invocation so Claude Code deterministically caps agentic turns and API spend.
D) Switch the CI invocation from `claude -p` to the Message Batches API, because batch requests automatically enforce a strict $1.00 spend ceiling per job.

**Correct Answer: C**
Claude Code CLI provides `--max-turns` (capping agentic tool-use iterations) and `--max-budget-usd` (capping estimated API spend) specifically so non-interactive pipeline runs stop cleanly on their own rather than iterating or spending without bound. Option A is a fragile OS-level hack. Option B relies on probabilistic prompt compliance (and the model cannot track dollar spend accurately). Option D misunderstands the Batch API (which also cannot run multi-turn agentic loops).

---

**Q103.** A DevOps engineer adds a CI step that runs `claude -p "Check this migration for locking hazards" --system-prompt "You are a PostgreSQL DBA."`. Immediately after deploying this change, Claude stops using its built-in file reading and search behavior cleanly and behaves unpredictably compared to interactive runs.

Why did this happen, and what CLI flag should the engineer use instead?

A) `--system-prompt` is only valid in interactive terminal sessions and is silently ignored under `-p`; move the DBA instructions into `.mcp.json`.
B) `--system-prompt` replaces Claude Code's entire default prompt; use `--append-system-prompt` to add the DBA role while keeping built-in guidance.
C) `--system-prompt` disables all built-in tools (`Read`, `Grep`, `Glob`, `Bash`) unless `--allowedTools "*"` is explicitly passed alongside it.
D) `--system-prompt` overrides `CLAUDE.md` and `.claude/rules/` precedence; rename the flag to `--override-claude-md` to keep repository rules active.

**Correct Answer: B**
In Claude Code CLI, `--system-prompt` completely replaces the default system prompt (stripping out Claude Code's built-in operating guidance), whereas `--append-system-prompt` extends the default system prompt so you can layer domain-specific CI instructions without losing core behavior. Options A, C, and D misstate how `--system-prompt` works.

---

**Q104.** Your team runs automated Claude Code pull request reviews in CI. You face two problems: (1) review-specific rules (such as skipping generated `migrations/` files and ignoring formatting nits) are cluttering `CLAUDE.md` and distracting engineers during normal coding sessions, and (2) whenever a developer pushes a follow-up commit to a PR, Claude re-posts identical comments for issues it already flagged on commit 1.

What combined CI configuration solves both issues cleanly?

A) Move all coding and review guidelines into `.claude/rules/ci.md` with `paths: ["**/*"]`, and delete all existing PR comments before running each fresh Claude Code review.
B) Keep review-specific skip rules inside root `CLAUDE.md` under a `## CI Only` header, and increase `--max-turns` so Claude manually inspects git commit history for old PR comments.
C) Create a personal `~/.claude/REVIEW.md` on the CI runner image, and run three independent review passes per commit using majority voting to deduplicate repeated findings.
D) Place review-only instructions in repository `REVIEW.md`, and pass prior findings in context on re-runs so Claude reports only new or unaddressed issues.

**Correct Answer: D**
`REVIEW.md` is the dedicated repository file for code-review-only instructions (keeping review tuning separate from general `CLAUDE.md` development rules). To avoid duplicate PR comments across commits, include prior review findings in context on re-runs and instruct Claude to report only new or still-unaddressed issues. Option A destroys comment threads and loads CI rules globally. Option B keeps clutter in `CLAUDE.md`. Option C uses a non-version-controlled path and misapplies majority voting.

---

**Q125.** Your security team wants to run Claude Code headlessly in GitHub Actions to scan pull request diffs for hardcoded secrets and emit machine-parseable JSON findings. The job must never hang waiting for interactive approval, must never allow arbitrary file edits or unapproved shell commands, and must enforce hard iteration and cost ceilings.

Which CLI invocation pattern satisfies all of these CI/CD requirements?

A) Run `claude -p` with `--permission-mode dontAsk`, a scoped `--allowedTools` list, `--max-turns`, `--max-budget-usd`, `--output-format json`, and `--json-schema`.
B) Run `claude --interactive=false` with `--permission-mode bypassPermissions`, no turn limit, and a system prompt warning Claude never to modify files or spend over $1.
C) Run `claude -p` with `--output-format text` and a `PostToolUse` hook that parses stdout markdown headings into JSON after the job exits.
D) Run `claude --batch` inside a Docker container and rely on the CI runner's 60-minute job timeout to cap both tool permissions and API token spend.

**Correct Answer: A**
For hardened CI/CD automation, combine `-p` (headless print mode) with `--permission-mode dontAsk` (auto-denies any tool not explicitly pre-approved rather than prompting), a tightly scoped `--allowedTools` allowlist, deterministic `--max-turns` and `--max-budget-usd` ceilings, and `--output-format json` + `--json-schema` (which returns validated JSON under `structured_output`). Option B grants unrestricted permissions via `bypassPermissions` and relies on prompt warnings. Option C gives up schema enforcement. Option D uses a nonexistent `--batch` flag and leaves permissions and spend unguarded.

---

## Domain 4: Prompt Engineering & Structured Output

### Task 4.1: Design prompts with explicit criteria to improve precision and reduce false positives

**Q55.** A CI code review prompt flags 60% of pull requests for "potential security vulnerabilities." Developers have stopped reading the reports because nearly all flags are false positives on standard input validation patterns they consider acceptable. Adding "only report high-confidence findings" to the prompt has had no measurable effect. What is the most effective next step?

A) Temporarily disable the security category while adding explicit criteria and code examples separating reportable flaws from acceptable patterns.
B) Instruct Claude to attach a self-reported numerical confidence score to each finding and drop any security warning rated below 80% in post-processing.
C) Remove AI-based security checks entirely and substitute a deterministic rule-based static analyzer to eliminate false positives across pull requests.
D) Upgrade the CI workflow to a larger frontier model tier while keeping the high-confidence directive unchanged so the reviewer exercises better judgment.

**Correct Answer: A**
General instructions like "only report high-confidence findings" fail to reduce false positives because they do not define what counts as a positive. Temporarily disabling the noisy category restores developer trust immediately while explicit criteria with examples give Claude the specificity needed to distinguish real issues from acceptable patterns. Option C abandons the AI-based review entirely rather than fixing it. Option D is unlikely to change false positive rates when the root cause is imprecise criteria. Option B relies on self-reported confidence scores, which are poorly calibrated for LLMs.

---

**Q56.** A Claude-based pull request reviewer raises "magic number" warnings on every numeric literal in the codebase, including well-understood constants like HTTP status codes and standard buffer sizes. Developers want magic numbers flagged only when they appear in business logic with no explanation. How should the prompt be updated?

A) Maintain an explicit allowlist of safe numeric constants (`200`, `404`, `1024`, `4096`, etc.) in the prompt and instruct Claude never to flag literals present on that list.
B) Add a severity field (`low`, `medium`, `high`) to every review finding and instruct the reviewer to omit any magic-number warning rated `low`.
C) Add general guidance instructing Claude to exercise engineering judgment and only flag numeric literals that genuinely behave like magic numbers in context.
D) Add explicit criteria: flag undocumented numeric literals in business logic calculations, excluding HTTP codes, standard buffer sizes, and commented values.

**Correct Answer: D**
Explicit, specific criteria that define what to report and what to exclude are far more effective than general guidance or exclusion lists. Describing the precise conditions that make a number "magic" gives Claude a clear decision rule rather than requiring inference. Option C is the kind of vague instruction that causes the problem in the first place. Option B introduces a severity layer that does not address the underlying definitional problem. Option A would require maintaining an incomplete and fragile list that does not generalize to new values.

---

**Q57.** A Claude-based code reviewer is generating inconsistent feedback on documentation quality: sometimes flagging missing docstrings for private helper functions, sometimes not; sometimes requiring full parameter descriptions, sometimes accepting one-line summaries. The team wants consistent, predictable documentation feedback on public API functions only. Which change most directly addresses the inconsistency?

A) Execute three parallel review passes per pull request using majority voting, retaining only documentation comments raised by at least two of the three runs.
B) Define explicit criteria: require public API docstrings to include a one-sentence summary, parameter details, and return value; exclude private functions.
C) Add a high-priority system instruction telling Claude to "apply documentation standards consistently and carefully" across every file in the pull request.
D) Split the PR review into separate single-concern passes—dedicated runs for security, documentation, and style—so documentation checks receive undivided focus.

**Correct Answer: B**
Explicit criteria that specify exactly what is required, for which functions, and at what level of detail eliminate the ambiguity that causes inconsistency. Without a clear definition of "documented," Claude must infer the threshold each time, leading to variable results. Option C is the type of general instruction that already produces the problem. Option A adds overhead and suppresses legitimate feedback that may only appear in one instance. Option D separates concerns but does not fix the definition of what counts as adequate documentation.

---

**Q105.** Your automated pull request reviewer tags findings as `critical`, `high`, `medium`, or `low`. Teams complain that identical race conditions are labeled `critical` on one PR and `medium` on another, while minor naming suggestions occasionally show up as `high`, making CI severity gates unusable.

What change most directly stabilizes severity classification?

A) Instruct Claude in the system prompt to "be conservative with severity ratings and reserve `critical` only for truly severe production blockers."
B) Run each pull request through two separate models and average their numeric severity ratings before applying CI merge-blocking rules.
C) Define explicit severity criteria for each tier paired with concrete code examples demonstrating what belongs in each level.
D) Collapse the four severity tiers into a single binary `blocking` boolean without changing the prompt criteria so the model has fewer labels to choose between.

**Correct Answer: C**
Explicit categorical criteria backed by concrete code examples for every severity level give Claude unambiguous decision boundaries, producing consistent classification across runs. Option A uses vague prose ("be conservative"), which fails to improve precision. Option B adds cost and latency without defining what each severity means. Option D reduces granularity without clarifying what constitutes a blocking issue.

---

### Task 4.2: Apply few-shot prompting to improve output consistency and quality

**Q58.** A team uses Claude to generate code review comments for pull requests. The comments are technically accurate but vary widely in format: some include file paths and line numbers, others are vague summaries, some use bullet points, and others write prose paragraphs. Developers want a consistent, actionable format: file path, line number, issue description, suggested fix. What is the most effective way to achieve this?

A) Provide 2-4 few-shot examples showing the desired format—file path, line number, issue description, and suggested fix—across different issue types.
B) Add a prose format specification to the system prompt enumerating the four required fields and reminding Claude not to fall back to narrative summaries.
C) Append a self-critique step asking Claude to inspect its draft comments and rewrite any bullet or paragraph that omits the four required fields.
D) Run the review with `--output-format json` and write a post-processing formatter script to normalize arbitrary review text into the four target fields.

**Correct Answer: A**
Few-shot examples demonstrating the exact desired output format are the most effective technique for achieving consistently formatted output when detailed instructions alone produce inconsistent results. Seeing concrete examples of the format makes the requirement unambiguous. Option B is a format specification that has likely already been tried given the problem description. Option D introduces parsing complexity and does not ensure consistent generation. Option C adds a round-trip that may still produce inconsistent intermediate output.

---

**Q59.** A structured data extraction system is extracting contract clauses from legal documents. The model handles standard clauses well but consistently misclassifies ambiguous clauses that could fit two or more categories, such as a clause that contains both termination conditions and force majeure language. What approach is most effective for improving accuracy on these edge cases?

A) Require the model to emit a confidence score on every extracted clause and automatically route low-confidence items to human reviewers without changing the prompt.
B) Expand the prompt with additional few-shot examples of standard, unambiguous termination and force majeure clauses to strengthen the overall category definitions.
C) Add targeted few-shot examples of ambiguous clauses, showing the reasoning for classifying overlapping termination and force majeure language into one category.
D) Switch from LLM classification to pure span extraction—have Claude pull raw clause text without labeling it—and route extracted clauses through a rule-based classifier.

**Correct Answer: C**
Targeted few-shot examples for ambiguous scenarios that show the reasoning behind the classification decision are the most effective technique for improving handling of edge cases. Standard examples do not teach the model how to handle cases that span category boundaries. Option B reinforces behavior that already works rather than addressing the gap. Option D sidesteps the classification problem rather than solving it. Option A is a reasonable operational safeguard but does not improve model accuracy.

---

**Q60.** A document extraction system uses Claude to pull financial figures from quarterly earnings reports. The reports have varied formats: some use tables, some use inline prose, some use both. Extraction accuracy for tabular data is high (94%) but prose-only documents show only 72% accuracy. What is the most targeted approach to improve prose extraction accuracy?

A) Increase the system prompt's emphasis on accuracy with stronger language and more detailed instructions.
B) Add few-shot examples specifically showing correct extraction from prose-formatted documents, including cases where numbers appear in sentence form rather than tables.
C) Pre-process all documents to convert prose financial data into table format before sending to Claude.
D) Use a separate prompt for prose documents that instructs Claude to first identify all sentences containing numbers, then extract figures from those sentences only.

**Correct Answer: B**
Few-shot examples demonstrating correct extraction from documents with varied formats directly address the accuracy gap on prose documents. The model already generalizes well to tabular data; the gap is in prose, and targeted examples for that format close the gap most efficiently. Option A relies on emphasis, which does not resolve structural pattern differences. Option C requires reliable pre-processing of arbitrarily structured prose, which is non-trivial. Option D adds complexity and may miss numbers that are discussed without appearing in sentences Claude isolates.

---

**Q106.** Your CI reviewer frequently flags intentional project patterns—such as custom retry wrappers and internal structured loggers—as "missing error handling" or "non-standard logging." Your team worries that enumerating every single helper function in a static ignore list will become stale whenever engineers add new utilities.

What change best reduces these false positives while generalizing to new code patterns?

A) Include 2–4 contrastive few-shot examples distinguishing acceptable local project idioms from genuine bugs so Claude generalizes to novel patterns.
B) Provide twenty few-shot examples of only genuine bugs with zero acceptable-code examples so Claude concentrates its attention budget exclusively on defect signatures.
C) Replace few-shot examples with a regex pre-filter that strips lines containing the team's helper function names from the git diff before sending it to Claude.
D) Switch the review job to `--output-format json` without changing the prompt, relying on JSON schema validation to suppress false positives on local helper wrappers.

**Correct Answer: A**
Contrastive few-shot examples showing both acceptable local idioms and genuine issues—alongside the reasoning behind the distinction—enable Claude to generalize judgment to novel patterns without maintaining a brittle static allowlist. Option B gives no positive reference for acceptable idioms. Option C strips context from diffs and still requires maintaining a brittle pattern list. Option D enforces output syntax, not review judgment.

---

### Task 4.3: Enforce structured output using tool use and JSON schemas

**Q61.** Your extraction pipeline uses a prompt that requests JSON output with a code block. In production, approximately 3% of responses have JSON syntax errors: missing commas, unescaped characters, or truncated objects. These errors break your downstream parser and require manual reprocessing. What is the most reliable way to eliminate JSON syntax errors?

A) Add a validation step that re-runs the prompt if the output fails JSON parsing, up to 3 retries.
B) Use a regex post-processor to fix the most common syntax errors before passing output to the parser.
C) Switch to tool use with a defined JSON schema as the input parameter; extract structured data from the `tool_use` response block.
D) Add an instruction to the prompt: "Your response must be valid JSON. Double-check for syntax errors before responding."

**Correct Answer: C**
Constrained decoding via a defined JSON schema eliminates JSON syntax errors by construction—either through `tool_use` (with `"strict": true` on the tool definition for agentic tool calls) or via Anthropic's native Structured Outputs (`output_config.format` with `{"type": "json_schema", "schema": ...}`) for direct structured JSON responses. Option A only reduces failure frequency. Option D relies on probabilistic self-checking. Option B is a brittle workaround that cannot cover all malformed JSON cases.

---

**Q62.** Your structured data extraction pipeline processes invoices. You have two extraction tools: `extract_invoice_schema` and `extract_receipt_schema`. For each document, you do not know in advance which type it is. After switching to `tool_choice: "auto"`, you observe that 30% of the time the model returns a text description of what it found rather than calling either tool. What is the correct fix?

A) Set `tool_choice: {"type": "tool", "name": "extract_invoice_schema"}` to always call a specific tool.
B) Set `tool_choice: "any"` to guarantee the model calls one of the available extraction tools without specifying which one.
C) Consolidate both schemas into a single `extract_document_schema` tool using an optional `document_type` enum and nullable union fields for invoice and receipt properties.
D) Add a strict system prompt directive with few-shot examples instructing the model to always invoke one of the extraction tools and never emit conversational text.

**Correct Answer: B**
`tool_choice: "any"` guarantees the model calls a tool rather than returning conversational text, without requiring you to specify which tool. This is exactly the documented use case when you have multiple valid tools and want to ensure one is called. Option A forces a specific tool, which defeats the purpose when you do not know the document type in advance. Option D is a prompt-based approach with probabilistic compliance, which already failed as evidenced by the 30% text response rate. Option C is a valid architectural change but requires more engineering effort than a single configuration change.

---

**Q107.** Your extraction tool schema marks `secondary_contact_email` and `purchase_order_number` as required non-nullable strings. When processing vendor contracts that genuinely do not contain a purchase order number, Claude fabricates plausible values like `"PO-00000"` or `"N/A-PENDING"` to satisfy the schema.

What change most directly prevents this fabrication?

A) Keep both fields required and non-nullable, and add a system prompt rule commanding Claude never to invent placeholder purchase order numbers under any circumstances.
B) Remove the JSON schema entirely and parse free-text markdown output so Claude can explain in prose whenever a contract lacks a purchase order number.
C) Add a post-processing regex that deletes any extracted string matching `"PO-00000"` or `"N/A"` after the `tool_use` call finishes.
D) Mark potentially absent fields as optional and nullable (`["string", "null"]`) so Claude returns `null` rather than fabricating values.

**Correct Answer: D**
Marking potentially absent fields as required non-nullable strings forces the model to invent values to satisfy constrained schema validation. Making those fields optional/nullable lets Claude accurately return `null` when a source document omits the data. Option A contradicts the hard schema constraint. Option B sacrifices guaranteed JSON syntax. Option C catches only a handful of hardcoded placeholder strings.

---

**Q108.** You are extracting expense categories from heterogeneous vendor receipts using `tool_use` with a JSON schema. Most receipts fall into six standard categories (`travel`, `lodging`, `meals`, `software`, `hardware`, `office`), but roughly 8% are genuinely ambiguous and 5% represent novel expense types not yet in the standard list.

How should you design the category schema and prompt to handle these cases cleanly?

A) Replace the enum with an unconstrained free-text string field so Claude invents whatever label best describes every receipt without schema restrictions.
B) Add `"unclear"` for ambiguous items and `"other"` paired with an `other_detail` string to the enum schema alongside format normalization rules in the prompt.
C) Restrict the enum strictly to the six standard categories and force Claude to pick the closest match on every receipt so downstream dashboards never see unexpected labels.
D) Create six separate extraction tools—one per expense category—and set `tool_choice: "auto"` so Claude emits conversational text whenever a receipt does not match any of the six.

**Correct Answer: B**
Adding `"unclear"` for ambiguous cases prevents forced misclassifications, while the `"other"` + detail string pattern handles extensible categories cleanly without losing schema discipline—paired with prompt normalization rules for inconsistent source formatting. Option A destroys categorical consistency. Option C forces wrong labels on ambiguous/novel items. Option D breaks structured output guarantees.

---

**Q112.** After migrating your invoice extraction pipeline to `tool_use` with a strict JSON schema, JSON parsing failures drop to 0%. However, downstream QA still catches errors in 4% of records: valid JSON strings where the vendor's mailing address was placed in `billing_address` or where `tax_amount` plus `subtotal` does not equal `total_amount`.

What does this demonstrate about strict JSON schemas via `tool_use`?

A) The JSON schema is missing `additionalProperties: false`, which is the only setting needed to enforce cross-field arithmetic and semantic placement rules.
B) Strict JSON schemas prevent syntax errors, not semantic errors (wrong field placement or bad math), which still need semantic validation.
C) Using `tool_choice: "any"` instead of forced tool selection disables strict schema validation on nested numeric fields and address strings.
D) Strict JSON schemas only validate top-level required keys; nested object fields require Pydantic on the client side to guarantee valid JSON syntax.

**Correct Answer: B**
Strict JSON schemas (whether enforced via `tool_use` with `"strict": true` or native Structured Outputs via `output_config.format`) guarantee syntactic and structural conformance—eliminating broken JSON and wrong types—but they cannot guarantee semantic truth. Values can still land in the wrong field or fail arithmetic invariants, so semantic checks and validation-retry loops remain essential. Options A, C, and D misstate what JSON Schema validation enforces.

---

**Q126.** You are building a document-extraction pipeline on the Messages API that converts uploaded vendor contracts directly into validated JSON records—with no external tools to invoke—and previously relied on prefilling the assistant turn with `"{"` plus prompt instructions. After upgrading to a newer Claude model, prefilled requests begin failing with HTTP 400 errors, and unprefilled prompt-only runs occasionally include markdown fences or missing fields.

What is the most reliable way to enforce strict JSON schema compliance on the model's final response?

A) Keep prompt-based formatting and add a regex stripper that removes markdown code fences before passing the text to `json.loads()` with three automatic retries.
B) Continue sending the `"{"` assistant prefill alongside a legacy `anthropic-beta: structured-outputs-2025-11-13` header to override the HTTP 400 validation check.
C) Configure native Structured Outputs via `output_config.format` with `type: "json_schema"` and a schema setting `additionalProperties: false` and nullable types for absent fields.
D) Lower `temperature` to `0.0` and repeat the full JSON schema in both the system prompt and the user message so constrained sampling activates automatically.

**Correct Answer: C**
When you need Claude's **final assistant response** guaranteed to match a JSON schema without calling tools, Anthropic's native Structured Outputs (`output_config.format` with `{"type": "json_schema", "schema": ...}`, replacing the deprecated beta `output_format` parameter) uses constrained decoding to guarantee schema compliance. Every object must specify `additionalProperties: false` and list all properties in `required` (using `["string", "null"]` for potentially absent fields). Assistant message prefilling is deprecated/unsupported on newer Claude models (returning HTTP 400) and is incompatible with `output_config.format`. Options A and D remain probabilistic; Option B relies on deprecated mechanisms.

---

### Task 4.4: Implement validation, retry, and feedback loops for extraction quality

**Q63.** An invoice extraction pipeline uses tool use with a strict JSON schema. After validation, 8% of extracted invoices fail a business rule check: the sum of line item amounts does not equal the `total_amount` field. These are semantic errors, not schema syntax errors. The invoices are well-formed documents with no missing data. How should you implement the retry loop?

A) Add a `calculated_total` schema property computed deterministically from the extracted line items in post-processing, then override `total_amount` with that computed sum as the canonical invoice total.
B) Retry the identical extraction request up to 3 times with slightly higher `temperature` sampling so non-deterministic decoding can converge on consistent line-item and total values.
C) Flag all invoices with this error as missing data and route them directly to human review without retry.
D) Include the original document, failed extraction, and specific mismatch ("line items sum to X, total_amount is Y") in a retry prompt for self-correction.

**Correct Answer: D**
Retry-with-error-feedback works by giving the model the specific discrepancy it needs to self-correct. Since the invoices are well-formed and the data is present, the model has the information it needs to fix the arithmetic alignment on retry. Option B retries without feedback and is unlikely to improve results since the model will reproduce the same error. Option C routes to human review prematurely when a retry with feedback could resolve the issue. Option A silently replaces the model's extracted total with a calculated value, which could propagate errors if the line items themselves were extracted incorrectly.

---

**Q64.** A CI code review pipeline is generating false positive findings at a high rate. The team wants to understand which specific code constructs are being flagged incorrectly so they can refine the prompt. The current findings output only includes `file`, `line`, and `description`. What schema change would best enable systematic false positive analysis?

A) Add an `is_false_positive` boolean field and instruct Claude to self-label its own false positives.
B) Add a numeric `confidence` field (0-100) and a `severity` enum to each finding so the team can threshold out uncertain alerts and track precision across score buckets.
C) Add a `detected_pattern` field to each finding recording the specific code construct or pattern that triggered it.
D) Add a standardized `category` enum (such as `null_deref`, `race_condition`, or `injection`) so findings can be aggregated by rule family to see which defect types fail most often.

**Correct Answer: C**
The `detected_pattern` field directly captures what code construct triggered each finding, enabling the team to identify which patterns produce the most false positives and update prompt criteria accordingly. Option B provides confidence scores but does not identify what prompted the finding. Option D allows grouping but not pattern-level debugging. Option A asks Claude to self-identify its own false positives, which is unreliable since the model cannot accurately distinguish true from false positives without ground truth.

---

**Q67.** A financial document extraction pipeline is failing on the "guarantor address" field for a set of loan summaries. After 3 retry attempts with error feedback, the field still extracts as null. Each retry prompt includes the original document and the validation error. What should you investigate before scheduling further retries?

A) Verify whether the guarantor address actually appears in the loan summary rather than only being referenced in an external exhibit.
B) Escalate failed extractions to a higher-capability model tier with extended thinking enabled so the model can better parse dense multi-column legal text in the loan summary.
C) Update the JSON schema to mark `guarantor_address` as nullable and optional, allowing schema validation to succeed and the pipeline to continue whenever the field extracts as null.
D) Increase the retry limit from 3 to 5, since complex field extraction may require more attempts to converge.

**Correct Answer: A**
Retries are only effective when the information needed to satisfy the validation is present in the document. A loan summary that references guarantor details in an external exhibit does not contain the address. No number of retries will extract information that is not in the input. Before adding retry cycles, validate that the target field is actually present in the source document. Option D adds more retries without diagnosing why the existing retries are failing. Option B may improve performance on difficult extractions but does not address absence of data. Option C removes the validation rather than diagnosing the root cause.

---

**Q109.** Your invoice extraction system processes messy scanned PDFs where vendors occasionally print a wrong arithmetic total on the source invoice itself, or where line items conflict with a summary table on page 2. You want arithmetic discrepancies and contradictory source data to surface cleanly for downstream review without silently hiding either value.

What approach best supports this review flow?

A) Extract both `stated_total` and `calculated_total` alongside a `conflict_detected` boolean flag so source discrepancies surface cleanly for validation.
B) Extract only `total_amount` and instruct Claude in the prompt to silently correct any arithmetic mistake it notices in the vendor's printed invoice before emitting JSON.
C) Configure `tool_choice: "auto"` so Claude skips calling the extraction tool whenever a PDF contains contradictory totals and instead writes a free-text warning message.
D) Keep only `stated_total` in the schema and reject every document where line items disagree with the printed total as a JSON syntax error inside the MCP server.

**Correct Answer: A**
Extracting `calculated_total` alongside `stated_total` and exposing a `conflict_detected` boolean preserves both the verbatim source figure and the computed check, making source-document inconsistencies immediately visible to downstream validation and review workflows. Option B silently alters source financial figures. Option C breaks structured output. Option D conflates source data conflicts with JSON syntax errors.

---

### Task 4.5: Design efficient batch processing strategies

**Q11.** Your team wants to reduce API costs. Two workflows: (1) a blocking pre-merge check that must complete before developers can merge, and (2) a technical debt report generated overnight for review the next morning. Your manager proposes switching both to the Message Batches API for 50% cost savings. How should you evaluate this proposal?

A) Keep real-time calls for both workflows to avoid batch result ordering issues.
B) Switch both workflows to batch processing with status polling to check for completion.
C) Switch both to batch processing with a timeout fallback to real-time if batches take too long.
D) Use batch processing for the technical debt reports only; keep real-time calls for pre-merge checks.

**Correct Answer: D**
The Message Batches API has up to 24-hour processing times with no guaranteed latency SLA. This makes it unsuitable for blocking pre-merge checks but ideal for overnight batch jobs. Option B is wrong because relying on "often faster" completion isn't acceptable for blocking workflows. Option A reflects a misconception: batch results can be correlated using `custom_id` fields.

---

**Q65.** A compliance team runs a weekly audit that analyzes 50,000 contract documents for regulatory clauses. The audit results are reviewed by a compliance analyst every Monday morning. The team is considering the Message Batches API. A colleague raises a concern: "What if a batch fails partway through the 50,000 documents?" How should partial batch failures be handled?

A) Set a shorter processing window timeout to force faster completion and reduce the risk of partial failures.
B) Resubmit the entire 50,000-document batch as an atomic unit whenever any item errors, avoiding the state-tracking and deduplication overhead of partial-batch reconciliation.
C) Replace the Message Batches API with concurrent real-time Messages API calls behind an exponential-backoff retry queue, since batch jobs are unsuitable for mission-critical compliance audits.
D) Correlate responses via `custom_id` to identify documents that returned errors and resubmit only those failed items in a new batch.

**Correct Answer: D**
The `custom_id` field is specifically designed for correlating batch request and response pairs, enabling teams to identify which documents failed and resubmit only those, avoiding the cost of reprocessing the entire batch. Option B wastes 50% cost savings by reprocessing successful documents. Option A misunderstands the batch API; processing windows are managed by Anthropic and cannot be shortened on demand. Option C is overly conservative: the batch API is appropriate for non-blocking, latency-tolerant compliance audits, which this workflow is.

---

**Q110.** Your document-extraction service has a strict 30-hour end-to-end SLA from the moment a client uploads a contract until structured JSON is delivered. You want to use the Message Batches API (50% cost savings, up to 24-hour processing window) rather than real-time synchronous calls.

How should you schedule batch submissions so every uploaded contract reliably meets the 30-hour SLA?

A) Accumulate all uploads into a single daily batch submitted at midnight UTC, relying on typical batch turnaround times being well under 6 hours.
B) Submit every individual contract as its own 1-item batch immediately upon upload, since single-item batches bypass the 24-hour processing window.
C) Submit batches on a 4-hour schedule (4h max wait + 24h batch window = 28h worst case, keeping a 2h buffer inside the 30h SLA).
D) Use the Message Batches API with a `max_latency_hours: 6` request parameter so Anthropic prioritizes contracts nearing their SLA deadline.

**Correct Answer: C**
When designing around the Message Batches API's 24-hour worst-case window, calculate submission frequency from worst-case latency: a 4-hour accumulation window plus 24 hours of processing yields 28 hours maximum, staying safely inside the 30-hour SLA with room for post-processing. Option A creates a worst-case delay of 24 + 24 = 48 hours. Options B and D invent nonexistent Batch API guarantees/parameters.

---

**Q111.** Your team plans to run 80,000 regulatory filings through the Message Batches API to cut extraction costs by 50%. Two design ideas come up: (1) letting each batch item execute a 3-turn agentic loop calling live lookup tools mid-request, and (2) refining the extraction prompt directly on the full 80,000-document batch over three consecutive nightly runs.

What is wrong with both proposals?

A) The Message Batches API supports multi-turn tool calling only for up to 10,000 items per batch, so splitting into eight 10,000-item batches resolves both issues.
B) Multi-turn tool calling works natively in the Message Batches API, but prompt refinement must always happen on the full dataset because small samples misrepresent edge cases.
C) Neither proposal has any limitation: the Message Batches API automatically executes registered MCP tools mid-request and waives fees for repeated prompt-tuning batches.
D) The Batch API does not support multi-turn tool calling per request, and prompts should be refined on a small sample before batching 80,000 filings.

**Correct Answer: D**
The Message Batches API processes independent single-turn requests and cannot pause mid-request to execute tools and return results in a multi-turn loop. Additionally, refining and validating prompts on a small representative sample before submitting 80,000 documents maximizes first-pass accuracy and avoids paying repeatedly for large-scale resubmissions. Options A, B, and C misstate Batch API capabilities and cost discipline.

---

### Task 4.6: Design multi-instance and multi-pass review architectures

**Q12.** A pull request modifies 14 files across the stock tracking module. Your single-pass review produces inconsistent results: detailed feedback for some files, superficial comments for others, obvious bugs missed, and contradictory feedback. How should you restructure the review?

A) Run three independent single-pass reviews over the full PR and report only findings that appear in at least two of the three runs.
B) Split into focused passes: analyze each file individually for local issues, then run a separate pass for cross-file data flow.
C) Enforce a repository policy requiring developers to break large PRs into 3-4 file submissions before automated review triggers.
D) Upgrade to a higher-tier model with a larger context window so all 14 modified files receive uniform attention in a single pass.

**Correct Answer: B**
Splitting reviews into focused passes directly addresses attention dilution. Option C shifts burden to developers without improving the system. Option D misunderstands that larger context windows don't solve attention quality issues. Option A would suppress detection of real bugs by requiring consensus on issues that may only be caught intermittently.

---

**Q66.** A developer generates a 300-line module using Claude Code in one session, then asks the same session to review the code for bugs. The review returns "looks good" with minor style suggestions but misses two logic errors that a colleague catches in manual review. What is the most likely cause, and what architectural change addresses it?

A) The review instruction lacked structured checklist criteria; append a multi-point static analysis rubric and edge-case checklist to the same session's review prompt to surface logic bugs.
B) The 300-line generation filled the session's attention budget; split generation into smaller per-function prompts and run `/compact` before asking the same session to review the module.
C) The same session retains generation reasoning context and overlooks its own assumptions; run the review in a second independent Claude instance without that context.
D) The model tier used for generation is more capable than the one used for review; switching both to the same tier resolves the quality gap.

**Correct Answer: C**
Self-review limitation is a known pattern: when a model retains the reasoning context from code generation, it is less likely to identify errors in its own output. An independent review instance without the generator's context approaches the code without prior assumptions and catches issues the generating instance would overlook. Option B addresses context length, not reasoning context bias. Option A might improve detection of certain categories of issues but does not address the fundamental self-review limitation. Option D addresses model selection, not the structural problem of reviewing one's own output.

---

**Q68.** Your CI code review pipeline already splits large pull requests into per-file local passes plus a cross-file integration pass, and runs them in an independent Claude instance separate from code generation. Engineering leads still have limited bandwidth to inspect every finding manually and want high-precision findings posted directly as inline PR comments while borderline findings route to a secondary triage queue.

How should you add calibrated review routing to this pipeline?

A) Run a verification pass where the model self-reports confidence alongside each finding, then calibrate the routing threshold against labeled review outcomes to direct borderline findings to triage.
B) Remove the cross-file integration pass so only single-file findings are generated, assuming local bugs are always higher confidence than cross-file issues.
C) Ask the original code-generation session to score its own pull request findings from 1 to 10, because it remembers the design intent behind every function.
D) Drop all findings from the second half of every pull request diff, since attention dilution makes later findings too noisy for automated inline PR comments.

**Correct Answer: A**
Running a dedicated verification pass that pairs each finding with a confidence rating—and calibrating the routing cut-off against labeled outcomes—enables principled review routing so high-signal comments go inline while uncertain ones go to triage. Option B sacrifices cross-file bug detection. Option C reintroduces self-review bias from the generating session. Option D discards real bugs arbitrarily instead of calibrating review routing.

---

**Q127.** Your CI review pipeline asks Claude to analyze a 40-file pull request in a single structured-output API call returning a JSON array of detailed findings. On large PRs, the response repeatedly stops mid-object with `stop_reason: "max_tokens"`, breaking JSON parsing even after the team raised `max_tokens` to 16,384, while review quality on later files also degrades.

How should you resolve these structured output truncation failures?

A) Raise `max_tokens` further to the model's absolute maximum ceiling and instruct Claude in the prompt to compress every finding description to fewer than 10 words.
B) Switch from structured JSON output to streaming free-text markdown and write a custom parser that salvages completed bullet points whenever truncation occurs.
C) Enable `tool_choice: "any"` and wrap the truncated JSON response in a second repair API call that asks Claude to close the remaining brackets and invent missing fields.
D) Split the large review into smaller scoped API calls (such as per-file or per-module passes) and merge the resulting structured data objects programmatically.

**Correct Answer: D**
Structured output truncation (`stop_reason: "max_tokens"`) on large multi-file reviews or long document extractions should be resolved by splitting the workload into smaller, focused API calls (e.g., per-file or per-section passes plus an integration pass) and merging the resulting structured outputs programmatically. This prevents output truncation *and* improves review thoroughness by avoiding attention dilution. Option A pushes `max_tokens` past practical limits and degrades finding detail. Options B and C discard schema guarantees or patch corrupted partial output.

---

## Domain 5: Context Management & Reliability

### Task 5.1: Manage conversation context to preserve critical information across long interactions

**Q69.** A customer support agent is handling a complex billing dispute that spans 20+ turns. A customer mentioned early in the conversation that they were charged $847.50 on March 3rd for a service they cancelled on February 28th. Midway through the conversation, the agent references the charge as "the overcharge from last month" without the specific amount. The customer disputes the agent's understanding of the case. What context management technique would prevent this?

A) Instruct the agent to re-read the full conversation history before each response.
B) Extract key transactional facts (amounts, dates, order IDs, statuses) into a persistent "case facts" block prepended to every subsequent prompt.
C) Route long billing disputes to a model tier with a larger context window and disable automatic history pruning so all 20+ raw turns remain verbatim in the message array.
D) Run `/compact` at regular turn intervals to condense older dialogue turns into a concise narrative summary while keeping the overall token budget bounded.

**Correct Answer: B**
Extracting precise transactional facts into a persistent "case facts" block ensures that specific numerical values, dates, and customer-stated details are explicitly available in every prompt turn rather than buried in growing conversation history. Progressive summarization risks condensing these details into vague references like "overcharge from last month." Option D's compaction is useful for context length management but can lose precision on transactional facts. Option C does not prevent progressive summarization and is not a reliable solution. Option A is not practical for long conversations and still does not prevent facts from being lost as context grows.

---

**Q70.** A multi-agent research pipeline aggregates findings from six subagents, each returning 800-1,200 tokens of raw tool output and reasoning. The synthesis agent receives all results in a single large message. The final report consistently omits or contradicts findings that appeared in the middle sections of the aggregated input. What is the most likely cause and the most effective mitigation?

A) The "lost in the middle" effect degrades attention to middle input sections; mitigate by placing key findings summaries up front and using explicit section headers.
B) The combined 6-subagent payload exceeds effective context capacity; pass middle subagent outputs through an intermediate summarization agent to shrink token volume before final synthesis.
C) Subagent outputs contain overlapping and contradictory claims; insert a deterministic deduplication and conflict-resolution pass before sending the combined payload to synthesis.
D) The synthesis agent is hitting its output token limit; increase `max_tokens` to allow a longer response.

**Correct Answer: A**
The "lost in the middle" effect is a well-documented limitation where models attend less reliably to content in the middle of long inputs. Placing key findings at the beginning and using explicit section headers to organize the aggregated input significantly mitigates this effect. Option C addresses data consistency but not the positional attention problem. Option D addresses output length, not input attention. Option B adds pipeline complexity and may help with context length, but does not address the positional attention issue on its own.

---

**Q113.** Your customer support agent runs long multi-issue sessions where each `lookup_order` call returns a 45-field JSON payload (even though returns only need 5 fields), 22 MCP tool definitions are attached to every API request, and retrieved knowledge-base articles accumulate across turns. Sessions are hitting token budgets rapidly and latency is climbing.

Which combination of context-window optimizations directly addresses all three sources of bloat?

A) Raise `max_tokens` on every API call so the model receives additional context budget for tool definitions, full 45-field order payloads, and older turns.
B) Replace the entire conversation history after every 3 turns with a single free-text narrative summary so no raw fields or prior messages remain in the prompt.
C) Trim order payloads to 5 fields, prune unused tool schemas, and apply a sliding window over older history while pinning extracted case facts.
D) Move all 22 tool definitions from the API `tools` array into `CLAUDE.md` so they are excluded from input token counting on subsequent turns.

**Correct Answer: C**
Context budgets are consumed by tool definitions, verbose tool results, retrieved chunks, and growing turn history. Trimming `lookup_order` outputs to the 5 needed fields, scoping tool definitions down to role-relevant schemas, and applying a sliding window over older history/retrieved results—while preserving extracted transactional facts in a pinned block—targets every bloat source without losing critical precision. Option A only changes output token cap. Option B destroys exact amounts/IDs via progressive summarization. Option D still consumes input tokens and breaks native tool calling.

---

**Q114.** In your multi-agent research system, upstream document-analysis subagents currently return 3,000-token narrative essays containing their full chain-of-thought reasoning and raw source quotes. When six subagents finish, the downstream synthesis agent runs out of context headroom and drops important nuances.

What structural change to upstream subagent outputs best preserves synthesis quality within a tight context budget?

A) Return compact structured outputs (key facts, source citations, dates, methodology, relevance scores) instead of verbose essays and raw reasoning chains.
B) Instruct the synthesis agent to ignore every second subagent output whenever combined inputs exceed 10,000 tokens so it stays comfortably inside its token budget.
C) Keep the 3,000-token narrative essays unchanged and increase the synthesis agent's `temperature` parameter so it generates more concise final summaries.
D) Have upstream subagents omit all source URLs, dates, and methodological notes from their outputs so the entire context budget goes strictly to claim text.

**Correct Answer: A**
When downstream agents face context constraints, upstream subagents should return dense, structured data—key facts, citations, dates, methodological context, and relevance scores—stripping verbose narrative filler and intermediate reasoning chains without sacrificing provenance. Option B drops half the research. Option C does not reduce input tokens. Option D destroys provenance and temporal context.

---

**Q128.** Your customer support agent handles 30-turn billing disputes involving multiple order lookups, policy excerpts, and partial refund calculations. Simply summarizing the entire conversation every 10 turns drops exact invoice numbers and timestamps, while keeping every raw turn and verbose tool payload causes latency spikes and context degradation.

Which context management architecture best maintains response quality within practical token limits?

A) Replace all conversation history after turn 5 with a single rolling prose paragraph rewritten by Claude on every turn, dropping prior tool results immediately.
B) Combine a sliding window over recent turns, targeted summarization of older turns, a persistent structured state object for exact facts, and selective retention of key tool fields.
C) Keep the entire raw transcript and full 40-field MCP JSON payloads verbatim across all 30 turns, increasing `max_tokens` whenever prompt tokens exceed 50% capacity.
D) Drop the oldest half of the message array strictly by token count once the window fills, relying on the agent to re-call backend lookup tools whenever it forgets an invoice ID.

**Correct Answer: B**
Effective long-conversation context optimization blends four complementary strategies: (1) **sliding windows** keeping recent turns verbatim, (2) **summarization** compressing older conversational flow, (3) **structured state objects** (e.g., `case_facts`) pinning exact amounts, IDs, dates, and statuses outside summarized prose, and (4) **selective retention** trimming verbose tool payloads down to only the fields needed downstream. Option A loses exact transactional values. Option C confuses `max_tokens` with input capacity and suffers bloat. Option D causes redundant tool calls and dropped user constraints.

---

### Task 5.2: Design effective escalation and ambiguity resolution patterns

**Q3.** Your agent achieves 55% first-contact resolution, well below the 80% target. Logs show it escalates straightforward cases while attempting to autonomously handle complex situations requiring policy exceptions. What's the most effective way to improve escalation calibration?

A) Have the agent self-report a confidence score (1-10) before each response and automatically route requests to humans when confidence falls below a threshold.
B) Implement sentiment analysis to detect customer frustration levels and automatically escalate when negative sentiment exceeds a threshold.
C) Add explicit escalation criteria to your system prompt with few-shot examples demonstrating when to escalate versus resolve autonomously.
D) Deploy a separate classifier model trained on historical tickets to predict which requests need escalation before the main agent begins processing.

**Correct Answer: C**
Adding explicit escalation criteria with few-shot examples directly addresses the root cause: unclear decision boundaries. Option A fails because LLM self-reported confidence is poorly calibrated. Option D is over-engineered. Option B solves a different problem entirely.

---

**Q71.** A customer opens a support chat saying "I'd like to speak to a human please. I've been dealing with this billing issue for three weeks and I'm frustrated." The agent has already identified this as a standard billing adjustment that it can resolve in 2 steps using its available tools. Your agent responds by saying "I can help with that right away, let me pull up your account." and proceeds to investigate. The customer repeats their request for a human. What is wrong with this behavior and what should be corrected?

A) The agent should apologize for the wait, then proceed with automated resolution since the case is within its capability.
B) The agent should honor an explicit customer request for a human agent immediately on first request, without attempting investigation first.
C) The agent should detect negative sentiment and escalate once the frustration score exceeds a defined threshold.
D) The agent should complete its investigation, present the proposed solution, and escalate only if the customer still insists afterward.

**Correct Answer: B**
When a customer explicitly requests a human agent, that request must be honored immediately regardless of whether the agent believes it can resolve the issue. Proceeding with investigation after a clear escalation request violates the design principle documented in Task 5.2. Option C introduces sentiment scoring as a proxy, but the customer has already expressed an explicit preference. Sentiment analysis is irrelevant here. Option D delays honoring the request while investigation proceeds, which further frustrates the customer. Option A is the agent's current incorrect behavior: capability is not the deciding factor when a customer has made an explicit request.

---

**Q115.** A customer contacts your support agent saying "Please refund my order under Alex Chen." When the agent calls `get_customer(name="Alex Chen")`, the tool returns three distinct customer accounts in different cities.

How should the agent handle this ambiguous tool result?

A) Select the customer account with the most recent order timestamp automatically, since recent purchases are statistically most likely to be the subject of a support inquiry.
B) Issue `lookup_order` across all three customer IDs and disclose all three order histories in chat so the customer can point out which record belongs to them.
C) Escalate immediately to a human support specialist because any multi-record database match indicates a backend data-integrity defect.
D) Ask the customer for an additional disambiguating identifier (such as email address, order number, or billing ZIP code) before proceeding with any account action.

**Correct Answer: D**
When a lookup returns multiple candidate customer matches, the agent must ask for additional identifying information to disambiguate cleanly rather than guessing via heuristics. Option A risks acting on the wrong person's account. Option B leaks other customers' private order data. Option C unnecessarily escalates a routine clarification step.

---

**Q116.** Consider two customer support messages: (1) an annoyed customer says "This broken shipment is ridiculous—my mug arrived shattered, can you replace it?" (standard damage replacement within policy, no request for a human); and (2) a calm customer asks "Will you match a competitor's 25% promo code?" when your policy documents only cover price adjustments for your own site's sales and are silent on competitors.

How should the agent handle these two cases?

A) Escalate Case 1 immediately because negative sentiment indicates high risk, and autonomously deny Case 2 by inferring that unlisted discounts are always prohibited.
B) In Case 1, acknowledge frustration and offer the replacement directly; in Case 2, escalate because policy is silent on competitor matching.
C) Resolve both cases autonomously—issue the replacement in Case 1 and approve a one-time 25% goodwill credit in Case 2 to keep first-contact resolution above 80%.
D) Escalate both cases immediately to human specialists so neither emotional tone nor policy ambiguity can cause a customer complaint.

**Correct Answer: B**
Sentiment alone is a poor proxy for escalation: when a frustrated customer has NOT demanded a human and the issue is clearly within policy (Case 1), acknowledge their frustration and offer resolution, escalating only if they ask for a human. Conversely, when policy is silent or ambiguous (Case 2—competitor price matching), escalate rather than inventing policy. Options A, C, and D reverse or over-apply escalation rules.

---

### Task 5.3: Implement error propagation strategies across multi-agent systems

**Q72.** Your web search subagent encounters a timeout while fetching results for a competitor analysis. The engineering team implements a change so the subagent catches the timeout internally and returns an empty result set with `status: "success"` and `results: []`. The coordinator receives this and the synthesis agent produces a report that is missing the competitive section entirely, with no indication anything went wrong. What is the problem with this approach?

A) The synthesis agent should inspect each incoming section for missing competitive data and directly invoke the web search subagent to backfill empty sections before generating the report.
B) The coordinator should inspect every empty `results` array and retry the subagent before advancing to synthesis, treating zero results as a transient search miss.
C) The timeout threshold should be increased so that the subagent does not time out before returning real results.
D) Returning an empty success payload masks the failure, blocking coordinator recovery and letting incomplete output appear complete.

**Correct Answer: D**
Silently suppressing errors by returning empty results as success is an explicitly documented anti-pattern. It removes the coordinator's ability to recover, retry, or annotate output with coverage gaps. Option A incorrectly shifts the recovery responsibility to the synthesis agent, which lacks the tools and context to re-run searches. Option B adds coordinator-level validation as a safeguard, but it does not address the root cause: the subagent is misrepresenting failure as success. Option C addresses the symptom (timeout threshold) rather than the error propagation design flaw.

---

**Q117.** During a multi-agent research run covering four market segments, three subagents return rich verified findings, while the fourth subagent (covering Latin America) exhausts local retries against an unavailable regional regulatory database and propagates structured error context to the coordinator. The report deadline is in ten minutes.

How should the coordinator and synthesis agent deliver the final report?

A) Synthesize verified segments and include explicit coverage annotations flagging the Latin America gap from the unavailable source.
B) Abort the entire research pipeline and return a fatal error so no partial report is ever shown to stakeholders.
C) Instruct the synthesis agent to draft the Latin America section from its pretraining knowledge without noting the database outage so all four sections look balanced.
D) Omit the Latin America heading completely from the table of contents and final report so readers are not distracted by a missing region.

**Correct Answer: A**
When partial failures cannot be resolved locally, graceful degradation with explicit coverage annotations gives readers both the verified value from successful branches and transparent visibility into exactly which topic areas have gaps due to unavailable sources. Option B discards 75% of completed research unnecessarily. Options C and D mislead readers by fabricating data or hiding the gap.

---

### Task 5.4: Manage context effectively in large codebase exploration

**Q73.** An agent is performing a deep exploration of a 200,000-line legacy codebase to understand its payment processing flow. After approximately 90 minutes and dozens of file reads, the agent begins referencing "standard patterns in payment systems" rather than the specific classes and flows it found earlier, and its answers become inconsistent with findings from the first hour. What is the most likely cause and the best mitigation strategy?

A) Full-file `Read` calls rapidly saturate the session's token budget with irrelevant boilerplate; switch exploration exclusively to targeted `Grep` regex queries to minimize context growth.
B) A 200,000-line codebase exceeds single-agent exploration capacity; partition the repository into independent subsystems and dispatch parallel subagents to map each payment module concurrently.
C) The agent has reached a rate limit; the fix is to add delays between tool calls to stay within limits.
D) Context degradation: early findings lose out to general priors and position-attention effects in long sessions; maintain a scratchpad file of key findings throughout exploration.

**Correct Answer: D**
Context degradation in extended sessions is a known pattern: models start giving inconsistent answers and referencing general knowledge rather than specific findings discovered earlier. Having the agent maintain a scratchpad file that records key findings creates a persistent, explicit record that can be referenced and included in subsequent prompts, preventing specific details from being lost to context pressure. Option C misidentifies the cause as a rate limit. Option B adds parallelism but does not address the single-session degradation problem. Option A changes tooling but does not address context growth or degradation.

---

**Q74.** You are running a multi-phase codebase investigation using the Claude Agent SDK. After 45 minutes of exploration (reading files, tracing call chains, building a dependency map) you move into the second phase: identifying security vulnerabilities in the authentication module. You notice the agent is now describing the authentication module as "using standard JWT patterns" when earlier in the session it had found a custom token signing implementation. What technique would most effectively preserve key findings across these phase boundaries?

A) Terminate the SDK session at each phase boundary and initialize a fresh session seeded with a manually written recap of the architecture and custom auth components discovered so far.
B) Increase the `max_tokens` parameter so the model can hold more context without compressing earlier findings.
C) Invoke `/compact` at each phase transition to compress earlier tool outputs and free context headroom so the agent can re-read authentication files cleanly in phase two.
D) Record key findings in a scratchpad file after each phase and read it at the start of the next phase rather than relying on conversation history.

**Correct Answer: D**
Scratchpad files are the recommended technique for persisting key findings across context boundaries when context degradation becomes apparent. The agent can write structured notes during exploration and read them back at phase boundaries, ensuring critical findings, like the custom token signing implementation, are not lost to context compression. Option C uses `/compact` to free up space, but this compresses conversation history and may lose the specific finding about the custom token signing. Option A is a valid but costly approach: restarting sessions loses the accumulated understanding and requires manual intervention. Option B is incorrect because `max_tokens` controls output length, not context window size, and would not prevent the degradation.

---

**Q118.** Your developer-productivity multi-agent pipeline runs a 2-hour architecture audit across 12 microservices using a coordinator and four specialized subagents. Halfway through the audit, the host process crashes unexpectedly. Currently, restarting forces the entire 2-hour exploration to run from scratch, repeating hundreds of tool calls.

What state-persistence architecture enables clean crash recovery across subagents?

A) Rely exclusively on Claude Code's `--resume` flag on the coordinator, because `--resume` automatically reconstructs and replays every crashed subagent's live in-memory state.
B) Have each subagent export structured state to known paths tracked in a manifest that the coordinator loads and injects on resume.
C) Enable `context: fork` on every subagent so crashed processes remain snapshotted in Anthropic's server-side memory for 24 hours.
D) Store only the final report draft on disk and restart all four subagents from turn 1 whenever any single microservice audit is interrupted.

**Correct Answer: B**
Structured state persistence for crash recovery works by having each agent export structured state to a known path tracked in a manifest; on resume, the coordinator reads the manifest, sees which work completed, and injects persisted findings into subagent prompts so completed phases are not repeated. Options A and C describe nonexistent recovery magic. Option D wastes all intermediate progress.

---

### Task 5.5: Design human review workflows and confidence calibration

**Q75.** A structured data extraction system for insurance claims achieves 97% overall accuracy on a validation set. The team proposes automating the full workflow without human review. A colleague argues this aggregate metric masks important risks. What is the most important concern?

A) Human review should always be retained regardless of accuracy metrics because automation of insurance decisions creates regulatory risk.
B) Even at 97% overall accuracy, the remaining 3% error rate represents thousands of misprocessed claims in production, exposing the insurer to direct financial and legal liability if left unchecked.
C) Aggregate accuracy can hide weak performance on specific document types or fields (e.g., 85% on a particular claim type); stratified analysis is needed before automating.
D) Static validation sets often diverge from live production traffic distributions and seasonal claim spikes, meaning the headline 97% benchmark cannot guarantee equivalent accuracy after launch.

**Correct Answer: C**
The core risk is that aggregate metrics can hide poor performance on specific segments. A document type with 85% accuracy on a critical field like `claim_amount` would be masked by strong performance across other document types. Before automating, accuracy should be validated by document type and field segment to confirm consistent performance across all dimensions. Option B is a valid concern but describes the error rate, not the masking risk. Option D raises a data quality concern but is not the most important concern about the specific 97% figure. Option A makes a policy argument that does not engage with the analytical gap identified.

---

**Q76.** An extraction pipeline achieves high accuracy on average but the team wants to implement confidence-based routing: high-confidence extractions proceed automatically while low-confidence ones go to human review. A developer proposes using the model's stated confidence scores directly as the routing threshold. What is the critical flaw in this approach?

A) Confidence scores add tokens to every response, increasing API costs unnecessarily.
B) Raw confidence scores are unreliable predictors of correctness until calibrated against a labeled validation set to map score thresholds to actual accuracy.
C) Self-reported confidence scores apply only to single-entity extractions; multi-field insurance or invoice documents lack a single score and require separate field-level classifiers.
D) Splitting extractions across automated and human-review branches introduces dual validation paths, schema drift risks, and operational maintenance overhead compared to one uniform workflow.

**Correct Answer: B**
A model's raw confidence scores need calibration: without comparing stated confidence against actual correctness on a labeled validation set, there is no reliable mapping between a score of "0.85" and an acceptable error rate. Calibrating the threshold ensures that the routing cut-off corresponds to a known accuracy level. Option A is a minor operational concern, not a critical flaw. Option C is incorrect; confidence scores can be applied at the field level for multi-field documents. Option D is an engineering tradeoff, not a flaw in the confidence approach itself.

---

**Q119.** After validating accuracy by document type and field segment and calibrating field-level confidence thresholds on a labeled dataset, your extraction pipeline now auto-approves 88% of invoices (high confidence) and routes 12% (low confidence or ambiguous source text) to human reviewers. Six months later, a major supplier changes its invoice layout and begins triggering subtle mis-extractions that the model still rates at 0.94 confidence.

What practice reliably detects this silent accuracy drift in auto-approved extractions?

A) Raise the auto-approval threshold arbitrarily from 0.85 to 0.99 across all document types without auditing high-confidence outputs.
B) Review only low-confidence extractions indefinitely, assuming calibrated thresholds guarantee zero drift on high-confidence items over time.
C) Ask Claude during each extraction to emit a second `layout_changed` boolean so the model self-detects unfamiliar supplier templates reliably.
D) Run ongoing stratified random sampling of high-confidence extractions across segments to measure real error rates and catch novel drift.

**Correct Answer: D**
Even after calibrating thresholds, production distributions drift (e.g., new supplier layouts causing overconfident errors). Stratified random sampling of high-confidence extractions provides ongoing error-rate measurement across segments and surfaces novel error patterns before they silently corrupt downstream data. Option A wastes reviewer capacity without measuring segment errors. Option B stays blind to high-confidence failures. Option C relies on uncalibrated self-reporting.

---

### Task 5.6: Preserve information provenance and handle uncertainty in multi-source synthesis

**Q77.** A research synthesis agent is combining findings from five subagents that searched different sources. The final report states that "AI adoption in healthcare reached 45% in 2024" but does not cite which source this came from. A reviewer cannot verify the claim because the subagents' individual outputs were not preserved. What structural change to the pipeline would prevent this provenance loss?

A) Require subagents to emit structured claim-source mappings (claim, URL, document, excerpt) and instruct synthesis to preserve and merge them instead of summarizing them away.
B) Require the synthesis agent to add a generic "Sources consulted" section at the end of the report listing all sources accessed.
C) Insert a post-synthesis verification pass where an independent fact-checking agent cross-references every numeric claim in the finished draft against the archived subagent transcripts.
D) Persist all raw subagent tool outputs and intermediate search transcripts to an external audit log indexed by run ID so reviewers can manually look up unverified statistics later.

**Correct Answer: A**
The root cause of provenance loss is that summarization steps compress findings without preserving claim-to-source mappings. Requiring subagents to output structured mappings and instructing the synthesis agent to preserve and merge them ensures that each claim in the final report carries its source attribution through the pipeline. Option B produces a list of sources consulted but does not link individual claims to specific sources. Option D stores raw data as a fallback but does not integrate provenance into the report itself. Option C adds a verification step after the fact but does not prevent the structural provenance loss.

---

**Q120.** In your multi-agent research system, two credible industry reports state different market-size figures ($42B vs $58B) because one measured 2023 global revenue while the other projected 2025 revenue using a broader methodology. Meanwhile, the synthesis agent currently flattens financial metrics, breaking news, and technical findings into one uniform prose essay and silently picks $58B as the single "true" number.

How should the pipeline handle conflicting credible sources, temporal data, and multi-format synthesis?

A) Instruct the synthesis agent to average conflicting statistics ($50B) whenever credible sources disagree, and keep uniform prose formatting so executive reports read consistently.
B) Have the document-analysis subagent discard the older 2023 figure before passing findings to the coordinator so downstream synthesis never encounters conflicting numbers.
C) Require dates and methodology in outputs, annotate conflicting credible figures with attribution, and format each data type naturally (tables, prose, lists).
D) Route every report containing two differing statistics directly to a human editor before synthesis runs, refusing to generate any draft until a human picks one canonical figure.

**Correct Answer: C**
Preserving provenance and handling uncertainty requires three practices: (1) capture publication/collection dates so temporal differences aren't misread as contradictions, (2) preserve and annotate conflicting credible figures with source attribution and methodological context (separating well-established from contested findings rather than picking one arbitrarily), and (3) render each content type in its natural format—financial figures in tables, news as prose, technical findings as structured lists. Options A and B distort or discard valid evidence. Option D blocks synthesis unnecessarily when transparent conflict annotation solves the issue.

---

## Answer Key

| Q | Answer | | Q | Answer | | Q | Answer | | Q | Answer |
|---|--------|-|---|--------|-|---|--------|-|---|--------|
| 1 | D | | 33 | D | | 65 | D | | 97 | A |
| 2 | C | | 34 | C | | 66 | C | | 98 | C |
| 3 | C | | 35 | B | | 67 | A | | 99 | B |
| 4 | A | | 36 | A | | 68 | A | | 100 | D |
| 5 | C | | 37 | A | | 69 | B | | 101 | A |
| 6 | B | | 38 | D | | 70 | A | | 102 | C |
| 7 | B | | 39 | A | | 71 | B | | 103 | B |
| 8 | B | | 40 | B | | 72 | D | | 104 | D |
| 9 | D | | 41 | C | | 73 | D | | 105 | C |
| 10 | A | | 42 | B | | 74 | D | | 106 | A |
| 11 | D | | 43 | C | | 75 | C | | 107 | D |
| 12 | B | | 44 | A | | 76 | B | | 108 | B |
| 13 | A | | 45 | B | | 77 | A | | 109 | A |
| 14 | A | | 46 | D | | 78 | B | | 110 | C |
| 15 | B | | 47 | C | | 79 | C | | 111 | D |
| 16 | D | | 48 | C | | 80 | A | | 112 | B |
| 17 | A | | 49 | A | | 81 | D | | 113 | C |
| 18 | C | | 50 | D | | 82 | B | | 114 | A |
| 19 | A | | 51 | D | | 83 | C | | 115 | D |
| 20 | C | | 52 | B | | 84 | A | | 116 | B |
| 21 | D | | 53 | D | | 85 | D | | 117 | A |
| 22 | C | | 54 | A | | 86 | A | | 118 | B |
| 23 | B | | 55 | A | | 87 | B | | 119 | D |
| 24 | D | | 56 | D | | 88 | C | | 120 | C |
| 25 | D | | 57 | B | | 89 | A | | 121 | B |
| 26 | C | | 58 | A | | 90 | C | | 122 | A |
| 27 | B | | 59 | C | | 91 | D | | 123 | C |
| 28 | A | | 60 | B | | 92 | B | | 124 | D |
| 29 | C | | 61 | C | | 93 | A | | 125 | A |
| 30 | B | | 62 | B | | 94 | C | | 126 | C |
| 31 | D | | 63 | D | | 95 | D | | 127 | D |
| 32 | C | | 64 | C | | 96 | B | | 128 | B |

---

*Practice exam bank aligned to the official Claude Certified Architect – Foundations (CCAR-F) Exam Guide (v1.2, December 2026) and current 2026 Anthropic API & Claude Code docs. 128 scenario-based questions across 5 domains, 30 task statements, and 6 official scenarios. Expanded from the 77-question MIT-licensed base by Olivier Legris. Not an official Anthropic product.*
