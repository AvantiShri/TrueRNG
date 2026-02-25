"""Windows registry device discovery internals. Only imported on Windows."""

from .constants import (
    TRUERNG_V123_VIDPID,
    TRUERNG_PRO_V1_VIDPID,
    TRUERNG_PRO_V1_MI_VIDPID,
    TRUERNG_PRO_V2_VIDPID,
)


def get_truerngs_from_registry():
    """Read USB serial device entries from the Windows registry.

    Reads HKLM\\SYSTEM\\CurrentControlSet\\Services\\usbser\\Enum and
    resolves FriendlyName, HardwareID revision, and serial numbers for
    each recognized TrueRNG VID/PID.

    Returns:
        List of dicts with keys:
            'device_type': str
            'revision': str
            'serial_number': str or 'None'
            'friendly_name': str
    """
    from winregistry import WinRegistry as Reg

    reg = Reg()
    usb_serial_devices = reg.read_key(
        r'HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\usbser\Enum'
    )
    devices_values = usb_serial_devices["values"]

    devices_found = []

    for x in devices_values:
        try:
            serial_number = 'None'

            # TrueRNG V1/V2/V3
            if TRUERNG_V123_VIDPID in x["data"]:
                temp = x["data"].split('\\')
                vidpid = temp[1]
                keyid = temp[2]
                newkey = (
                    'HKEY_LOCAL_MACHINE\\SYSTEM\\CurrentControlSet\\Enum\\USB\\'
                    + str(vidpid) + '\\' + str(keyid)
                )
                device_info = reg.read_key(newkey)["values"]
                device_type = 'TrueRNG'
                friendly_name = ''
                vidpidrev = []
                for k in device_info:
                    if k['value'] == "FriendlyName":
                        friendly_name = k['data']
                    if k['value'] == "HardwareID":
                        vidpidrev = k['data'][0].split('\\')[1].split('&')
                revision = vidpidrev[2] if len(vidpidrev) > 2 else ''
                devices_found.append({
                    'device_type': device_type,
                    'revision': revision,
                    'serial_number': 'None',
                    'friendly_name': friendly_name,
                })

            # TrueRNGpro (FW > 1.39) - USB Class 0A
            if TRUERNG_PRO_V1_VIDPID + '\\' in x["data"]:
                temp = x["data"].split('\\')
                vidpid = temp[1]
                keyid = temp[2]
                newkey = (
                    'HKEY_LOCAL_MACHINE\\SYSTEM\\CurrentControlSet\\Enum\\USB\\'
                    + str(vidpid) + '\\' + str(keyid)
                )
                device_info = reg.read_key(newkey)["values"]
                device_type = 'TrueRNGpro'
                friendly_name = ''
                vidpidrev = []
                for k in device_info:
                    if k['value'] == "FriendlyName":
                        friendly_name = k['data']
                    if k['value'] == "HardwareID":
                        vidpidrev = k['data'][0].split('\\')[1].split('&')
                revision = vidpidrev[2] if len(vidpidrev) > 2 else ''
                devices_found.append({
                    'device_type': device_type,
                    'revision': revision,
                    'serial_number': keyid,
                    'friendly_name': friendly_name,
                })

            # TrueRNGpro (FW <= 1.39) - USB Class 02
            if TRUERNG_PRO_V1_MI_VIDPID + '\\' in x["data"]:
                temp = x["data"].split('\\')
                vidpid = temp[1]
                keyid = temp[2]
                newkey = (
                    'HKEY_LOCAL_MACHINE\\SYSTEM\\CurrentControlSet\\Enum\\USB\\'
                    + str(vidpid) + '\\' + str(keyid)
                )
                device_info = reg.read_key(newkey)["values"]
                device_type = 'TrueRNGpro'
                friendly_name = ''
                vidpidrev = []
                for k in device_info:
                    if k['value'] == "FriendlyName":
                        friendly_name = k['data']
                    if k['value'] == "HardwareID":
                        vidpidrev = k['data'][0].split('\\')[1].split('&')

                # Find the serial number from the parent device
                serial_number = 'None'
                parent_key = (
                    'HKEY_LOCAL_MACHINE\\SYSTEM\\CurrentControlSet\\Enum\\USB\\'
                    'VID_16D0&PID_0AA0'
                )
                device_keys = reg.read_key(parent_key)['keys']
                for j in device_keys:
                    child_key = parent_key + '\\' + j
                    temp_device = reg.read_key(child_key)['values']
                    for a in temp_device:
                        if 'ParentIdPrefix' in a['value']:
                            if a['data'] in keyid:
                                serial_number = j

                revision = vidpidrev[2] if len(vidpidrev) > 2 else ''
                if serial_number != 'None':
                    sn = serial_number
                else:
                    sn = keyid
                devices_found.append({
                    'device_type': device_type,
                    'revision': revision,
                    'serial_number': sn,
                    'friendly_name': friendly_name,
                })

            # TrueRNGpro V2
            if TRUERNG_PRO_V2_VIDPID in x["data"]:
                temp = x["data"].split('\\')
                vidpid = temp[1]
                keyid = temp[2]
                newkey = (
                    'HKEY_LOCAL_MACHINE\\SYSTEM\\CurrentControlSet\\Enum\\USB\\'
                    + str(vidpid) + '\\' + str(keyid)
                )
                device_info = reg.read_key(newkey)["values"]
                device_type = 'TrueRNGproV2'
                friendly_name = ''
                vidpidrev = []
                for k in device_info:
                    if k['value'] == "FriendlyName":
                        friendly_name = k['data']
                    if k['value'] == "HardwareID":
                        vidpidrev = k['data'][0].split('\\')[1].split('&')
                revision = vidpidrev[2] if len(vidpidrev) > 2 else ''
                devices_found.append({
                    'device_type': device_type,
                    'revision': revision,
                    'serial_number': keyid,
                    'friendly_name': friendly_name,
                })

        except Exception:
            pass

    return devices_found
