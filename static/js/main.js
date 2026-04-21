// Main JS for Floating Point Analyzer

async function fetchData(url, payload = {}) {
    try {
        const response = await fetch(url, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        if (!response.ok) throw new Error('Network response was not ok');
        return await response.json();
    } catch (error) {
        console.error('Fetch error:', error);
        alert('Action failed. Check console for details.');
        return null;
    }
}

// --- Rounding Page Logic ---
async function runRoundingAnalysis() {
    const number = document.getElementById('numInput').value;
    const precision = document.getElementById('precInput').value;
    
    const data = await fetchData('/api/rounding', { number, precision });
    if (!data) return;

    const resultsDiv = document.getElementById('roundingResults');
    resultsDiv.classList.remove('hidden');
    
    document.getElementById('resTrunc').textContent = data.truncation.value;
    document.getElementById('errTrunc').textContent = data.truncation.error.toExponential(4);
    
    document.getElementById('resStd').textContent = data.standard.value;
    document.getElementById('errStd').textContent = data.standard.error.toExponential(4);
    
    document.getElementById('resBank').textContent = data.bankers.value;
    document.getElementById('errBank').textContent = data.bankers.error.toExponential(4);
    
    document.getElementById('binaryStrings').innerHTML = `
        <p><strong>Binary (IEEE 754):</strong></p>
        <div class="binary-code">${data.binary.display}</div>
        <p class="mt-2 text-sm text-muted">Sign: ${data.binary.sign} | Exponent: ${data.binary.exponent} | Mantissa: ${data.binary.mantissa}</p>
    `;
}

// --- Visualization Page Logic ---
async function loadPlots() {
    const response = await fetch('/api/visualization/plots');
    const data = await response.json();
    
    document.getElementById('plot1').src = `data:image/png;base64,${data.error_vs_value}`;
    document.getElementById('plot2').src = `data:image/png;base64,${data.precision_comp}`;
    document.getElementById('plot3').src = `data:image/png;base64,${data.accumulation}`;
}

// --- Propagation Page Logic ---
async function runPropagation() {
    const operation = document.getElementById('opSelect').value;
    const value = document.getElementById('valInput').value;
    const iterations = document.getElementById('iterInput').value;
    
    const data = await fetchData('/api/propagation', { operation, value, iterations });
    if (!data) return;

    let html = `
        <table class="w-full text-left mt-4 border-collapse">
            <thead>
                <tr class="border-b border-glass text-accent">
                    <th class="py-2">Step</th>
                    <th class="py-2">Actual Value</th>
                    <th class="py-2">True Value</th>
                    <th class="py-2">Abs Error</th>
                </tr>
            </thead>
            <tbody>
    `;

    data.forEach(step => {
        html += `
            <tr class="border-b border-glass/30">
                <td class="py-2">${step.step}</td>
                <td class="py-2 font-mono">${step.current_value.toPrecision(10)}</td>
                <td class="py-2 font-mono">${step.true_value.toPrecision(10)}</td>
                <td class="py-2 text-danger font-mono">${step.error.toExponential(2)}</td>
            </tr>
        `;
    });

    html += `</tbody></table>`;
    document.getElementById('propResults').innerHTML = html;
}

// --- Precision Page Logic ---
async function runPrecisionComp() {
    const value = document.getElementById('precValInput').value;
    const data = await fetchData('/api/precision', { value });
    if (!data) return;

    const tableHtml = `
        <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
            ${Object.entries(data.comparison).map(([key, val]) => `
                <div class="result-card" style="border-left-color: ${key === 'float16' ? '#ff4444' : (key === 'float32' ? '#ffbb33' : '#00ffcc')}">
                    <h3 class="uppercase text-sm mb-2">${key}</h3>
                    <p class="text-xl font-bold font-mono">${val.repr}</p>
                    <p class="text-xs text-muted mt-2">Error: ${val.error.toExponential(4)}</p>
                    <p class="text-xs text-muted">Epsilon: ${val.eps.toExponential(4)}</p>
                </div>
            `).join('')}
        </div>
    `;
    document.getElementById('precResults').innerHTML = tableHtml;
    
    // PI Test
    const pi = data.pi_test;
    document.getElementById('piResults').innerHTML = `
        <div class="mt-6 p-4 bg-black/40 rounded border border-glass">
            <p><strong>π Multi-Precision Test:</strong></p>
            <ul class="mt-2 text-sm">
                <li>Float16: ${pi.float16} (Err: ${pi.errors.f16.toExponential(2)})</li>
                <li>Float32: ${pi.float32} (Err: ${pi.errors.f32.toExponential(2)})</li>
                <li>Float64: ${pi.float64} (Err: ${pi.errors.f64.toExponential(2)})</li>
            </ul>
        </div>
    `;
}

// --- Realworld Page Logic ---
async function runFinanceSim() {
    const principal = document.getElementById('finPrincipal').value;
    const rate = document.getElementById('finRate').value;
    const years = document.getElementById('finYears').value;
    
    const data = await fetchData('/api/realworld/finance', { principal, rate, years });
    if (!data) return;

    document.getElementById('finResults').innerHTML = `
        <div class="result-card">
            <h4>Simulation Drift Analysis</h4>
            <p class="mt-2">Truth (Decimal): $${data.truth_result.toLocaleString()}</p>
            <p>Float64: $${data.float64_result.toLocaleString()} (Loss: $${data.drift_64.toFixed(8)})</p>
            <p class="text-danger">Float32: $${data.float32_result.toLocaleString()} (Loss: $${data.drift_32.toFixed(4)})</p>
        </div>
    `;
}

async function runPhysicsSim() {
    const pos = document.getElementById('phyPos').value;
    const dt = document.getElementById('phyDt').value;
    
    const data = await fetchData('/api/realworld/physics', { pos, dt, steps: 500 });
    if (!data) return;

    // We'll just show the divergence point or final states
    const f16_final = data.path_16[data.path_16.length-1].x;
    const f64_final = data.path_64[data.path_64.length-1].x;

    document.getElementById('phyResults').innerHTML = `
        <div class="result-card" style="border-left-color: var(--accent-secondary)">
            <h4>Euler Method Divergence (after 500 steps)</h4>
            <p>Float16 Final State: ${f16_final.toFixed(4)}</p>
            <p>Float64 Final State: ${f64_final.toFixed(4)}</p>
            <p class="text-sm text-muted mt-2">Divergence: ${Math.abs(f16_final - f64_final).toFixed(4)} units</p>
        </div>
    `;
}
