# Instructions for `dragon-rider-store-ember-ledger`

Persistence adapter module for the ember ledger backend. Keep storage mappings, initialization/schema behavior, and error handling consistent with the shared DragonRider store contracts. Module artifact: `dragon-rider-store-ember-ledger`.

## Module workflow
- Validate module changes with `mvn -pl dragon-rider-store-ember-ledger -am test` from the repository root.
- Keep module-specific dependencies and behavior within this module; change shared APIs only when required by its contract.

## Local contents
- subdirectories: `src`; files: `pom.xml`
