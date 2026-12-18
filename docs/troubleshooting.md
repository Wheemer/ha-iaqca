# Troubleshooting and Manual Installation

[Back to the README](../README.md)

## Before Reporting a Problem

- Check that the selected source entities have valid, current readings.
- Inspect the index entity's attributes for unavailable sources, invalid units, converted values, and active source issues.
- Check the configured index scale against the device documentation; see [index profiles](sources.md#air-quality-index-sources).
- Include the integration version, Home Assistant version, relevant logs, and diagnostics in an [issue](https://github.com/Wheemer/ha-iaqca/issues). Remove personal information before posting.

## Debug Logging

Enable integration debug logging:

~~~yaml
logger:
  logs:
    custom_components.iaqca: debug
~~~

Then restart Home Assistant and review **Settings > System > Logs**. The index attributes identify unavailable sources, invalid units, converted values, and active source issues.

## Manual Installation

1. Copy the repository's `custom_components/iaqca` folder to `<config>/custom_components/iaqca`.
2. Restart Home Assistant.
3. Follow [room configuration](configuration.md#configure-a-room).
