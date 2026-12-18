# Scoring and Canadian Guidance

[Back to the README](../README.md)

IAQCA combines the available source readings into a 1-65 score, where higher is better. The accompanying level makes that score easier to use on dashboards: Excellent, Good, Fair, Poor, or Inadequate.

This is an operational home-air-quality score, not an official Government of Canada index, health diagnosis, or regulatory compliance determination. Carbon monoxide alarms and smoke alarms remain essential.

## Simple Canadian Guidance Profile

IAQCA intentionally stays lightweight. It uses the configured sensor states directly and does not require an outdoor monitor, a separate database, or additional helper entities.

- Canadian residential guidance is applied where a direct contaminant guideline exists.
- PM2.5 and VOC readings remain useful operational signals for cooking, smoke, ventilation, and source events.
- The score is suitable for Home Assistant automations, but it is not a health diagnosis or regulatory compliance determination.

CO2, CO, NO2, formaldehyde, and radon use Canadian residential guidance. PM2.5, generic TVOC, VOC Index, temperature, and humidity remain practical live home signals for source detection, comfort, and ventilation.

For Bosch BSEC and Sensirion VOC Index mappings, see [Sensors and index profiles](sources.md#air-quality-index-sources).

## Guidance References

IAQCA's simple profile is informed by Health Canada's residential indoor-air guidance:

- [Residential Indoor Air Quality Guidelines](https://www.canada.ca/en/health-canada/services/air-quality/residential-indoor-air-quality-guidelines.html)
- [Improve indoor air quality in your home](https://www.canada.ca/en/health-canada/services/air-quality/improve-indoor-air-quality-in-your-home.html)
