"""Custom exceptions for the truerng package."""


class TrueRNGError(Exception):
    """Base exception for all truerng errors."""
    pass


class DeviceNotFoundError(TrueRNGError):
    """No TrueRNG device was detected on any COM port."""
    pass


class PortNotUsableError(TrueRNGError):
    """The serial port could not be opened (permissions or in use)."""
    pass


class ReadError(TrueRNGError):
    """Failed to read data from the device."""
    pass


class ModeChangeError(TrueRNGError):
    """Mode change failed or mode not recognized."""
    pass


class ModeNotSupportedError(ModeChangeError):
    """Device does not support mode changes (TrueRNG V1/V2/V3)."""
    pass
