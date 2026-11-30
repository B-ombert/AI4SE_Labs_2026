# AGENTS.md

## Scope

This directory contains the assignment descriptions for **Week 8: Dissecting**. It is a documentation and configuration exercise for inspecting and configuring a coding assistant; it does not contain an application, source-code project, package manifest, build system, or test suite.

## Overview

The assignments cover:

- system prompts and assistant configuration;
- slash commands;
- repository-level `AGENTS.md` support;
- profiles or modes;
- skills;
- subagents;
- MCP servers and tools;
- repository rules;
- stored assistant configuration;
- an optional personal LLM workflow report.

Work in this directory should produce the evidence described by the relevant `Task_*/*.md` file, rather than software implementation.

## Directory structure

- `readme.md`: introductory assignment context.
- `Task_1/` through `Task_9/`: numbered assignments and their existing evidence files.
- `Task_10_Bonus/`: optional bonus assignment.
- `Task_1/Task_1.png` and `Task_2/Task_2.png`: existing screenshots associated with Tasks 1 and 2.

Task folders contain Markdown assignment descriptions; retain their names and wording unless explicitly asked to edit them.

## Technologies and formats

The repository content uses **Markdown** for instructions and reports and PNG for screenshots. The tasks also refer to a coding assistant's own configuration concepts, which may vary by assistant:

- system prompt;
- slash command;
- `AGENTS.md`;
- profile or mode;
- skill;
- subagent;
- MCP server/tool;
- rule;
- configuration file.

Do not assume that every referenced feature is supported. The assignments explicitly allow a short fallback report when a coding assistant lacks a feature.

## General coding and editing conventions

- Prefer concise, factual Markdown.
- Use relative paths and existing task filenames when linking or naming evidence.
- Preserve assignment descriptions and existing files.
- Do not invent commands, tools, dependencies, screenshots, conversations, or configuration values.
- If an assistant feature is unavailable, state that accurately and submit the short alternative report described in the task.
- Keep required changes in assistant settings active through the end of the assignment.
- Redact API keys and other sensitive data from configuration files.

## Assignment-specific guidance

- **Tasks 1-4:** Evidence is a screenshot or short unsupported-feature report. Task 1 is a system-prompt edit, Task 2 is a slash-command creation, Task 3 is repository `AGENTS.md` creation, and Task 4 is a profile/mode creation.
- **Task 5:** Place a newly created skill in the directory structure required by the actual coding assistant (for example a repository-local `.kilo/` hierarchy). Look up and follow that assistant's documented layout.
- **Task 6:** Record the textual conversation proving that a subagent was used. Document limits or unsupported behavior if subagents are unavailable.
- **Task 7:** Create and submit the local MCP server/tool files and a record proving that the assistant invoked the tool successfully.
- **Task 8:** Place the rule in the repository location recognized by the assistant and include a conversation demonstrating that it was respected.
- **Task 9:** Submit the relevant assistant configuration file with all sensitive values redacted. It should correspond to the edits kept from Tasks 1-4 and 5-8.
- **Task 10 (bonus):** Produce a short workflow report and figure showing components, steps, and validation loops.

## Build, run, and test instructions

There is no build or test process for this directory. Do not add package managers, dependencies, source code, or test infrastructure unless a specific task explicitly requires it. Use the task's stated output format and verify that any requested screenshot, Markdown report, configuration file, skill, rule, MCP server, or conversation is present and legible.
