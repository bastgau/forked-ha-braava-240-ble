"""Shared device-info helper for the Braava 240 BLE integration."""

from homeassistant.helpers.device_registry import CONNECTION_BLUETOOTH, DeviceInfo

from .const import DOMAIN


def device_info(
    address: str,
    sw_version: str | None = None,
    hw_version: str | None = None,
    serial_number: str | None = None,
) -> DeviceInfo:
    """Return a DeviceInfo for the Braava 240."""
    # Unset values are left out entirely: passing None would clear what the
    # device registry already holds. Passed to the constructor, which works
    # whether DeviceInfo is a dataclass or a TypedDict (before HA 2026.11).
    optional = {
        key: value
        for key, value in (
            ("sw_version", sw_version),
            ("hw_version", hw_version),
            ("serial_number", serial_number),
        )
        if value
    }
    return DeviceInfo(
        identifiers={(DOMAIN, address)},
        connections={(CONNECTION_BLUETOOTH, address)},
        name="Braava 240",
        manufacturer="iRobot",
        model="Braava 240",
        **optional,
    )
