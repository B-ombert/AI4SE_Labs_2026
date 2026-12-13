# Instructions for `dragon-rider-core`

Shared feature-toggle domain, public APIs, and store/strategy contracts. Preserve compatibility for the other modules that depend on these interfaces. Module artifact: `dragon-rider-core`.

## Module workflow
- Validate module changes with `mvn -pl dragon-rider-core -am test` from the repository root.
- Keep module-specific dependencies and behavior within this module; change shared APIs only when required by its contract.

## Local contents
- subdirectories: `src`; files: `.gitignore`, `pom.xml`
