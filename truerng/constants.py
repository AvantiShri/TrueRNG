"""Device constants, USB identifiers, mode definitions, and test thresholds."""

# USB VID:PID strings as they appear in serial.tools.list_ports hwid strings
TRUERNG_V123_HWID = '04D8:F5FE'       # TrueRNG V1/V2/V3
TRUERNG_PRO_V1_HWID = '16D0:0AA0'     # TrueRNGpro V1
TRUERNG_PRO_V2_HWID = '04D8:EBB5'     # TrueRNGpro V2

# VID_xxxx&PID_xxxx format for Windows registry matching
TRUERNG_V123_VIDPID = 'VID_04D8&PID_F5FE'
TRUERNG_PRO_V1_VIDPID = 'VID_16D0&PID_0AA0'
TRUERNG_PRO_V1_MI_VIDPID = 'VID_16D0&PID_0AA0&MI_00'  # FW <= 1.39
TRUERNG_PRO_V2_VIDPID = 'VID_04D8&PID_EBB5'

# Lowercase colon format for lsusb
TRUERNG_V123_LSUSB = '04d8:f5fe'
TRUERNG_PRO_V1_LSUSB = '16d0:0aa0'
TRUERNG_PRO_V2_LSUSB = '04d8:ebb5'

# Map VID:PID (hwid format) to human-readable device type names
DEVICE_TYPES = {
    TRUERNG_V123_HWID: 'TrueRNG',
    TRUERNG_PRO_V1_HWID: 'TrueRNGpro',
    TRUERNG_PRO_V2_HWID: 'TrueRNGproV2',
}

# Map device type name to lsusb VID:PID string
LSUSB_IDS = {
    'TrueRNG': TRUERNG_V123_LSUSB,
    'TrueRNGpro': TRUERNG_PRO_V1_LSUSB,
    'TrueRNGproV2': TRUERNG_PRO_V2_LSUSB,
}

# Devices that support mode changes (TrueRNG V1/V2/V3 does NOT)
MODE_CAPABLE_DEVICES = {'TrueRNGpro', 'TrueRNGproV2'}

# Operating mode to baudrate mapping for the knock sequence final step
MODE_BAUDRATES = {
    'MODE_NORMAL':          300,
    'MODE_PSDEBUG':         1200,
    'MODE_RNGDEBUG':        2400,
    'MODE_RNG1WHITE':       4800,
    'MODE_RNG2WHITE':       9600,
    'MODE_RAW_BIN':         19200,
    'MODE_RAW_ASC':         38400,
    'MODE_UNWHITENED':      57600,
    'MODE_NORMAL_ASC':      115200,
    'MODE_NORMAL_ASC_SLOW': 230400,
}

# Knock sequence baudrates (always 110, 300, 110)
KNOCK_SEQUENCE = [110, 300, 110]

# Default serial timeout in seconds
DEFAULT_SERIAL_TIMEOUT = 10

# Sleep after first knock step (seconds)
KNOCK_SLEEP_SECONDS = 0.5


# Per-device test thresholds (from truerng_test.py lines 47-81)

class TrueRNGThresholds:
    """Test thresholds for TrueRNG V1/V2/V3."""
    min_rate = 0.35                      # Mbits/second
    min_entropy = 7.999                  # bits/byte
    max_pi_error = 1.0                   # Maximum PI Error (percent)
    max_mean_error = 0.5                 # Maximum Mean Error
    normal_test_size = 256 * 1024        # 0.25 MB of data


class TrueRNGproThresholds:
    """Test thresholds for TrueRNGpro (V1)."""
    min_rate = 3.2                       # Mbits/second
    min_entropy = 7.9995                 # bits/byte
    max_pi_error = 0.5                   # Maximum PI Error (percent)
    max_mean_error = 0.5                 # Maximum Mean Error
    normal_test_size = 1 * 1024 * 1024   # 1 MB of data
    min_ps_voltage = 7800                # Millivolts
    max_ps_voltage = 10300               # Millivolts
    mean_min = 450
    mean_max = 550
    std_min = 20
    std_max = 180


class TrueRNGproV2Thresholds:
    """Test thresholds for TrueRNGpro V2."""
    min_rate = 3.3                       # Mbits/second
    min_entropy = 7.9995                 # bits/byte
    max_pi_error = 0.5                   # Maximum PI Error (percent)
    max_mean_error = 0.5                 # Maximum Mean Error
    normal_test_size = 1 * 1024 * 1024   # 1 MB of data
    min_ps_voltage = 15000               # Millivolts
    max_ps_voltage = 17000               # Millivolts
    mean_min = 512 - 128
    mean_max = 512 + 128
    std_min = 50
    std_max = 150
    w_mean_min = 256 - 32
    w_mean_max = 256 + 32
    w_std_min = 20
    w_std_max = 90


# Map device type name to threshold class
THRESHOLDS = {
    'TrueRNG': TrueRNGThresholds,
    'TrueRNGpro': TrueRNGproThresholds,
    'TrueRNGproV2': TrueRNGproV2Thresholds,
}
