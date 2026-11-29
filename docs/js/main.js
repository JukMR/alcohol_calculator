/**
 * Main JavaScript for the Alcohol Calculator web interface.
 */

// DOM elements
const calculatorForm = document.getElementById('calculatorForm');
const inputValue = document.getElementById('inputValue');
const inputLabel = document.getElementById('inputLabel');
const inputUnit = document.getElementById('inputUnit');
const inputError = document.getElementById('inputError');
const resultsSection = document.getElementById('resultsSection');
const resetBtn = document.getElementById('resetBtn');
const modeRadios = document.querySelectorAll('input[name="calculationMode"]');

// Result display elements
const alcoholMlDisplay = document.getElementById('alcoholMl');
const alcoholGramsDisplay = document.getElementById('alcoholGrams');
const waterMlDisplay = document.getElementById('waterMl');
const waterMassDisplay = document.getElementById('waterMass');
const totalResultDisplay = document.getElementById('totalResult');
const totalMassResultDisplay = document.getElementById('totalMassResult');
const mixAlcoholBar = document.getElementById('mixAlcoholBar');
const mixWaterBar = document.getElementById('mixWaterBar');
const mixAlcoholPct = document.getElementById('mixAlcoholPct');
const mixWaterPct = document.getElementById('mixWaterPct');

const numberFormatter = new Intl.NumberFormat(undefined, {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2
});

// Labels and units for each calculation mode
const modeConfig = {
    totalVolume: {
        label: 'Total volume of 70% alcohol',
        unit: 'ml',
        placeholder: '500'
    },
    totalMass: {
        label: 'Total mass of 70% alcohol',
        unit: 'g',
        placeholder: '100'
    },
    alcoholMass: {
        label: 'Available 96% alcohol mass',
        unit: 'g',
        placeholder: '100'
    },
    alcoholVolume: {
        label: 'Available 96% alcohol volume',
        unit: 'ml',
        placeholder: '125'
    },
    waterMass: {
        label: 'Available water mass',
        unit: 'g',
        placeholder: '30'
    }
};

document.addEventListener('DOMContentLoaded', function () {
    modeRadios.forEach(radio => {
        radio.addEventListener('change', () => updateInputLabel());
    });

    calculatorForm.addEventListener('submit', function (event) {
        event.preventDefault();
        calculate();
    });

    inputValue.addEventListener('input', function () {
        clearError();
        hideResults();
    });
    resetBtn.addEventListener('click', clearResults);

    updateInputLabel({ focus: false });
});

function getSelectedMode() {
    return document.querySelector('input[name="calculationMode"]:checked').value;
}

function updateInputLabel({ focus = true } = {}) {
    const selectedMode = getSelectedMode();
    const config = modeConfig[selectedMode];

    inputLabel.textContent = config.label;
    inputUnit.textContent = config.unit;
    inputValue.placeholder = config.placeholder;

    // Results belong to the previous mode, so hide them.
    hideResults();

    if (focus) {
        inputValue.focus();
    }
}

function calculate() {
    const rawValue = inputValue.value.trim();
    const value = Number(rawValue);
    const selectedMode = getSelectedMode();

    if (rawValue === '' || !Number.isFinite(value) || value <= 0) {
        showError('Enter a positive number to calculate.');
        return;
    }

    clearError();

    try {
        let results;

        switch (selectedMode) {
            case 'totalVolume':
                results = window.AlcoholCalculator.Handler.handleTotalVolume(value);
                break;
            case 'totalMass':
                results = window.AlcoholCalculator.Handler.handleTotalGrams(value);
                break;
            case 'alcoholMass':
                results = window.AlcoholCalculator.Handler.handleAlcoholMass(value);
                break;
            case 'alcoholVolume':
                results = window.AlcoholCalculator.Handler.handleAlcoholVolume(value);
                break;
            case 'waterMass':
                results = window.AlcoholCalculator.Handler.handleWaterMass(value);
                break;
            default:
                throw new Error('Invalid calculation mode');
        }

        displayResults(results);
    } catch (error) {
        showError('Calculation failed: ' + error.message);
        console.error('Calculation error:', error);
    }
}

function displayResults(results) {
    const formatNumber = value => numberFormatter.format(value);

    alcoholMlDisplay.textContent = formatNumber(results.alcoholMl);
    alcoholGramsDisplay.textContent = formatNumber(results.alcoholGrams);
    waterMlDisplay.textContent = formatNumber(results.waterMl);
    waterMassDisplay.textContent = formatNumber(results.waterMass);

    const totalMl = results.alcoholMl + results.waterMl;
    const totalGrams = results.alcoholGrams + results.waterMass;

    totalResultDisplay.textContent = formatNumber(totalMl);
    totalMassResultDisplay.textContent = formatNumber(totalGrams);

    updateMixRatio(results.alcoholMl, results.waterMl);

    resultsSection.hidden = false;
    resultsSection.classList.remove('is-visible');
    void resultsSection.offsetWidth; // restart the entrance animation
    resultsSection.classList.add('is-visible');

    const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    resultsSection.scrollIntoView({
        behavior: prefersReducedMotion ? 'auto' : 'smooth',
        block: 'nearest'
    });
}

function updateMixRatio(alcoholMl, waterMl) {
    const totalMl = alcoholMl + waterMl;
    const alcoholShare = totalMl > 0 ? (alcoholMl / totalMl) * 100 : 0;
    const waterShare = 100 - alcoholShare;

    mixAlcoholBar.style.width = alcoholShare + '%';
    mixWaterBar.style.width = waterShare + '%';
    mixAlcoholPct.textContent = Math.round(alcoholShare) + '%';
    mixWaterPct.textContent = Math.round(waterShare) + '%';
}

function showError(message) {
    hideResults();
    inputError.textContent = message;
    inputError.hidden = false;
    inputValue.setAttribute('aria-invalid', 'true');
    inputValue.focus();
}

function clearError() {
    inputError.hidden = true;
    inputError.textContent = '';
    inputValue.removeAttribute('aria-invalid');
}

function hideResults() {
    resultsSection.hidden = true;
    resultsSection.classList.remove('is-visible');
}

function clearResults() {
    hideResults();
    inputValue.value = '';
    clearError();
    inputValue.focus();
}

// Export functions for potential external use
window.CalculatorUI = {
    calculate,
    clearResults,
    updateInputLabel
};
