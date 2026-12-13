# Instructions for `dragon-rider-store-sorceress-chronicle`

Persistence adapter module for the sorceress chronicle backend. Keep storage mappings, initialization/schema behavior, and error handling consistent with the shared DragonRider store contracts. Module artifact: `dragon-rider-store-sorceress-chronicle`.

## Module workflow
- Validate module changes with `mvn -pl dragon-rider-store-sorceress-chronicle -am test` from the repository root.
- Keep module-specific dependencies and behavior within this module; change shared APIs only when required by its contract.

## Local contents
- subdirectories: `src`; files: `.toDelete`, `pom.xml`
