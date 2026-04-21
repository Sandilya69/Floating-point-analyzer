import struct

def float_to_bin_ieee754(f):
    """Converts a float to its IEEE 754 binary string representation (64-bit)."""
    return ''.join(f'{b:08b}' for b in struct.pack('>d', f))

def format_ieee754(f):
    """Returns a formatted string of sign, exponent, and mantissa for a float64."""
    s = float_to_bin_ieee754(f)
    sign = s[0]
    exponent = s[1:12]
    mantissa = s[12:]
    return {
        "full": s,
        "sign": sign,
        "exponent": exponent,
        "mantissa": mantissa,
        "display": f"{sign} | {exponent} | {mantissa}"
    }

def get_machine_info():
    import sys
    import numpy as np
    return {
        "byteorder": sys.byteorder,
        "float_info": str(sys.float_info),
        "numpy_float64_eps": np.finfo(np.float64).eps,
        "numpy_float32_eps": np.finfo(np.float32).eps
    }
