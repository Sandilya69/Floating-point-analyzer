import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io
import base64
import numpy as np

def get_base64_plot():
    buf = io.BytesIO()
    plt.savefig(buf, format='png', bbox_inches='tight', facecolor='#1e1e1e')
    buf.seek(0)
    img_str = base64.b64encode(buf.read()).decode('utf-8')
    plt.close()
    return img_str

def style_plot(ax, title, xlabel, ylabel):
    ax.set_facecolor('#1e1e1e')
    ax.spines['bottom'].set_color('#444')
    ax.spines['top'].set_color('#444')
    ax.spines['left'].set_color('#444')
    ax.spines['right'].set_color('#444')
    ax.tick_params(colors='white')
    ax.xaxis.label.set_color('white')
    ax.yaxis.label.set_color('white')
    ax.title.set_color('#00ffcc')
    ax.set_title(title, pad=20)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(True, linestyle='--', alpha=0.3)

def generate_error_vs_value_plot():
    """Generates a plot showing how absolute error varies with magnitude."""
    x = np.logspace(-10, 10, 100)
    y = x * np.finfo(float).eps
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.loglog(x, y, color='#00ffcc', linewidth=2, label='Machine Epsilon Bound')
    style_plot(ax, "Floating Point Error vs Value Magnitude", "Input Value (log scale)", "Potential Error (log scale)")
    return get_base64_plot()

def generate_precision_comparison_plot():
    """Compares float16, float32, and float64 epsilon values."""
    precisions = ['Float16', 'Float32', 'Float64']
    epsilons = [
        np.finfo(np.float16).eps,
        np.finfo(np.float32).eps,
        np.finfo(np.float64).eps
    ]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(precisions, epsilons, color=['#ff4444', '#ffbb33', '#00ffcc'])
    ax.set_yscale('log')
    style_plot(ax, "Precision Level Comparison (Machine Epsilon)", "Data Type", "Epsilon (log scale)")
    return get_base64_plot()

def generate_accumulation_plot(steps=1000):
    """Shows error accumulation when iteratively adding a small value."""
    val = 0.1
    accumulated = 0.0
    expected = []
    actual = []
    errors = []
    
    for i in range(steps):
        accumulated += val
        expected_val = (i + 1) * val
        actual.append(accumulated)
        expected.append(expected_val)
        errors.append(abs(accumulated - expected_val))
        
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(range(steps), errors, color='#ffbb33', linewidth=2)
    style_plot(ax, "Cumulative Propagation Error (Adding 0.1)", "Iteration Step", "Absolute Error")
    return get_base64_plot()
