# Instructions for `dragon-rider-store-shaman-scroll-v3`

Persistence adapter module for the shaman scroll v3 backend. Keep storage mappings, initialization/schema behavior, and error handling consistent with the shared DragonRider store contracts. Module artifact: `dragon-rider-store-shaman-scroll-v3`.

## Module workflow
- Validate module changes with `mvn -pl dragon-rider-store-shaman-scroll-v3 -am test` from the repository root.
- Keep module-specific dependencies and behavior within this module; change shared APIs only when required by its contract.

## Local contents
- subdirectories: `src`; files: `.gitignore`, `pom.xml`
