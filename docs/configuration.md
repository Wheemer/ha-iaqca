# Configuration and Migration

[Back to the README](../README.md)

## Configure a Room

Use the Home Assistant integration UI:

1. Open **Settings > Devices & services**.
2. Select **Add integration**.
3. Search for **Canadian Air Quality Index**.
4. Give the room a name and select the sensor entities you want to use.

Each room creates these entities by default:

- <code>sensor.&lt;room&gt;_iaq_index</code>: 1-65, where higher is better.
- <code>sensor.&lt;room&gt;_iaq_level</code>: Excellent, Good, Fair, Poor, or Inadequate.

The index entity includes source values, source status, active issues, contributing source scores, and the active guidance profile as attributes.

## YAML Import and Migration

UI configuration is the recommended setup path. Existing YAML configuration using the <code>iaqca:</code> key is imported into config entries after Home Assistant starts.

The legacy <code>iaquk:</code> YAML key is also imported one-way for migration compatibility. It is deprecated; update it to <code>iaqca:</code> after confirming the imported room appears correctly.

~~~yaml
iaqca:
  kitchen:
    name: Kitchen
    sources:
      temperature: sensor.hood_air_temperature
      humidity: sensor.hood_air_humidity
      co2: sensor.hood_air_carbon_dioxide
      tvoc: sensor.hood_air_volatile_organic_compounds
      pm:
        - sensor.hood_air_pm2_5
~~~
