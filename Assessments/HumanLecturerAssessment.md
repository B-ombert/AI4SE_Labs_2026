# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 2.5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: in PAR, you could have delimited negative statements "Never invent schema" as a separate section, e.g. Rules, making a modified PARR; similarly "Optimize for..." could have been Target or something similar - however, it is of course not necessary

## Task 2
- Awarded: 1b
- Commentary: model indentifier should be available in the responses

## Task 3
- Awarded: 0.5b
- Commentary: really could have been more detailed; but F1 is nice choice for retrieval - it balances precision and recall

## Task 4
- Awarded: 0b
- Commentary: nothing submitted

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: acceptance criteria are a great addition; great that you have several rounds of validating results, both with AI and deterministically (review, feedback, validate); the LLM invocation in 3 different nodes could have been wrapped in a function/class for less redundant code across the LLM agents
- Breakdown:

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

# Week 05 Designing
- Awarded: 3b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: rather simple, but I find the idea of pattern "LLM says weaknesses of one approach" -> "I request how does the other approach fix them" interesting; but it could have been taken further by forming full circle or even full matrix (try each possible "weakness of A" - "ask how B fixes it" couple); or you could have asked extra questions about each approach; I also recommend creating MD files rather than txt -> LLMs understand them well, humans can use "Open Preview" feature of VSC to read more easily

## Task 2
- Awarded: 1b
- Commentary: content of ADR is allright, and nice that least you re-iterated once; but document as ADR should really be something structured explicitly (rather than by implicit txt headings)

## Task 3
- Awarded: 2b
- Commentary: your report proves what the skill is supposed to help with - faster, relatively reproducible interactions and outputs, enabling to you to explain tasks more plainly; skill's MD could have been structured explicitly too; the ADR template can also be placed in a separate folder along with the skill; careful about 'few-shot' in the prompt - by stating architecture examples, you may bias the skill to use those example architectures more than it normally would; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on

# Week 06 Implementation
- Awarded: 4b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI git commands are the best option here

## Task 2
- Awarded: 1b
- Commentary: AST-based parsing with fallback to simpler chunking enforced by chunk overlap is exactly the kind of thing we wanted to see here 

## Task 3
- Awarded: 1.5b
- Commentary: lightweight embedding model is an adequate choice here - heavyweight code-oriented embedder would clutter your device beyond what this assignments deservers; it would however be better to see vector database in use, to earn the experience

## Task 4
- Awarded: 0.5b
- Commentary: cosine is the default for vector similarity, but works the best in most scenarios

## Task 5
- Awarded: 0.5b
- Commentary: the code does its job; pity that there is no report

## Bonus 1
- Awarded: 0b
- Commentary: nothing submitted

# Week 08 Dissecting
- Awarded: 5.75b out of 5b
- Commentary: task 8 - No conversation proving that the rule was applied; task 10 - Will you consider using IDE-based agents more after this course (or regardless of it)? It may save you the effort of copy-pasting (of course, if you have access to a deployment with varied models from different vendors)

## Task 1 - System prompt
- Awarded: 0.5b

## Task 2 - Slash command
- Awarded: 0.5b

## Task 3 - AGENTS.md
- Awarded: 0.5b

## Task 4 - Profile / mode
- Awarded: 0.5b

## Task 5 - Skill
- Awarded: 0.5b

## Task 6 - Subagents
- Awarded: 0.5b

## Task 7 - MCP tools
- Awarded: 0.5b

## Task 8 - Rules
- Awarded: 0.25b

## Task 9 - Stored configuration
- Awarded: 1b

## Task 10 - Bonus: typical LLM workflow
- Awarded: 1b
