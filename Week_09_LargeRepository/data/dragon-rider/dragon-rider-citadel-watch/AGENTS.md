# Instructions for `dragon-rider-citadel-watch`

JMX management integration. Keep exposed management operations and attributes aligned with the core feature state. Module artifact: `dragon-rider-citadel-watch`.

## Module workflow
- Validate module changes with `mvn -pl dragon-rider-citadel-watch -am test` from the repository root.
- Keep module-specific dependencies and behavior within this module; change shared APIs only when required by its contract.

## Local contents
- subdirectories: `src`; files: `README.md`, `pom.xml`
