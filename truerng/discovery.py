"""Device discovery for TrueRNG hardware random number generators."""

import os
from serial.tools import list_ports

from .constants import (
    TRUERNG_V123_HWID,
    TRUERNG_PRO_V1_HWID,
    TRUERNG_PRO_V2_HWID,
    DEVICE_TYPES,
    LSUSB_IDS,
)
from .exceptions import DeviceNotFoundError


def find_devices(port=None):
    """Scan serial ports for connected TrueRNG devices.

    Args:
        port: If provided, return only the device on this specific port.
              If None, return all found devices.

    Returns:
        List of dicts, each with keys:
            'port': str - COM port name (e.g. 'COM6' or '/dev/ttyACM0')
            'device_type': str - 'TrueRNG', 'TrueRNGpro', or 'TrueRNGproV2'
            'serial_number': str or None
            'hwid': str - full hardware ID string from pyserial
    """
    devices = []
    ports_available = list_ports.comports()

    for port_info in ports_available:
        if port is not None and port_info[0] != port:
            continue

        for hwid_pattern, device_type in DEVICE_TYPES.items():
            if hwid_pattern in port_info[2]:
                serial_number = None
                try:
                    serial_number = port_info.serial_number
                except Exception:
                    pass

                devices.append({
                    'port': port_info[0],
                    'device_type': device_type,
                    'serial_number': serial_number,
                    'hwid': port_info[2],
                })
                break  # Only match one device type per port

    return devices


def find_first_device(port=None):
    """Find the first connected TrueRNG device.

    Args:
        port: If provided, look only at this port. Otherwise scan all.

    Returns:
        Dict with device info (same format as find_devices entries).

    Raises:
        DeviceNotFoundError: No TrueRNG device found.
    """
    devices = find_devices(port=port)
    if not devices:
        raise DeviceNotFoundError("No TrueRNG devices detected!")
    return devices[0]


def get_device_info_from_registry():
    """Get detailed device info from the Windows registry.

    Returns a list of dicts with keys:
        'device_type', 'revision', 'serial_number', 'friendly_name'

    Returns empty list on non-Windows platforms.
    """
    if os.name != 'nt':
        return []

    from ._registry import get_truerngs_from_registry
    return get_truerngs_from_registry()


def get_firmware_version(device_type):
    """Get firmware version via lsusb (Linux only).

    Args:
        device_type: One of 'TrueRNG', 'TrueRNGpro', 'TrueRNGproV2'.

    Returns:
        str: Firmware revision string, or None on non-Linux platforms
        or if device_type is not recognized.
    """
    if os.name != 'posix':
        return None

    lsusb_id = LSUSB_IDS.get(device_type)
    if lsusb_id is None:
        return None

    from ._linux import get_firmware_version_lsusb
    return get_firmware_version_lsusb(lsusb_id)
