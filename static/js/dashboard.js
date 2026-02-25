/**
 * Dashboard JavaScript — Chart.js visualizations and stat loading
 * Fetches data from /api/dashboard-stats and renders interactive charts
 */

document.addEventListener('DOMContentLoaded', () => {
    loadDashboardData();
});

// Chart.js global defaults for dark theme
Chart.defaults.color = '#94a3b8';
Chart.defaults.borderColor = 'rgba(255, 255, 255, 0.06)';
Chart.defaults.font.family = "'Inter', sans-serif";

async function loadDashboardData() {
    try {
        const response = await fetch('/api/dashboard-stats');
        const data = await response.json();

        // Update stat cards with smooth counter animation
        animateCounter('total-employees', data.total_employees);
        animateCounter('active-employees', data.active_count);
        animateCounter('attrition-count', data.attrition_count);
        animateCounter('attrition-rate', data.attrition_rate, '%');

        // Render charts
        renderDepartmentChart(data.department_data);
        renderAttritionPieChart(data.active_count, data.attrition_count);
        renderSatisfactionChart(data.satisfaction_data);

    } catch (error) {
        console.error('Failed to load dashboard data:', error);
        // Show placeholder data for demo
        document.getElementById('total-employees').textContent = '1,470';
        document.getElementById('active-employees').textContent = '1,233';
        document.getElementById('attrition-count').textContent = '237';
        document.getElementById('attrition-rate').textContent = '16.1%';

        renderDemoCharts();
    }
}

/**
 * Smooth number counter animation
 */
function animateCounter(elementId, target, suffix = '') {
    const element = document.getElementById(elementId);
    if (!element) return;

    const duration = 1500;
    const start = performance.now();

    function update(currentTime) {
        const elapsed = currentTime - start;
        const progress = Math.min(elapsed / duration, 1);
        const eased = 1 - Math.pow(1 - progress, 3); // ease-out cubic

        const current = Math.round(target * eased);
        element.textContent = current.toLocaleString() + suffix;

        if (progress < 1) {
            requestAnimationFrame(update);
        }
    }

    requestAnimationFrame(update);
}

/**
 * Department-wise Attrition Bar Chart
 */
function renderDepartmentChart(data) {
    const ctx = document.getElementById('departmentChart');
    if (!ctx) return;

    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: data.labels,
            datasets: [
                {
                    label: 'Total Employees',
                    data: data.total,
                    backgroundColor: 'rgba(99, 102, 241, 0.6)',
                    borderColor: 'rgba(99, 102, 241, 1)',
                    borderWidth: 1,
                    borderRadius: 6,
                },
                {
                    label: 'Attrition',
                    data: data.attrition,
                    backgroundColor: 'rgba(239, 68, 68, 0.6)',
                    borderColor: 'rgba(239, 68, 68, 1)',
                    borderWidth: 1,
                    borderRadius: 6,
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'top',
                    labels: { padding: 20, usePointStyle: true, pointStyle: 'circle' }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: { color: 'rgba(255,255,255,0.04)' }
                },
                x: {
                    grid: { display: false }
                }
            }
        }
    });
}

/**
 * Attrition Distribution Doughnut Chart
 */
function renderAttritionPieChart(active, attrition) {
    const ctx = document.getElementById('attritionPieChart');
    if (!ctx) return;

    new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['Active', 'Left'],
            datasets: [{
                data: [active, attrition],
                backgroundColor: [
                    'rgba(16, 185, 129, 0.7)',
                    'rgba(239, 68, 68, 0.7)'
                ],
                borderColor: [
                    'rgba(16, 185, 129, 1)',
                    'rgba(239, 68, 68, 1)'
                ],
                borderWidth: 2,
                hoverOffset: 10
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: '65%',
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: { padding: 20, usePointStyle: true, pointStyle: 'circle' }
                }
            }
        }
    });
}

/**
 * Job Satisfaction Polar Area Chart
 */
function renderSatisfactionChart(data) {
    const ctx = document.getElementById('satisfactionChart');
    if (!ctx) return;

    new Chart(ctx, {
        type: 'polarArea',
        data: {
            labels: data.labels,
            datasets: [{
                data: data.values,
                backgroundColor: [
                    'rgba(239, 68, 68, 0.5)',
                    'rgba(245, 158, 11, 0.5)',
                    'rgba(99, 102, 241, 0.5)',
                    'rgba(16, 185, 129, 0.5)'
                ],
                borderColor: [
                    'rgba(239, 68, 68, 1)',
                    'rgba(245, 158, 11, 1)',
                    'rgba(99, 102, 241, 1)',
                    'rgba(16, 185, 129, 1)'
                ],
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: { padding: 16, usePointStyle: true, pointStyle: 'circle' }
                }
            },
            scales: {
                r: {
                    grid: { color: 'rgba(255,255,255,0.06)' }
                }
            }
        }
    });
}

/**
 * Demo charts when API is not available
 */
function renderDemoCharts() {
    renderDepartmentChart({
        labels: ['Sales', 'R&D', 'Human Resources'],
        total: [446, 961, 63],
        attrition: [92, 133, 12]
    });

    renderAttritionPieChart(1233, 237);

    renderSatisfactionChart({
        labels: ['Level 1', 'Level 2', 'Level 3', 'Level 4'],
        values: [289, 280, 442, 459]
    });
}
