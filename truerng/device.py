"""High-level TrueRNG device interface."""

from .discovery import find_first_device, find_devices
from .modes import mode_change, validate_mode_support
from .serial_utils import open_serial, read_bytes, cleanup
from .constants import MODE_CAPABLE_DEVICES, DEFAULT_SERIAL_TIMEOUT
from .exceptions import ModeNotSupportedError


class TrueRNGDevice:
    """Represents a connected TrueRNG hardware random number generator.

    Usage as a context manager (recommended)::

        with TrueRNGDevice() as rng:
            data = rng.read(1024)

    Manual lifecycle::

        rng = TrueRNGDevice(port='COM6')
        rng.open()
        data = rng.read(1024)
        rng.close()

    Attributes:
        port: COM port name.
        device_type: 'TrueRNG', 'TrueRNGpro', or 'TrueRNGproV2'.
        serial_number: Device serial number string, or None.
    """

    def __init__(self, port=None, mode='MODE_NORMAL', timeout=DEFAULT_SERIAL_TIMEOUT):
        """Initialize a TrueRNG device.

        Args:
            port: Specific COM port. If None, auto-detect first device.
            mode: Operating mode (default 'MODE_NORMAL'). Only effective
                  on TrueRNGpro and TrueRNGproV2.
            timeout: Serial read timeout in seconds.

        Raises:
            DeviceNotFoundError: If no device found (when port is None).
        """
        self._ser = None
        self._timeout = timeout
        self._mode = mode

        if port is None:
            device_info = find_first_device()
            self.port = device_info['port']
            self.device_type = device_info['device_type']
            self.serial_number = device_info.get('serial_number')
        else:
            self.port = port
            devices = find_devices(port=port)
            if devices:
                self.device_type = devices[0]['device_type']
                self.serial_number = devices[0].get('serial_number')
            else:
                self.device_type = 'Unknown'
                self.serial_number = None

    def open(self):
        """Open the serial port and set the operating mode.

        For TrueRNGpro and TrueRNGproV2, sends the mode change knock
        sequence if mode is not MODE_NORMAL. For TrueRNG V1/V2/V3,
        mode changes are silently ignored (matching original behavior).
        """
        if self._mode != 'MODE_NORMAL' and self.device_type in MODE_CAPABLE_DEVICES:
            mode_change(self._mode, self.port)

        self._ser = open_serial(self.port, self._timeout)

    @property
    def is_open(self):
        """Whether the serial port is currently open."""
        return self._ser is not None and self._ser.isOpen()

    def set_mode(self, mode):
        """Change the operating mode.

        If the port is currently open, it will be closed, the mode
        changed, and then reopened.

        Args:
            mode: One of the MODE_BAUDRATES keys.

        Raises:
            ModeNotSupportedError: If device is TrueRNG V1/V2/V3.
            ModeChangeError: If mode is not recognized.
        """
        validate_mode_support(self.device_type, mode)
        was_open = self.is_open
        if was_open:
            self.close()
        self._mode = mode
        if was_open:
            self.open()

    def read(self, num_bytes):
        """Read random bytes from the device.

        Args:
            num_bytes: Number of bytes to read.

        Returns:
            bytes: The random data.
        """
        data, elapsed, rate = read_bytes(self._ser, num_bytes)
        return data

    def read_with_stats(self, num_bytes):
        """Read random bytes and return timing statistics.

        Args:
            num_bytes: Number of bytes to read.

        Returns:
            Tuple of (data, elapsed_seconds, rate_mbits_per_sec).
        """
        return read_bytes(self._ser, num_bytes)

    def close(self):
        """Close the serial port and clean up."""
        cleanup(self._ser, self.port)
        self._ser = None

    def __enter__(self):
        self.open()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
        return False
