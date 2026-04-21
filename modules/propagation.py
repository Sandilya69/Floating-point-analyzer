import numpy as np

def simulate_propagation(operation, value, iterations):
    """
    Simulates how error propagates through repeated arithmetic operations.
    Operations: 'add', 'sub', 'mul', 'div'
    """
    results = []
    current_val = value
    
    # We use a higher precision decimal for "ground truth" during simulation
    from decimal import Decimal
    truth_val = Decimal(str(value))
    step_val = Decimal(str(value))
    
    for i in range(1, iterations + 1):
        if operation == 'add':
            current_val += value
            truth_val += step_val
        elif operation == 'sub':
            current_val -= value
            truth_val -= step_val
        elif operation == 'mul':
            current_val *= value
            truth_val *= step_val
        elif operation == 'div':
            if value == 0: break
            current_val /= value
            truth_val /= step_val
            
        error = float(abs(Decimal(str(current_val)) - truth_val))
        
        # Capture samples to avoid huge JSON responses
        if iterations <= 100 or i % (iterations // 20) == 0 or i == iterations:
            results.append({
                "step": i,
                "current_value": current_val,
                "true_value": float(truth_val),
                "error": error
            })
            
    return results

def detect_drift_threshold(operation, value, target_error):
    """How many steps until error exceeds a threshold?"""
    current_val = float(value)
    from decimal import Decimal
    truth_val = Decimal(str(value))
    step_val = Decimal(str(value))
    
    steps = 0
    max_steps = 1000000 
    
    while steps < max_steps:
        steps += 1
        if operation == 'add':
            current_val += float(value)
            truth_val += step_val
            
        error = float(abs(Decimal(str(current_val)) - truth_val))
        if error >= target_error:
            return steps
            
    return max_steps
