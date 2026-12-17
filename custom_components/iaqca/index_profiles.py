"""Identify documented gas-index scales without inferring them from values."""

from math import isfinite

from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr, entity_registry as er

AUTO = "auto"
BOSCH_BSEC = "bosch_bsec"
SENSIRION_VOC = "sensirion_voc"
UBA_AQI = "uba_aqi"
INDEX_PROFILES = (AUTO, BOSCH_BSEC, SENSIRION_VOC, UBA_AQI)
INDEX_UNITS = (None, "", "IAQ", "AQI", "VOC Index", "VOC index")


def _uba_siblings(hass: HomeAssistant, entity_id: str) -> set[str]:
    """Recognize ESPHome's matching AQI, eCO2 ppm and TVOC ppb outputs."""
    registry = er.async_get(hass)
    entry = registry.async_get(entity_id)
    if entry is None or entry.platform != "esphome" or entry.device_id is None:
        return set()
    stem = entity_id.removesuffix("_air_quality_index").removesuffix("_aqi")
    if stem == entity_id:
        return set()
    expected = {
        f"{stem}_eco2": ("carbon_dioxide", "ppm"),
        f"{stem}_tvoc": ("volatile_organic_compounds_parts", "ppb"),
    }
    for sibling, (device_class, unit) in expected.items():
        other = registry.async_get(sibling)
        state = hass.states.get(sibling)
        if (
            other is None
            or other.platform != "esphome"
            or other.device_id != entry.device_id
            or state is None
            or state.attributes.get("device_class") != device_class
            or state.attributes.get("unit_of_measurement") != unit
        ):
            return set()
    return set(expected)


def detect_index_profile(hass: HomeAssistant, entity_id: str) -> str | None:
    """Use identity, device metadata and BSEC sibling outputs, never a value."""
    state = hass.states.get(entity_id)
    if state is None:
        return None
    unit = state.attributes.get("unit_of_measurement")
    if unit not in INDEX_UNITS:
        return None
    identity = f"{entity_id} {state.name}".lower().replace("_", " ")
    if (
        "accuracy" in identity
        or "calibration" in identity
        or state.attributes.get("scoring_profile")
    ):
        return None
    registry = er.async_get(hass)
    entry = registry.async_get(entity_id)
    device = (
        dr.async_get(hass).async_get(entry.device_id)
        if entry is not None and entry.device_id is not None
        else None
    )
    metadata = (
        f"{device.manufacturer or ''} {device.model or ''}".lower()
        if device is not None
        else ""
    )
    if (
        state.attributes.get("device_class") == "aqi"
        and unit in (None, "", "AQI")
        and ("ens160" in f"{identity} {metadata}" or _uba_siblings(hass, entity_id))
    ):
        return UBA_AQI
    siblings = []
    if device is not None:
        siblings = [
            f"{item.entity_id} {item.original_name or ''}".lower().replace("_", " ")
            for item in er.async_entries_for_device(registry, device.id)
        ]
    bsec_siblings = any("breath voc equivalent" in name for name in siblings) and any(
        "co2 equivalent" in name for name in siblings
    )
    bosch = ("iaq" in identity or unit == "IAQ") and (
        "bsec" in identity
        or "bosch" in identity
        or "bme68" in metadata
        or bsec_siblings
    )
    sensirion = ("voc index" in identity or unit in ("VOC Index", "VOC index")) and (
        "sensirion" in identity
        or "sensirion" in metadata
        or any(model in metadata for model in ("sgp40", "sgp41", "sen5"))
    )
    if bosch == sensirion:
        return None
    return BOSCH_BSEC if bosch else SENSIRION_VOC


def index_points(value: float, profile: str) -> int:
    """Convert a known scale into IAQCA's five operational points."""
    if profile == UBA_AQI:
        return 6 - int(value)
    boundaries = {
        BOSCH_BSEC: (50, 100, 150, 200),
        SENSIRION_VOC: (50, 115, 180, 260),
    }[profile]
    return 5 - sum(value > boundary for boundary in boundaries)


def valid_index(value: float, profile: str) -> bool:
    """Reject invalid scale values rather than guessing or clipping them."""
    if not isfinite(value):
        return False
    if profile == UBA_AQI:
        return 1 <= value <= 5 and value == int(value)
    return (0 if profile == BOSCH_BSEC else 1) <= value <= 500


def index_advisory(value: float, profile: str) -> str:
    """Return the operational advisory for a valid profile reading."""
    good, acceptable, elevated = {
        BOSCH_BSEC: (100, 150, 200),
        SENSIRION_VOC: (50, 115, 180),
        UBA_AQI: (2, 3, 4),
    }[profile]
    if value <= good:
        return "good"
    if value <= acceptable:
        return "acceptable"
    return "elevated" if value <= elevated else "high"


def equivalent_context(
    hass: HomeAssistant, entity_id: str
) -> tuple[str, str | None] | None:
    """Identify a labelled estimate and its same-device native index, if known."""
    registry = er.async_get(hass)
    entry = registry.async_get(entity_id)
    state = hass.states.get(entity_id)
    identity = f"{entity_id} {state.name if state else ''} {entry.original_name if entry else ''}".lower()
    equivalent = (
        "equivalent" in identity or "eco2" in identity.replace("_", " ").split()
    )
    if entry is None or entry.device_id is None:
        return (entity_id, None) if equivalent else None
    native = sorted(
        item.entity_id
        for item in er.async_entries_for_device(registry, entry.device_id)
        if (
            (equivalent and detect_index_profile(hass, item.entity_id) == BOSCH_BSEC)
            or (
                detect_index_profile(hass, item.entity_id) == UBA_AQI
                and entity_id in _uba_siblings(hass, item.entity_id)
            )
        )
    )
    if not equivalent and not native:
        return None
    # Multiple different index outputs are ambiguous; retain proxy scoring.
    return (entry.device_id, native[0] if len(native) == 1 else None)
