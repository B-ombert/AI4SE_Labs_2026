# Instructions for `dragon-rider-web`

Web console and servlet integration. Keep Java web code, templates, static assets, and classpath resource paths consistent. Module artifact: `dragon-rider-web`.

## Module workflow
- Validate module changes with `mvn -pl dragon-rider-web -am test` from the repository root.
- Keep module-specific dependencies and behavior within this module; change shared APIs only when required by its contract.

## Local contents
- subdirectories: `src`; files: `pom.xml`
