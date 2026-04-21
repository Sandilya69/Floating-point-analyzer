# 🔬 Floating-Point Analyzer

A production-ready numerical analysis suite designed to simulate, visualize, and analyze the behavior of IEEE 754 floating-point arithmetic. Built for researchers, students, and engineers working with high-precision or error-sensitive systems.

![Industrial UI](https://img.shields.io/badge/UI-Industrial%20Dark-00ffcc?style=for-the-badge)
![Flask](https://img.shields.io/badge/Backend-Flask-white?style=for-the-badge&logo=flask)
![NumPy](https://img.shields.io/badge/Numerical-NumPy-blue?style=for-the-badge&logo=numpy)

## 🌟 Key Features

- **Rounding Analysis**: Direct comparison between Truncation, Standard Rounding, and Banker's Rounding (Half-Even).
- **Error Propagation**: Iterative simulation of arithmetic drift over thousands of steps.
- **Precision Benchmarking**: Comparative analysis of `float16`, `float32`, and `float64` data types.
- **Dynamic Visualization**: Real-time generation of error magnitude and accumulation curves using Matplotlib.
- **Real-World Simulations**:
  - **Finance**: Compound interest drift analysis over 30+ year spans.
  - **Physics**: Euler method integration for harmonic oscillators showing divergence.
- **IEEE 754 Inspection**: Binary inspection of sign, exponent, and mantissa for any input.

## 🚀 Quick Start

### 1. Installation
Ensure you have Python 3.9+ installed. Clone this repository and install dependencies:

```bash
pip install -r requirements.txt
```

### 2. Run the Application
Start the Flask development server:

```bash
python app.py
```

Navigate to `http://127.0.0.1:5000` in your browser.

## 📁 Project Structure

```text
floating-point-analyzer/
├── app.py                  # Main Flask Entry Point
├── modules/                # Core Logic Modules
│   ├── rounding.py         # Rounding logic & error calc
│   ├── visualization.py    # Matplotlib plot generation
│   ├── propagation.py      # Iterative drift simulation
│   ├── precision.py        # Bit-depth comparisons
│   └── realworld.py        # Finance & Physics simulations
├── static/                 # Frontend Assets
│   ├── css/style.css       # Dark Industrial UI Styles
│   └── js/main.js          # Fetch API Logic
├── templates/              # Jinja2 HTML Templates
├── utils/helpers.py        # Binary converters & machine info
└── docs/project_report.md  # Detailed Scientific Report
```

## 📊 API Documentation

| Endpoint             | Method | Description                                  |
|----------------------|--------|----------------------------------------------|
| `/api/rounding`      | POST   | Returns rounding comparison & binary data    |
| `/api/visualization/plots` | GET | Returns base64 encoded PNG plots           |
| `/api/propagation`   | POST   | Simulates iterative arithmetic error samples |
| `/api/precision`     | POST   | Compares bit depths and epsilon values       |
| `/api/realworld/finance` | POST | Simulates long-term financial drift        |

## 🎓 Academic Research
For a deep dive into the mathematical foundations and IEEE 754 theory, please refer to the [Project Report](docs/project_report.md).

---
Developed for Numerical Methods & Scientific Computing Research.
