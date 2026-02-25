"""Linux-specific device helpers. Only imported on POSIX systems."""

import os
import subprocess


def get_firmware_version_lsusb(lsusb_vid_pid):
    """Get firmware version (bcdDevice) via lsusb -v.

    Args:
        lsusb_vid_pid: Lowercase colon-separated VID:PID, e.g. '04d8:f5fe'.

    Returns:
        str: Firmware revision string, or None if not found.
    """
    try:
        command = 'lsusb -d ' + lsusb_vid_pid + ' -v 2> /dev/null | grep bcdDevice'
        result = subprocess.check_output(command, shell=True)
        return str(result).split('  ')[-1].split('\\')[0]
    except Exception:
        return None


def stty_fix(port):
    """Reset the 'min' parameter on the TTY device.

    Pyserial changes the min setting on Linux TTY devices and it needs
    to be set back to 1 after use.

    Args:
        port: Device path, e.g. '/dev/ttyACM0'.
    """
    os.system('stty -F ' + port + ' min 1')
