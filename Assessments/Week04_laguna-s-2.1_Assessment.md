# Assessment by laguna-s-2.1

## Week 04 Requirements — Task 1
- Awarded: 4.97b out of 5b
- Commentary: A clean, well-structured LangGraph agentic network that refines a directory of mixed text/email documents into a single Markdown requirements specification. The design includes 3 distinct LLM-invoking nodes (extract, merge, review) backed by 3 different model identifiers, plus deterministic nodes for loading, feedback, validation, and rendering. A bounded feedback loop routes the validate step back to merge when the reviewer finds issues, and the output demonstrates traceability (source paths per requirement), unique IDs, deduplication, priority scale, a blacklist with reasons, and an explicit missing-requirements pass (REQ-046-050). All 5 ANS and all 9 OS requirements are met.

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

### Evidence for each met requirement

**ANS1** - `requirements_network.py:88` — `extraction_node` — invokes `ChatOpenAI` via `model.invoke(prompt)` at line 102 to extract atomic requirements per source document.
**ANS1** - `requirements_network.py:113` — `merge_node` — invokes `ChatOpenAI` via `model.invoke(prompt)` at line 125 to consolidate candidates and build the blacklist.
**ANS1** - `requirements_network.py:132` — `review_node` — invokes `ChatOpenAI` via `model.invoke(prompt)` at line 145 to perform a semantic completeness/conflict review; `llm()` at line 46 constructs each `ChatOpenAI` client.
**ANS2** - `requirements_network.py:152` — `deterministic_node` — pure-Python checks for required fields, valid priority labels, known source paths, and normalized exact duplicates (no LLM invocation).
**ANS2** - `requirements_network.py:53` — `read_documents` — deterministic recursive file discovery/read used by the `load` node (line 250); `feedback_node` (line 186) and `finish_node`/`render_markdown` (line 244) are likewise deterministic.
**ANS3** - `requirements_network.py:263` — `graph.add_conditional_edges("validate", should_repair, {"repair": "merge", "finish": "finish"})` — the review node evaluates merge output and, if issues are found, routes back to `merge` via the feedback step, bounded to `MAX_REPAIR_ROUNDS = 2` (line 31).
**ANS4** - `requirements_network.py:26-30` — `MODELS` dict uses three distinct identifiers from the assignment list: `gpt-5.6-luna` (extract), `gpt-6-luna` (merge), and `gpt-5.4-nano` (review).
**ANS5** - `requirements_network.py:21` — `from langgraph.graph import StateGraph, START, END`; lines 249-265 build and compile a `StateGraph` (`graph.compile()`), invoked at line 282.
**OS1** - `requirements_network.py:207` — `render_markdown` returns a single Markdown string written to one output file at line 285 (`output.write_text(result["final_markdown"], ...)`); `requirements.md` is the single structured spec.
**OS2** - `requirements_network.py:179` — `req["id"] = f"REQ-{len(clean)+1:03d}"` assigns deterministic unique sequential IDs, rendered at line 217 (`### {req.get('id',...')}:`); `requirements.md` contains REQ-001 through REQ-050, all unique.
**OS3** - `requirements_network.py:113-119` — the merge agent "consolidate[s] semantically duplicate or overlapping candidate requirements"; `requirements_network.py:174-178` — the deterministic node flags normalized exact duplicates.
**OS4** - `requirements_network.py:107` — extraction records `source_documents` (sorted union with the current doc source); line 119 — merge combines source lists; line 219 — render emits `- **Sources:**` per requirement; each `requirements.md` entry lists contributing file paths.
**OS5** - `requirements_network.py:95` — the extract prompt requires `name` and `description` fields; `requirements_network.py:217-220` — render writes the name as a heading and the description as a paragraph; `requirements.md` entries each have a short name and paragraph explanation.
**OS6** - `requirements_network.py:96` and `121` — prompts define the P1-P4 priority scale; `requirements_network.py:165` — deterministic validator enforces P1-P4; `requirements_network.py:211-214` — `render_markdown` emits a "## Priority scale" legend; every entry in `requirements.md` has a Priority field.
**OS7** - `requirements_network.py:113-114` — merge normalizes vocabulary; `requirements_network.py:132-136` — the review node explicitly looks for "terminology drift" and "contradictions"; `requirements_network.py:224-231` — the blacklist records conflicting/rejected candidates with reasons.
**OS8** - `requirements_network.py:135-144` — the review node compares requirements against all source documents (`SOURCES:`) and proposes `missing_requirements`; `requirements_network.py:191-192` — `feedback_node` injects missing requirements into the candidate set; `requirements.md` adds REQ-046 through REQ-050 from reviewer-identified gaps.
**OS9** - `requirements_network.py:119-120` — rejected/conflicting candidates are placed in `blacklist` with a reason; `requirements_network.py:193` — `feedback_node` extends the blacklist from review additions; `requirements_network.py:224-231` — render emits a "## Blacklist: discarded or rejected candidates" section; `requirements.md` lists BL-001 and BL-002 with reasons and sources.
