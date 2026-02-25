"""truerng - Python library for TrueRNG hardware random number generators.

Supports TrueRNG V1/V2/V3, TrueRNGpro (V1), and TrueRNGproV2.

Basic usage::

    from truerng import TrueRNGDevice

    with TrueRNGDevice() as rng:
        data = rng.read(1024)
        print(f"Got {len(data)} random bytes")

Discovery::

    from truerng import find_devices

    for dev in find_devices():
        print(f"{dev['device_type']} on {dev['port']}")
"""

__version__ = '0.1.0'

from .device import TrueRNGDevice
from .discovery import find_devices, find_first_device, get_device_info_from_registry
from .modes import mode_change, list_modes
from .constants import MODE_BAUDRATES, DEVICE_TYPES, THRESHOLDS
from .exceptions import (
    TrueRNGError,
    DeviceNotFoundError,
    PortNotUsableError,
    ReadError,
    ModeChangeError,
    ModeNotSupportedError,
)

__all__ = [
    'TrueRNGDevice',
    'find_devices',
    'find_first_device',
    'get_device_info_from_registry',
    'mode_change',
    'list_modes',
    'MODE_BAUDRATES',
    'DEVICE_TYPES',
    'THRESHOLDS',
    'TrueRNGError',
    'DeviceNotFoundError',
    'PortNotUsableError',
    'ReadError',
    'ModeChangeError',
    'ModeNotSupportedError',
]
