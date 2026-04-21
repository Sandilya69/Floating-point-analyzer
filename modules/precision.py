import numpy as np

def compare_float_precisions(value):
    """
    Compares how the same value is represented in different bit depths.
    """
    try:
        f16 = np.float16(value)
        f32 = np.float32(value)
        f64 = np.float64(value)
        
        # Calculate machine epsilon for each
        e16 = np.finfo(np.float16).eps
        e32 = np.finfo(np.float32).eps
        e64 = np.finfo(np.float64).eps
        
        # Calculate error compared to "perfect" string representation
        from decimal import Decimal
        truth = Decimal(str(value))
        
        return {
            "float16": {
                "repr": float(f16),
                "error": float(abs(Decimal(str(float(f16))) - truth)),
                "eps": float(e16),
                "bits": 16
            },
            "float32": {
                "repr": float(f32),
                "error": float(abs(Decimal(str(float(f32))) - truth)),
                "eps": float(e32),
                "bits": 32
            },
            "float64": {
                "repr": float(f64),
                "error": float(abs(Decimal(str(float(f64))) - truth)),
                "eps": float(e64),
                "bits": 64
            }
        }
    except Exception as e:
        return {"error": str(e)}

def run_pi_test():
    """Calculates pi using different precisions and compares."""
    # Using np.pi as ground truth
    f16_pi = np.float16(np.pi)
    f32_pi = np.float32(np.pi)
    f64_pi = np.float64(np.pi)
    
    return {
        "float16": float(f16_pi),
        "float32": float(f32_pi),
        "float64": float(f64_pi),
        "errors": {
            "f16": abs(float(f16_pi) - np.pi),
            "f32": abs(float(f32_pi) - np.pi),
            "f64": abs(float(f64_pi) - np.pi)
        }
    }
