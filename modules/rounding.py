import math
from decimal import Decimal, ROUND_HALF_UP, ROUND_HALF_EVEN, ROUND_DOWN

def analyze_rounding(number, precision):
    """
    Compares different rounding strategies and returns the results with error analysis.
    """
    try:
        val = Decimal(str(number))
        prec_str = '1.' + '0' * precision
        
        # Truncation (Round Down)
        trunc_val = val.quantize(Decimal(prec_str), rounding=ROUND_DOWN)
        
        # Standard Rounding (Half Up)
        standard_val = val.quantize(Decimal(prec_str), rounding=ROUND_HALF_UP)
        
        # Banker's Rounding (Half To Even)
        bankers_val = val.quantize(Decimal(prec_str), rounding=ROUND_HALF_EVEN)
        
        return {
            "original": float(val),
            "precision": precision,
            "truncation": {
                "value": float(trunc_val),
                "error": float(abs(val - trunc_val))
            },
            "standard": {
                "value": float(standard_val),
                "error": float(abs(val - standard_val))
            },
            "bankers": {
                "value": float(bankers_val),
                "error": float(abs(val - bankers_val))
            }
        }
    except Exception as e:
        return {"error": str(e)}

def get_rounding_comparison_table(start, end, step, precision):
    """Calculates rounding for a range of values."""
    results = []
    current = start
    while current <= end:
        results.append(analyze_rounding(current, precision))
        current += step
    return results
