/**
 * Prediction Form — Client-side enhancements
 */

document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('prediction-form');
    if (!form) return;

    // Add loading state to submit button
    form.addEventListener('submit', () => {
        const btn = document.getElementById('predict-btn');
        if (btn) {
            btn.innerHTML = '⏳ Analyzing...';
            btn.disabled = true;
            btn.style.opacity = '0.7';
        }
    });

    // Smooth scroll to result on page load if result exists
    const result = document.getElementById('prediction-result');
    if (result) {
        setTimeout(() => {
            result.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }, 300);
    }
});
