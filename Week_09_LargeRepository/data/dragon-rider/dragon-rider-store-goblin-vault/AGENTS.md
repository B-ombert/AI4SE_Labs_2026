# Instructions for `dragon-rider-store-goblin-vault`

Persistence adapter module for the goblin vault backend. Keep storage mappings, initialization/schema behavior, and error handling consistent with the shared DragonRider store contracts. Module artifact: `dragon-rider-store-goblin-vault`.

## Module workflow
- Validate module changes with `mvn -pl dragon-rider-store-goblin-vault -am test` from the repository root.
- Keep module-specific dependencies and behavior within this module; change shared APIs only when required by its contract.

## Local contents
- subdirectories: `src`; files: `README.MD`, `pom.xml`
