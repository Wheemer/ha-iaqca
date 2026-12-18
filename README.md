<div align="center">

<img src="logo.png" alt="Canadian Air Quality Index logo" width="112">

# Canadian Air Quality Index

A clear view of your home's air quality, informed by Canadian residential guidance.

[![Marketplace Default](https://img.shields.io/badge/Marketplace-Default-41BDF5?style=for-the-badge&logo=home-assistant&logoColor=white&labelColor=555555)](https://www.home-assistant.io/integrations/marketplace/)
[![Home Assistant 2024.11+](https://img.shields.io/badge/HOME%20ASSISTANT-2024.11%2B-41BDF5?style=for-the-badge&logo=home-assistant&logoColor=white&labelColor=555555)](https://www.home-assistant.io/)
[![Latest release](https://img.shields.io/github/v/release/Wheemer/ha-iaqca?style=for-the-badge&logo=github&logoColor=white&label=RELEASE&labelColor=555555&color=22C55E)](https://github.com/Wheemer/ha-iaqca/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/Wheemer/ha-iaqca/total?style=for-the-badge&logo=github&logoColor=white&label=DOWNLOADS&labelColor=555555&color=8A2BE2)](https://github.com/Wheemer/ha-iaqca/releases)

[Install](#installation) · [Set up a room](#set-up-a-room) · [Documentation](#documentation) · [Get help](https://github.com/Wheemer/ha-iaqca/issues)

</div>

IAQCA brings your room's existing sensors together into one **air-quality score** and one **readable level**. Use them on dashboards, in ventilation automations, or to spot cooking and other indoor pollution events.

## At a Glance

| What you get | What it means |
| --- | --- |
| **Index: 1-65** | Higher is better. |
| **Readable level** | Excellent, Good, Fair, Poor, or Inadequate. |
| **One entry per room** | Choose the existing sensors you want to include. |
| **Source diagnostics** | See contributing readings, unavailable sources, and active issues. |

Supports temperature, humidity, CO2, CO, NO2, formaldehyde, radon, particulate matter, and compatible VOC/air-quality indices. See [supported sensors and units](docs/sources.md).

> **Scope:** This is a practical home IAQ score, not an official Government of Canada index or a replacement for certified safety equipment. Carbon monoxide alarms and smoke alarms remain essential.

## Installation

### Marketplace

[![Open this integration in the Home Assistant Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=Wheemer&repository=ha-iaqca&category=integration)

1. Open **Settings > Marketplace** in Home Assistant (2026.11 or later).
2. Search for **Canadian Air Quality Index** and install it.
3. Restart Home Assistant.

**Not listed?** Select **Add from link** in the Marketplace and enter `https://github.com/Wheemer/ha-iaqca`.

**Older Home Assistant versions:** Use the legacy community store's **Custom repositories** option with category **Integration**, then search for **Canadian Air Quality Index**.

Prefer to install the files yourself? See [manual installation](docs/troubleshooting.md#manual-installation).

## Set Up a Room

1. Open **Settings > Devices & services > Add integration**.
2. Search for **Canadian Air Quality Index**.
3. Name the room and select its source sensors.

Each room provides `sensor.<room>_iaq_index` and `sensor.<room>_iaq_level`. The index includes diagnostic attributes explaining the contributing sources.

Using Bosch BSEC or Sensirion VOC Index? Start with **Index scale: Automatic**. See [index profiles](docs/sources.md#air-quality-index-sources) if your device needs an explicit scale.

## Documentation

| Guide | Details |
| --- | --- |
| [Sensors and index profiles](docs/sources.md) | Supported units, Bosch/Sensirion mappings, and related gas estimates. |
| [Configuration and migration](docs/configuration.md) | Room setup, entity outputs, and legacy YAML imports. |
| [Scoring and Canadian guidance](docs/scoring.md) | What the score represents, guidance sources, and limitations. |
| [Troubleshooting](docs/troubleshooting.md) | Source diagnostics, debug logging, manual installation, and reporting issues. |
| [Contributing](CONTRIBUTING.md) | Development and contribution guidance. |

## Credits and License

A maintained fork of [Indoor Air Quality UK Index](https://github.com/Limych/ha-iaquk) by [Andrey Khrolenok (@Limych)](https://github.com/Limych). IAQCA retains the upstream architecture's foundation and [MIT license](LICENSE).
