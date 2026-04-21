import numpy as np

def simulate_finance(principal, rate, years, frequency=365):
    """
    Simulates compound interest and shows rounding errors over time.
    principal: starting amount
    rate: annual interest rate (e.g. 0.05)
    years: duration
    frequency: compounds per year (default daily)
    """
    # Low precision simulation (float32)
    p32 = np.float32(principal)
    r32 = np.float32(rate)
    
    # High precision simulation (float64)
    p64 = np.float64(principal)
    r64 = np.float64(rate)
    
    # Ground truth (Decimal)
    from decimal import Decimal, getcontext
    getcontext().prec = 50
    p_dec = Decimal(str(principal))
    r_dec = Decimal(str(rate))
    
    total_steps = int(years * frequency)
    step_rate_32 = r32 / frequency
    step_rate_64 = r64 / frequency
    step_rate_dec = r_dec / Decimal(str(frequency))
    
    for _ in range(total_steps):
        p32 *= (1 + step_rate_32)
        p64 *= (1 + step_rate_64)
        p_dec *= (Decimal('1') + step_rate_dec)
        
    return {
        "float32_result": float(p32),
        "float64_result": float(p64),
        "truth_result": float(p_dec),
        "drift_32": float(abs(p_dec - Decimal(str(float(p32))))),
        "drift_64": float(abs(p_dec - Decimal(str(float(p64)))))
    }

def simulate_physics_euler(initial_pos, initial_vel, dt, steps):
    """
    Euler method for a simple harmonic oscillator.
    x'' = -k*x
    Shows how energy is NOT conserved due to float errors and method limitations.
    """
    k = 1.0 # Force constant
    
    # float32 simulation
    x32 = np.float16(initial_pos) # Using float16 for dramatic effect in physics
    v32 = np.float16(initial_vel)
    
    # float64 simulation
    x64 = np.float64(initial_pos)
    v64 = np.float64(initial_vel)
    
    path_32 = []
    path_64 = []
    
    for i in range(steps):
        # f32 step
        a32 = -k * x32
        v32 += a32 * np.float16(dt)
        x32 += v32 * np.float16(dt)
        
        # f64 step
        a64 = -k * x64
        v64 += a64 * dt
        x64 += v64 * dt
        
        if i % (steps // 50) == 0:
            path_32.append({"t": i*dt, "x": float(x32)})
            path_64.append({"t": i*dt, "x": float(x64)})
            
    return {
        "path_16": path_32,
        "path_64": path_64
    }
