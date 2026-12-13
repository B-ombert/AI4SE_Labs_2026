# Instructions for `dragon-rider-security-spring`

Spring Security integration. Preserve authentication/authorization behavior and its wiring with the feature-toggle APIs. Module artifact: `dragon-rider-security-spring`.

## Module workflow
- Validate module changes with `mvn -pl dragon-rider-security-spring -am test` from the repository root.
- Keep module-specific dependencies and behavior within this module; change shared APIs only when required by its contract.

## Local contents
- subdirectories: `src`; files: `pom.xml`
