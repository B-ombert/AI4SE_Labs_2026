# Instructions for `dragon-rider-test`

Shared test support for DragonRider modules. Keep fixtures and helpers reusable and avoid introducing production behavior here. Module artifact: `dragon-rider-test`.

## Module workflow
- Validate module changes with `mvn -pl dragon-rider-test -am test` from the repository root.
- Keep module-specific dependencies and behavior within this module; change shared APIs only when required by its contract.

## Local contents
- subdirectories: `src`; files: `.gitignore`, `pom.xml`
