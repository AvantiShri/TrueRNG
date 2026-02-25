"""Mode change functionality for TrueRNGpro and TrueRNGproV2 devices."""

import time
import serial

from .constants import MODE_BAUDRATES, KNOCK_SEQUENCE, KNOCK_SLEEP_SECONDS, MODE_CAPABLE_DEVICES
from .exceptions import ModeChangeError, ModeNotSupportedError


def mode_change(mode, port):
    """Execute the mode change "knock sequence" on the device.

    Sends the baudrate pattern 110 -> 300 -> 110, then opens the port
    at the baudrate corresponding to the requested mode.

    Args:
        mode: One of the MODE_BAUDRATES keys, e.g. 'MODE_NORMAL'.
        port: COM port name, e.g. 'COM6' or '/dev/ttyACM0'.

    Raises:
        ModeChangeError: If mode string is not recognized.
    """
    if mode not in MODE_BAUDRATES:
        raise ModeChangeError(
            f"Unrecognized mode: {mode!r}. "
            f"Valid modes: {list(MODE_BAUDRATES.keys())}"
        )

    # Knock sequence: open at 110, 300, 110 in sequence
    for i, baudrate in enumerate(KNOCK_SEQUENCE):
        ser = serial.Serial(port=port, baudrate=baudrate, timeout=1)
        if i == 0:
            time.sleep(KNOCK_SLEEP_SECONDS)
        ser.close()

    # Open at the target mode baudrate then close
    ser = serial.Serial(port=port, baudrate=MODE_BAUDRATES[mode], timeout=1)
    ser.close()


def validate_mode_support(device_type, mode):
    """Check if a device supports mode changes.

    Args:
        device_type: e.g. 'TrueRNG', 'TrueRNGpro', 'TrueRNGproV2'.
        mode: The requested mode string.

    Raises:
        ModeNotSupportedError: If device_type is 'TrueRNG' (V1/V2/V3).
        ModeChangeError: If mode is not recognized.
    """
    if device_type not in MODE_CAPABLE_DEVICES:
        raise ModeNotSupportedError(
            f"Device type {device_type!r} does not support mode changes."
        )
    if mode not in MODE_BAUDRATES:
        raise ModeChangeError(
            f"Unrecognized mode: {mode!r}. "
            f"Valid modes: {list(MODE_BAUDRATES.keys())}"
        )


def list_modes():
    """Return a dict mapping mode names to their baudrates."""
    return dict(MODE_BAUDRATES)
