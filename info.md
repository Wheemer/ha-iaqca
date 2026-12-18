# Canadian Air Quality Index

[![Marketplace Default](https://img.shields.io/badge/Marketplace-Default-41BDF5?style=for-the-badge&logo=home-assistant&logoColor=white&labelColor=555555)](https://www.home-assistant.io/integrations/marketplace/)

Combine your room's existing sensors into a **1-65 air-quality score** (higher is better) and a readable level: **Excellent, Good, Fair, Poor, or Inadequate**.

IAQCA uses Canadian residential guidance where available, with practical indicators for dashboards, ventilation automations, and indoor pollution events.

- Configure each room through **Settings > Devices & services > Add integration**.
- Choose **Canadian Air Quality Index**, name the room, and select its source sensors.
- Inspect source diagnostics to understand contributing readings and unavailable inputs.

> IAQCA is not an official Government of Canada index or a replacement for carbon monoxide and smoke alarms.

## Guides

- [Installation](https://github.com/Wheemer/ha-iaqca#installation)
- [Supported sensors and index profiles](https://github.com/Wheemer/ha-iaqca/blob/dev/docs/sources.md)
- [Configuration and migration](https://github.com/Wheemer/ha-iaqca/blob/dev/docs/configuration.md)
- [Scoring and Canadian guidance](https://github.com/Wheemer/ha-iaqca/blob/dev/docs/scoring.md)
- [Troubleshooting](https://github.com/Wheemer/ha-iaqca/blob/dev/docs/troubleshooting.md)

Based on [Limych/ha-iaquk](https://github.com/Limych/ha-iaquk), with upstream credit and the [MIT license](https://github.com/Wheemer/ha-iaqca/blob/dev/LICENSE) retained.
