Preserves the deployed device-guided configuration and source-selection behavior in the maintained integration.

- Limit device selection to compatible air-quality devices.
- Review detected sources when changing devices without losing the existing entry identity.
- Reset automatic profile selection when the index source changes.
- Validate each index scale using its own boundaries and advisories.
- Preserve user-selected device mappings when YAML is also configured.

Validation: all 50 tests pass, including Home Assistant configuration-flow tests; Ruff passes.
