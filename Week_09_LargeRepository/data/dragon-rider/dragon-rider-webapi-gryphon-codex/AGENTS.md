# Instructions for `dragon-rider-webapi-gryphon-codex`

Gryphon Codex/Jersey web API integration. Preserve endpoint, filtering, serialization, and security contracts. Module artifact: `dragon-rider-webapi-gryphon-codex`.

## Module workflow
- Validate module changes with `mvn -pl dragon-rider-webapi-gryphon-codex -am test` from the repository root.
- Keep module-specific dependencies and behavior within this module; change shared APIs only when required by its contract.

## Local contents
- subdirectories: `src`; files: `pom.xml`
