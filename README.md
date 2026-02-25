TrueRNG Utilities
=================
Scripts and Utilities for the TrueRNG and TrueRNGpro Random Number Generators. Fork of the original TrueRNG repository that has a pip installable library with reusable functionality. 

Devices and information available at: https://ubld.it/products/
---------------------------------------------------------------

Python Package (`truerng`) (specific to this fork)
--------------------------

This repository includes a pip-installable `truerng` Python package that provides the core functionality as a reusable library. The standalone scripts (listed below) are preserved and continue to work as before.

### Install

```bash
# Editable install (from the repo root)
pip install -e .

# With optional dependencies
pip install -e .[windows]   # includes winregistry for detailed Windows device discovery
pip install -e .[usb]       # includes pyusb
pip install -e .[test]      # includes matplotlib and numpy
pip install -e .[words]     # includes nltk
pip install -e .[all]       # all optional dependencies
```

Only `pyserial` is a hard dependency.

### Usage

```python
# Auto-discover a device and read random bytes
from truerng import TrueRNGDevice

with TrueRNGDevice() as rng:
    data = rng.read(1024)
    print(f"Got {len(data)} random bytes")

# Specify a port and operating mode
with TrueRNGDevice(port='COM6', mode='MODE_RNG1WHITE') as rng:
    data, elapsed, rate = rng.read_with_stats(102400)
    print(f"Read at {rate:.3f} Mbits/s")

# List connected devices
from truerng import find_devices
for dev in find_devices():
    print(f"{dev['device_type']} on {dev['port']}")

# Low-level mode change
from truerng import mode_change
mode_change('MODE_RNGDEBUG', '/dev/ttyACM0')

# List available modes
from truerng import list_modes
print(list_modes())
```

### Package Structure

```
truerng/
    __init__.py         # Public API re-exports
    constants.py        # USB VID/PIDs, mode baudrates, test thresholds
    exceptions.py       # Typed exceptions (DeviceNotFoundError, etc.)
    discovery.py        # find_devices(), find_first_device(), registry/lsusb helpers
    modes.py            # mode_change() - knock sequence and mode switching
    serial_utils.py     # open_serial(), read_bytes(), cleanup()
    device.py           # TrueRNGDevice context manager class
    _registry.py        # Windows registry discovery (lazy import)
    _linux.py           # Linux helpers (lsusb firmware version, stty fix)
```

### API Reference

| Function / Class | Description |
|---|---|
| `TrueRNGDevice(port, mode, timeout)` | High-level device class with context manager support |
| `find_devices(port=None)` | Scan for all connected TrueRNG devices |
| `find_first_device(port=None)` | Find the first connected device or raise `DeviceNotFoundError` |
| `get_device_info_from_registry()` | Detailed Windows registry device info |
| `mode_change(mode, port)` | Send the knock sequence to change device mode |
| `list_modes()` | Return dict of available mode names and baudrates |
| `MODE_BAUDRATES` | Dict mapping mode names to baudrates |
| `DEVICE_TYPES` | Dict mapping USB VID:PID strings to device type names |
| `THRESHOLDS` | Dict mapping device type names to test threshold classes |

Standalone Scripts (from the original repository; not modified)
==================

Tools (Windows and Linux)
-------------------------
* **truerng_find.py**:	Scans COM ports and identifies all connected TrueRNG devices
* **truerng_generate_password.py**: Example of how to create random passwords from TrueRNG devices
* **truerng_generate_words.py**: Example of how to create random word lists from TrueRNG devices
* **truerng_mode.py**: Example of how to change modes on TrueRNGpro and TrueRNGproV2 devices
* **truerng_read_example.py**: Example of how to read from a TrueRNG device
* **truerng_test.py**: Finds and performs testing on connected TrueRNG devices

Tools (Linux Only)
------------------
* **truerng_fulltest.py**:	Reads a large block of data (14GB) and runs ent, rngtest, and dieharder (takes ~9 hours on the TrueRNGpro / TrueRNGproV2)
* **run_rngtest**:					Linux script to run rngtest since it doensn't like to be called directly from Python - this is a "helper" for truerng_fulltest.py and isn't meant to be used directly

Windows INSTRUCTIONS
--------------------

1. Install Python 64-bit for Windows from:
https://www.python.org/ftp/python/3.8.3/python-3.8.3-amd64.exe

2. Put all files in the same directory - recommend c:\users\YOUR_USERNAME\TrueRNGutils or similar that you can remember

3. Open a command prompt (run the cmd command in Windows)

4. Change to the directory you created above and run: 

`install_python_libs.bat`

5. Plug in a single TrueRNG V1, V2, V3, Pro, or ProV2

6. Run the python TrueRNG test app

`py truerng_test.py`

OR

`truerng_test.py` (if .py is associated with python3)

This app should detect the device, run tests, and display results both in text and a graph of the performance.

Linux Instructions (Ubuntu / Debian-based)
------------------------------------------

1. Install Python3

`sudo apt install python3`

2. Put all of the TrueRNGutils files in one directory (recommend /home/USERNAME/TrueRNGutils)

3. Install the required Python libraries

`python3 -m pip install pyserial pyusb matplotlib numpy nltk `

4. Run the python TrueRNG test app

`python3 truerng_test.py`

OR

`./truerng_test.py` (if your file permissions will allow execution)
 
This app should detect the device, run tests, and display results both in text and a graph of the performance.

More Python Tools and info at:  https://cockrum.net

What the Results of truerng_test.py should look like
====================================================

TrueRNGv1/v2/v3
---------------

![TrueRNGv3_Test](https://cockrum.net/images/TrueRNGv3_Test.jpg)
![TrueRNGv3_Test](https://cockrum.net/images/TrueRNGv3_Graph.jpg)

TrueRNGpro (replaced by TrueRNGproV2)
---------------

![TrueRNGproV1_Test](https://cockrum.net/images/TrueRNGproV1_Test.jpg)
![TrueRNGproV1_Test](https://cockrum.net/images/TrueRNGproV1_Graph.jpg)

TrueRNGproV2 (Current Amazon sales of the TrueRNGpro are shipping this unit)
---------------

![TrueRNGproV2_Test](https://cockrum.net/images/TrueRNGproV2_Test.jpg)
![TrueRNGproV2_Graph](https://cockrum.net/images/TrueRNGproV2_Graph.jpg)

Output of truerng_generate_password.py and truerng_generate_words.py
====================================================================
![truerng_generate_password.py Output](https://cockrum.net/images/TrueRNG_password_example.png)
![truerng_generate_password.py Output](https://cockrum.net/images/TrueRNG_wordlist_example.png)


