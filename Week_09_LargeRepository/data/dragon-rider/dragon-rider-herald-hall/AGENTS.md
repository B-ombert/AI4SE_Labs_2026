# Instructions for `dragon-rider-herald-hall`

Command-line/SSH interface for operating DragonRider. Preserve command behavior and its interaction with core APIs. Module artifact: `dragon-rider-herald-hall`.

## Module workflow
- Validate module changes with `mvn -pl dragon-rider-herald-hall -am test` from the repository root.
- Keep module-specific dependencies and behavior within this module; change shared APIs only when required by its contract.

## Local contents
- subdirectories: `src`; files: `README.md`, `pom.xml`
