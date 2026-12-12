/**
 * SmartTrip – Tourist Itinerary Planner
 * Client-side validation, live preview, save & download
 */

document.addEventListener('DOMContentLoaded', () => {
    initAuth();
    initMobileMenu();
    initRegisterForm();
    initLoginForm();
    initPlannerForm();
    initDestinationLinks();
    initStaticResultPage();
    initResultPage();
});

/* ===== Mobile Navigation ===== */
function initMobileMenu() {
    const toggle = document.querySelector('.menu-toggle');
    const navLinks = document.querySelector('.nav-links');

    if (toggle && navLinks) {
        toggle.addEventListener('click', () => {
            navLinks.classList.toggle('open');
        });
    }
}

/* ===== Destination pre-fill from URL ===== */
function initDestinationLinks() {
    const params = new URLSearchParams(window.location.search);
    const dest = params.get('dest');
    const select = document.getElementById('destination');

    if (dest && select) {
        select.value = dest;
        updatePreview();
    }
}

/* ===== Planner Form ===== */
function initPlannerForm() {
    const form = document.getElementById('tripForm');
    if (!form) return;

    const destination = document.getElementById('destination');
    const days = document.getElementById('days');
    const budget = document.getElementById('budget');
    const interests = form.querySelectorAll('input[name="interests"]');

    [destination, days, budget].forEach(el => {
        if (el) el.addEventListener('input', updatePreview);
        if (el) el.addEventListener('change', updatePreview);
    });

    interests.forEach(cb => cb.addEventListener('change', updatePreview));

    form.addEventListener('submit', (e) => {
        e.preventDefault();

        if (!validateForm()) {
            return;
        }

        const submitBtn = document.getElementById('submitBtn');
        const btnText = submitBtn.querySelector('.btn-text');
        const btnLoader = submitBtn.querySelector('.btn-loader');

        if (btnText && btnLoader) {
            btnText.classList.add('hidden');
            btnLoader.classList.remove('hidden');
            submitBtn.disabled = true;
        }

        const destination = document.getElementById('destination').value;
        const days = parseInt(document.getElementById('days').value, 10);
        const budget = parseFloat(document.getElementById('budget').value);
        const interests = Array.from(document.querySelectorAll('input[name="interests"]:checked'))
            .map(cb => cb.value);

        const trip = generateItinerary(destination, days, budget, interests);
        const user = getCurrentUser();
        if (user) {
            trip.travelerName = user.name;
            trip.travelerEmail = user.email;
        }
        sessionStorage.setItem('smarttrip_result', JSON.stringify(trip));

        setTimeout(() => {
            window.location.href = 'result.html';
        }, 600);
    });

    updatePreview();
}

function validateForm() {
    let valid = true;

    const destination = document.getElementById('destination');
    const days = document.getElementById('days');
    const budget = document.getElementById('budget');
    const interests = document.querySelectorAll('input[name="interests"]:checked');

    clearErrors();

    if (!destination.value) {
        showError('destError', 'Please select a destination');
        valid = false;
    }

    const daysVal = parseInt(days.value, 10);
    if (isNaN(daysVal) || daysVal < 1 || daysVal > 14) {
        showError('daysError', 'Days must be between 1 and 14');
        valid = false;
    }

    const budgetVal = parseFloat(budget.value);
    if (isNaN(budgetVal) || budgetVal < 1000) {
        showError('budgetError', 'Minimum budget is ₹1,000');
        valid = false;
    }

    if (interests.length === 0) {
        showError('interestError', 'Select at least one interest');
        valid = false;
    }

    return valid;
}

function clearErrors() {
    ['destError', 'daysError', 'budgetError', 'interestError'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.textContent = '';
    });
}

function showError(id, message) {
    const el = document.getElementById(id);
    if (el) el.textContent = message;
}

function updatePreview() {
    const destEl = document.getElementById('previewDest');
    const daysEl = document.getElementById('previewDays');
    const budgetEl = document.getElementById('previewBudget');
    const interestsEl = document.getElementById('previewInterests');

    if (!destEl) return;

    const destination = document.getElementById('destination');
    const days = document.getElementById('days');
    const budget = document.getElementById('budget');
    const checked = document.querySelectorAll('input[name="interests"]:checked');

    destEl.textContent = destination.value || '—';
    daysEl.textContent = days.value ? `${days.value} day${days.value > 1 ? 's' : ''}` : '—';
    budgetEl.textContent = budget.value ? `₹${Number(budget.value).toLocaleString('en-IN')}` : '—';

    const interestLabels = Array.from(checked).map(cb => cb.value);
    interestsEl.textContent = interestLabels.length ? interestLabels.join(', ') : '—';
}

/* ===== Static Result Page (result.html) ===== */
function initStaticResultPage() {
    const container = document.getElementById('resultContent');
    if (!container) return;

    if (!isLoggedIn()) {
        requireAuth();
        return;
    }

    const raw = sessionStorage.getItem('smarttrip_result');
    if (!raw) {
        window.location.href = 'planner.html';
        return;
    }

    window.tripData = JSON.parse(raw);
    container.innerHTML = renderResultHTML(window.tripData);
}

function renderResultHTML(data) {
    const travelerLine = data.travelerName
        ? `<p class="result-traveler">Prepared for <strong>${data.travelerName}</strong></p>`
        : '';

    const dayCards = data.dayPlans.map(day => `
        <div class="day-card">
            <div class="day-badge">Day ${day.day}</div>
            <ul class="place-list">
                ${day.places.map(place => `<li><span class="place-icon">📍</span> ${place}</li>`).join('')}
            </ul>
        </div>
    `).join('');

    const costRows = Object.entries(data.costs).map(([key, val]) => {
        const isTotal = key === 'Total';
        return `<tr class="${isTotal ? 'total-row' : ''}">
            <td>${key}</td>
            <td>₹${Number(val).toLocaleString('en-IN')}</td>
        </tr>`;
    }).join('');

    return `
        <div class="result-header">
            <p class="result-tag">Your personalized plan is ready!</p>
            <h1>Trip to <span class="highlight">${data.destination}</span></h1>
            ${travelerLine}
            <div class="result-meta">
                <span>📅 ${data.days} Days</span>
                <span>💰 Budget: ₹${Number(data.budget).toLocaleString('en-IN')}</span>
                <span>❤️ ${data.interests}</span>
            </div>
        </div>

        <section class="itinerary-section">
            <h2 class="section-title">Day-wise Itinerary</h2>
            <div class="itinerary-grid">${dayCards}</div>
        </section>

        <div class="result-details">
            <section class="hotel-section">
                <h2 class="section-title">Hotel Recommendation</h2>
                <div class="hotel-card">
                    <span class="hotel-icon">🏨</span>
                    <p>${data.hotel}</p>
                </div>
            </section>

            <section class="cost-section">
                <h2 class="section-title">Estimated Cost</h2>
                <div class="cost-table">
                    <table>
                        <thead>
                            <tr><th>Item</th><th>Cost</th></tr>
                        </thead>
                        <tbody>${costRows}</tbody>
                    </table>
                </div>
            </section>
        </div>

        <div class="result-actions">
            <button type="button" class="btn btn-primary" id="saveBtn">❤️ Save Itinerary</button>
            <button type="button" class="btn btn-outline" id="downloadBtn">📄 Download Plan</button>
            <button type="button" class="btn btn-outline" id="printBtn">🖨️ Print</button>
            <a href="planner.html" class="btn btn-secondary">Plan Another Trip</a>
        </div>
    `;
}

/* ===== Result Page: Save & Download ===== */
function initResultPage() {
    if (typeof tripData === 'undefined') return;

    document.addEventListener('click', (e) => {
        if (e.target.id === 'saveBtn' || e.target.closest('#saveBtn')) {
            saveItinerary();
        }
        if (e.target.id === 'downloadBtn' || e.target.closest('#downloadBtn')) {
            downloadItinerary();
        }
        if (e.target.id === 'printBtn' || e.target.closest('#printBtn')) {
            window.print();
        }
    });
}

function saveItinerary() {
    const user = getCurrentUser();
    const storageKey = user ? `smarttrip_favorites_${user.email}` : 'smarttrip_favorites';
    const saved = JSON.parse(localStorage.getItem(storageKey) || '[]');
    const entry = {
        ...tripData,
        savedAt: new Date().toISOString()
    };

    const exists = saved.some(s =>
        s.destination === tripData.destination &&
        s.days === tripData.days &&
        s.interests === tripData.interests
    );

    if (!exists) {
        saved.push(entry);
        localStorage.setItem(storageKey, JSON.stringify(saved));
    }

    showToast('Itinerary saved to favorites!');
}

function downloadItinerary() {
    let text = `SMARTTRIP – TOURIST ITINERARY PLANNER\n`;
    text += `${'='.repeat(45)}\n\n`;
    text += `Destination: ${tripData.destination}\n`;
    text += `Duration: ${tripData.days} days\n`;
    text += `Budget: ₹${tripData.budget.toLocaleString('en-IN')}\n`;
    text += `Interests: ${tripData.interests}\n\n`;

    text += `DAY-WISE ITINERARY\n${'-'.repeat(30)}\n`;
    tripData.dayPlans.forEach(day => {
        text += `\nDay ${day.day}:\n`;
        day.places.forEach(place => {
            text += `  • ${place}\n`;
        });
    });

    text += `\nHOTEL RECOMMENDATION\n${'-'.repeat(30)}\n`;
    text += `${tripData.hotel}\n\n`;

    text += `ESTIMATED COST\n${'-'.repeat(30)}\n`;
    Object.entries(tripData.costs).forEach(([key, val]) => {
        text += `${key}: ₹${val.toLocaleString('en-IN')}\n`;
    });

    text += `\nGenerated by SmartTrip – Tourist Itinerary Planner`;

    const blob = new Blob([text], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `SmartTrip_${tripData.destination}_${tripData.days}days.txt`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}

function showToast(message) {
    const toast = document.getElementById('saveToast');
    if (!toast) return;

    toast.textContent = message;
    toast.classList.remove('hidden');

    setTimeout(() => {
        toast.classList.add('hidden');
    }, 3000);
}
