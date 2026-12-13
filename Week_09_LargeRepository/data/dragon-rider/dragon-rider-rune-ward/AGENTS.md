# Instructions for `dragon-rider-rune-ward`

Integration module for the Rune Ward framework. Preserve the framework-facing configuration and behavior established by its code and tests. Module artifact: `dragon-rider-rune-ward`.

## Module workflow
- Validate module changes with `mvn -pl dragon-rider-rune-ward -am test` from the repository root.
- Keep module-specific dependencies and behavior within this module; change shared APIs only when required by its contract.

## Local contents
- subdirectories: `src`; files: `.gitignore`, `pom.xml`
