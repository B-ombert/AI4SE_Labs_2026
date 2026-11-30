---
name: Python file metadata
description: Require metadata in newly created Python files.
applyTo: "**/*.py"
---

Whenever you create a new Python file, add a module-level comment at the
beginning of the file containing:
- The name of the coding agent that created the file.
- The model used to create it.

Use the actual agent and model if known. If the exact model is not available,
write "Model: not disclosed" instead of guessing.
