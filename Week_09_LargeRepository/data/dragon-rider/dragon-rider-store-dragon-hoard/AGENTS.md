# Instructions for `dragon-rider-store-dragon-hoard`

Persistence adapter module for the dragon hoard backend. Keep storage mappings, initialization/schema behavior, and error handling consistent with the shared DragonRider store contracts. Module artifact: `dragon-rider-store-dragon-hoard`.

## Module workflow
- Validate module changes with `mvn -pl dragon-rider-store-dragon-hoard -am test` from the repository root.
- Keep module-specific dependencies and behavior within this module; change shared APIs only when required by its contract.

## Local contents
- subdirectories: `src`; files: `pom.xml`
