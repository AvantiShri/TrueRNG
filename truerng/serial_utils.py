"""Serial port setup and data reading utilities."""

import os
import time
import serial

from .constants import DEFAULT_SERIAL_TIMEOUT
from .exceptions import PortNotUsableError, ReadError


def open_serial(port, timeout=DEFAULT_SERIAL_TIMEOUT):
    """Open a serial connection to a TrueRNG device and prepare it for reading.

    Performs the standard setup sequence:
    1. Open serial port with timeout
    2. Ensure port is open
    3. Set DTR to True (starts data flow)
    4. Flush input buffer

    Args:
        port: COM port name, e.g. 'COM6' or '/dev/ttyACM0'.
        timeout: Read timeout in seconds (default 10).

    Returns:
        serial.Serial: The opened, configured serial port object.

    Raises:
        PortNotUsableError: If port cannot be opened.
    """
    try:
        ser = serial.Serial(port=port, timeout=timeout)
    except serial.SerialException as e:
        raise PortNotUsableError(
            f"Cannot open port {port}. Check permissions. Original error: {e}"
        ) from e

    if not ser.isOpen():
        ser.open()

    ser.setDTR(True)
    ser.flushInput()

    return ser


def read_bytes(ser, num_bytes):
    """Read a block of bytes from an opened serial port with timing.

    Args:
        ser: An opened serial.Serial object.
        num_bytes: Number of bytes to read.

    Returns:
        Tuple of (data, elapsed_seconds, rate_mbits_per_sec):
            data: bytes - the raw data read
            elapsed_seconds: float - wall-clock time for the read
            rate_mbits_per_sec: float - calculated read rate in Mbits/s

    Raises:
        ReadError: If the serial read fails.
    """
    try:
        before = time.time()
        data = ser.read(num_bytes)
        after = time.time()
    except Exception as e:
        raise ReadError(f"Serial read failed: {e}") from e

    elapsed = after - before
    if elapsed > 0:
        rate_mbits = float(len(data)) / (elapsed * 1000000.0) * 8
    else:
        rate_mbits = 0.0

    return data, elapsed, rate_mbits


def cleanup(ser, port):
    """Close serial port and fix Linux TTY settings.

    Args:
        ser: serial.Serial object to close (may be None).
        port: Port path string, used for Linux stty fix.
    """
    if ser is not None:
        try:
            if ser.isOpen():
                ser.close()
        except Exception:
            pass

    if os.name == 'posix' and port:
        from ._linux import stty_fix
        stty_fix(port)
