"""Shared helpers for retention_cleaner tests."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr

from custom_components.retention_cleaner.const import DOMAIN


def get_integration_device(
    hass: HomeAssistant, entry: ConfigEntry
) -> dr.DeviceEntry | None:
    """Return the device a config entry created, found by its identifier.

    DeviceRegistry.async_get_device(identifiers=...) is deprecated since
    HA 2026.12, and its replacement async_get_device_by_identifier does not
    exist in older versions, so filter the entry's devices instead.
    """
    identifier = (DOMAIN, entry.entry_id)
    devices = dr.async_entries_for_config_entry(dr.async_get(hass), entry.entry_id)
    return next((d for d in devices if identifier in d.identifiers), None)
