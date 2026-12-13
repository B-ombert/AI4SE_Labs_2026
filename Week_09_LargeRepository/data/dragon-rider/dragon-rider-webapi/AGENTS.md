# Instructions for `dragon-rider-webapi`

Web API module. Preserve API contracts and coordinate changes with its concrete API integration modules. Module artifact: `dragon-rider-webapi`.

## Module workflow
- Validate module changes with `mvn -pl dragon-rider-webapi -am test` from the repository root.
- Keep module-specific dependencies and behavior within this module; change shared APIs only when required by its contract.

## Local contents
- subdirectories: `src`; files: `pom.xml`
