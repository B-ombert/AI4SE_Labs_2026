# Instructions for `dragon-rider-strategy-oracle-brew`

Oracle Brew strategy integration. Preserve the strategy contract and its feature-evaluation semantics. Module artifact: `dragon-rider-strategy-oracle-brew`.

## Module workflow
- Validate module changes with `mvn -pl dragon-rider-strategy-oracle-brew -am test` from the repository root.
- Keep module-specific dependencies and behavior within this module; change shared APIs only when required by its contract.

## Local contents
- subdirectories: `src`; files: `pom.xml`
