/**
 * Main JavaScript file for the Alcohol Calculator web interface
 */

// DOM Elements
const inputValue = document.getElementById('inputValue');
const inputLabel = document.getElementById('inputLabel');
const resultsSection = document.getElementById('resultsSection');
const modeRadios = document.querySelectorAll('input[name="calculationMode"]');

// Result display elements
const alcoholMlDisplay = document.getElementById('alcoholMl');
const alcoholGramsDisplay = document.getElementById('alcoholGrams');
const waterMlDisplay = document.getElementById('waterMl');
const waterMassDisplay = document.getElementById('waterMass');
const totalResultDisplay = document.getElementById('totalResult');

// Labels for different calculation modes
const modeLabels = {
    totalVolume: 'Enter total volume (ml):',
    totalMass: 'Enter total mass (g):',
    alcoholMass: 'Enter available 96% alcohol mass (g):',
    alcoholVolume: 'Enter available 96% alcohol volume (ml):',
    waterMass: 'Enter available water mass (g):'
};

// Initialize event listeners
document.addEventListener('DOMContentLoaded', function() {
    // Mode selection change
    modeRadios.forEach(radio => {
        radio.addEventListener('change', updateInputLabel);
    });

    // Enter key support
    inputValue.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            calculate();
        }
    });

    // Initialize with default mode
    updateInputLabel();
});

function updateInputLabel() {
    const selectedMode = document.querySelector('input[name="calculationMode"]:checked').value;
    inputLabel.textContent = modeLabels[selectedMode];
    inputValue.placeholder = selectedMode === 'totalVolume' ? '500' : '100';

    // Clear previous results
    resultsSection.style.display = 'none';
    inputValue.focus();
}

function calculate() {
    const value = parseFloat(inputValue.value);
    const selectedMode = document.querySelector('input[name="calculationMode"]:checked').value;

    // Validation
    if (isNaN(value) || value <= 0) {
        alert('Please enter a valid positive number');
        inputValue.focus();
        return;
    }

    try {
        let results;

        // Calculate based on selected mode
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

        // Display results
        displayResults(results, selectedMode, value);

    } catch (error) {
        alert('Calculation error: ' + error.message);
        console.error('Calculation error:', error);
    }
}

function displayResults(results, mode, inputValue) {
    // Format numbers to 2 decimal places
    const formatNumber = (num) => Number(num).toFixed(2);

    // Update result displays
    alcoholMlDisplay.textContent = formatNumber(results.alcoholMl);
    alcoholGramsDisplay.textContent = formatNumber(results.alcoholGrams);
    waterMlDisplay.textContent = formatNumber(results.waterMl);
    waterMassDisplay.textContent = formatNumber(results.waterMass);

    // Calculate and display total result
    let totalText = '';
    switch (mode) {
        case 'totalVolume':
            totalText = `${formatNumber(inputValue)} ml of 70% alcohol`;
            break;
        case 'totalMass':
            totalText = `${formatNumber(inputValue)} g of 70% alcohol`;
            break;
        case 'alcoholMass':
        case 'alcoholVolume':
        case 'waterMass':
            const totalMl = results.alcoholMl + results.waterMl;
            const totalGrams = results.alcoholGrams + results.waterMass;
            totalText = `${formatNumber(totalMl)} ml (${formatNumber(totalGrams)} g) of 70% alcohol`;
            break;
    }
    totalResultDisplay.textContent = totalText;

    // Show results section
    resultsSection.style.display = 'block';
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// Add some helper functions for better UX
function clearResults() {
    resultsSection.style.display = 'none';
    inputValue.value = '';
    inputValue.focus();
}

// Export functions for potential external use
window.CalculatorUI = {
    calculate,
    clearResults,
    updateInputLabel
};
