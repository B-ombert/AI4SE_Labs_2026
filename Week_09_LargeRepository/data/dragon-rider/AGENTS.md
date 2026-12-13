# Instructions for `.`

DragonRider is a multi-module Maven project for Java feature toggles. The reactor uses Java 8 source/target and includes a shared core plus framework, web, strategy, CLI, management, test-support, and persistence modules.

## Build and verification
- Build and test the reactor with `mvn test`; for a focused module run `mvn -pl <module> -am test` from this directory.
- Keep Java source and target compatibility at Java 8 unless the task explicitly changes the supported baseline.
- Add or update tests alongside behavior changes, and use the existing Maven/JUnit conventions.
- Keep public core contracts stable and coordinate changes across dependent integration modules.

## Local contents
- subdirectories: `dragon-rider-citadel-watch`, `dragon-rider-core`, `dragon-rider-herald-hall`, `dragon-rider-rune-ward`, `dragon-rider-security-spring`, `dragon-rider-store-council-seal`, and 25 more; files: `.java-version`, `pom.xml`
