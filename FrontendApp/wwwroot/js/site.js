// Please see documentation at https://learn.microsoft.com/aspnet/core/client-side/bundling-and-minification
// for details on configuring this project to bundle and minify static web assets.

// Write your JavaScript code.

// Temperature Range Sliders
const tempFromSlider = document.getElementById('tempFromSlider');
const tempToSlider = document.getElementById('tempToSlider');
const tempFromInput = document.getElementById('tempFromInput');
const tempToInput = document.getElementById('tempToInput');

if (tempFromSlider && tempToSlider) {
    fillSlider(tempFromSlider, tempToSlider, '#C6C6C6', '#25daa5', tempToSlider);
    setToggleAccessible(tempToSlider);

    tempFromSlider.oninput = function () {
        controlFromSlider(tempFromSlider, tempToSlider, tempFromInput, tempToInput, '#C6C6C6', '#25daa5', this);
    };
    tempToSlider.oninput = function () {
        controlToSlider(tempFromSlider, tempToSlider, tempFromInput, tempToInput, '#C6C6C6', '#25daa5', this);
    };
    tempFromInput.oninput = function () {
        controlFromInput(tempFromSlider, tempFromInput, tempToInput, tempToSlider);
    };
    tempToInput.oninput = function () {
        controlToInput(tempToSlider, tempFromInput, tempToInput, tempFromSlider);
    };
}

// Humidity Range Sliders
const humidityFromSlider = document.getElementById('humidityFromSlider');
const humidityToSlider = document.getElementById('humidityToSlider');
const humidityFromInput = document.getElementById('humidityFromInput');
const humidityToInput = document.getElementById('humidityToInput');

if (humidityFromSlider && humidityToSlider) {
    fillSlider(humidityFromSlider, humidityToSlider, '#C6C6C6', '#25daa5', humidityToSlider);
    setToggleAccessible(humidityToSlider);

    humidityFromSlider.oninput = function () {
        controlFromSlider(humidityFromSlider, humidityToSlider, humidityFromInput, humidityToInput, '#C6C6C6', '#25daa5', this);
    };
    humidityToSlider.oninput = function () {
        controlToSlider(humidityFromSlider, humidityToSlider, humidityFromInput, humidityToInput, '#C6C6C6', '#25daa5', this);
    };
    humidityFromInput.oninput = function () {
        controlFromInput(humidityFromSlider, humidityFromInput, humidityToInput, humidityToSlider);
    };
    humidityToInput.oninput = function () {
        controlToInput(humidityToSlider, humidityFromInput, humidityToInput, humidityFromSlider);
    };
}

// Rainfall Range Sliders
const rainFromSlider = document.getElementById('rainFromSlider');
const rainToSlider = document.getElementById('rainToSlider');
const rainFromInput = document.getElementById('rainFromInput');
const rainToInput = document.getElementById('rainToInput');

if (rainFromSlider && rainToSlider) {
    fillSlider(rainFromSlider, rainToSlider, '#C6C6C6', '#25daa5', rainToSlider);
    setToggleAccessible(rainToSlider);

    rainFromSlider.oninput = function () {
        controlFromSlider(rainFromSlider, rainToSlider, rainFromInput, rainToInput, '#C6C6C6', '#25daa5', this);
    };
    rainToSlider.oninput = function () {
        controlToSlider(rainFromSlider, rainToSlider, rainFromInput, rainToInput, '#C6C6C6', '#25daa5', this);
    };
    rainFromInput.oninput = function () {
        controlFromInput(rainFromSlider, rainFromInput, rainToInput, rainToSlider);
    };
    rainToInput.oninput = function () {
        controlToInput(rainToSlider, rainFromInput, rainToInput, rainFromSlider);
    };
}

// Helper functions for range sliders
function controlFromSlider(fromSlider, toSlider, fromInput, toInput, fillColor, rangeColor, controlSlider) {
    const [from, to] = getParsed(fromSlider, toSlider);
    fillSlider(fromSlider, toSlider, fillColor, rangeColor, toSlider);
    if (from > to) {
        fromSlider.value = to;
        fromInput.value = to;
    } else {
        fromInput.value = from;
    }
}

function controlToSlider(fromSlider, toSlider, fromInput, toInput, fillColor, rangeColor, controlSlider) {
    const [from, to] = getParsed(fromSlider, toSlider);
    fillSlider(fromSlider, toSlider, fillColor, rangeColor, toSlider);
    setToggleAccessible(toSlider);
    if (from <= to) {
        toSlider.value = to;
        toInput.value = to;
    } else {
        toInput.value = from;
    }
}

function controlFromInput(fromSlider, fromInput, toInput, toSlider) {
    const [from, to] = getParsed(fromSlider, toSlider);
    const newFrom = Math.min(from, to);
    fromSlider.value = newFrom;
    fromInput.value = newFrom;
}

function controlToInput(toSlider, fromInput, toInput, fromSlider) {
    const [from, to] = getParsed(fromSlider, toSlider);
    const newTo = Math.max(from, to);
    toSlider.value = newTo;
    toInput.value = newTo;
}

function getParsed(currentFrom, currentTo) {
    const from = parseInt(currentFrom.value, 10);
    const to = parseInt(currentTo.value, 10);
    return [from, to];
}

function fillSlider(from, to, sliderColor, rangeColor, controlSlider) {
    const rangeDistance = to.max - to.min;
    const fromPosition = from.value - to.min;
    const toPosition = to.value - to.min;
    controlSlider.style.background = `linear-gradient(
      to right,
      ${sliderColor} 0%,
      ${sliderColor} ${(fromPosition)/(rangeDistance)*100}%,
      ${rangeColor} ${((fromPosition)/(rangeDistance))*100}%,
      ${rangeColor} ${(toPosition)/(rangeDistance)*100}%,
      ${sliderColor} ${(toPosition)/(rangeDistance)*100}%,
      ${sliderColor} 100%)`;
}

function setToggleAccessible(currentTarget) {
    const toSlider = currentTarget;
    if (Number(toSlider.value) <= Number(toSlider.min)) {
        toSlider.style.top = `${(Number(toSlider.value) - Number(toSlider.min)) * 100 / (Number(toSlider.max) - Number(toSlider.min))}%`;
        toSlider.style.backgroundSize = `${(Number(toSlider.value) - Number(toSlider.min)) * 100 / (Number(toSlider.max) - Number(toSlider.min))}% 100%`;
    }
}

// Export to Excel functionality
document.addEventListener('DOMContentLoaded', function() {
    const exportButton = document.getElementById('exportToExcel');
    if (exportButton) {
        exportButton.addEventListener('click', function() {
            // Get current filter values
            const filters = {
                TempMin: parseFloat(document.getElementById('tempFromInput').value) || 0,
                TempMax: parseFloat(document.getElementById('tempToInput').value) || 50,
                HumidityMin: parseFloat(document.getElementById('humidityFromInput').value) || 0,
                HumidityMax: parseFloat(document.getElementById('humidityToInput').value) || 100,
                RainfallMin: parseFloat(document.getElementById('rainFromInput').value) || 0,
                RainfallMax: parseFloat(document.getElementById('rainToInput').value) || 200
            };

            // Send export request
            fetch('/Index?handler=ExportToExcel', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'RequestVerificationToken': document.querySelector('input[name="__RequestVerificationToken"]').value
                },
                body: JSON.stringify(filters)
            })
            .then(response => response.blob())
            .then(blob => {
                const url = window.URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.href = url;
                a.download = 'icrisat_data.xlsx';
                document.body.appendChild(a);
                a.click();
                window.URL.revokeObjectURL(url);
                document.body.removeChild(a);
            })
            .catch(error => {
                console.error('Export failed:', error);
                alert('Export failed. Please try again.');
            });
        });
    }
});
