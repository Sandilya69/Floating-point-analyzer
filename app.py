from flask import Flask, render_template, jsonify, request
import os
from modules.rounding import analyze_rounding
from modules.visualization import generate_error_vs_value_plot, generate_precision_comparison_plot, generate_accumulation_plot
from modules.propagation import simulate_propagation
from modules.precision import compare_float_precisions, run_pi_test
from modules.realworld import simulate_finance, simulate_physics_euler
from utils.helpers import format_ieee754, get_machine_info

app = Flask(__name__)

# --- HTML Routes ---

@app.route('/')
def index():
    return render_template('index.html', info=get_machine_info())

@app.route('/rounding')
def rounding_page():
    return render_template('rounding.html')

@app.route('/visualization')
def visualization_page():
    return render_template('visualization.html')

@app.route('/propagation')
def propagation_page():
    return render_template('propagation.html')

@app.route('/precision')
def precision_page():
    return render_template('precision.html')

@app.route('/realworld')
def realworld_page():
    return render_template('realworld.html')

# --- API Endpoints ---

@app.route('/api/rounding', methods=['POST'])
def api_rounding():
    data = request.json
    num = float(data.get('number', 0))
    prec = int(data.get('precision', 2))
    result = analyze_rounding(num, prec)
    # Add binary representation for the result
    result['binary'] = format_ieee754(num)
    return jsonify(result)

@app.route('/api/visualization/plots')
def api_plots():
    return jsonify({
        "error_vs_value": generate_error_vs_value_plot(),
        "precision_comp": generate_precision_comparison_plot(),
        "accumulation": generate_accumulation_plot()
    })

@app.route('/api/propagation', methods=['POST'])
def api_propagation():
    data = request.json
    op = data.get('operation', 'add')
    val = float(data.get('value', 0.1))
    iters = int(data.get('iterations', 100))
    results = simulate_propagation(op, val, iters)
    return jsonify(results)

@app.route('/api/precision', methods=['POST'])
def api_precision():
    data = request.json
    val = float(data.get('value', 1.0))
    comparison = compare_float_precisions(val)
    pi_test = run_pi_test()
    return jsonify({"comparison": comparison, "pi_test": pi_test})

@app.route('/api/realworld/finance', methods=['POST'])
def api_finance():
    data = request.json
    principal = float(data.get('principal', 1000))
    rate = float(data.get('rate', 0.05))
    years = int(data.get('years', 10))
    result = simulate_finance(principal, rate, years)
    return jsonify(result)

@app.route('/api/realworld/physics', methods=['POST'])
def api_physics():
    data = request.json
    pos = float(data.get('pos', 1.0))
    vel = float(data.get('vel', 0.0))
    dt = float(data.get('dt', 0.01))
    steps = int(data.get('steps', 1000))
    result = simulate_physics_euler(pos, vel, dt, steps)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
