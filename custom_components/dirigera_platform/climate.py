import logging

from homeassistant import config_entries, core

from .const import DOMAIN, PLATFORM, DISCOVERY_COORDINATOR
from .base_classes import ikea_thermostat_climate

logger = logging.getLogger("custom_components.dirigera_platform")

async def async_setup_entry(
    hass: core.HomeAssistant,
    config_entry: config_entries.ConfigEntry,
    async_add_entities,
):
    logger.debug("CLIMATE Starting async_setup_entry")
    devices = hass.data[DOMAIN][PLATFORM].thermostats

    async_add_entities([ikea_thermostat_climate(x) for x in devices])

    # Register callback and known devices with discovery coordinator
    discovery = hass.data[DOMAIN].get(DISCOVERY_COORDINATOR)
    if discovery:
        discovery.register_platform_callback("climate", async_add_entities)
        for thermostat in devices:
            discovery.register_known_device(thermostat._json_data.id)
        logger.debug(f"Registered {len(devices)} thermostats with discovery coordinator")
