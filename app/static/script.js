document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('analyzeForm');
    const analyzeBtn = document.getElementById('analyzeBtn');
    const reviewInput = document.getElementById('reviewInput');
    const loading = document.getElementById('loading');
    const results = document.getElementById('results');

    // Default data to input for easier testing
    if (!reviewInput.value) {
        reviewInput.value = JSON.stringify([
            { id: "1", text: "I absolutely love this product! The quality is amazing and delivery was fast.", rating: 5 },
            { id: "2", text: "Terrible experience. The item came broken and support was unhelpful.", rating: 1 },
            { id: "3", text: "Terrible experience. The item came broken and support was unhelpful.", rating: 1 },
            { id: "4", text: "It's okay, does what it says but a bit pricey for the value.", rating: 3 },
            { id: "5", text: "The fabric feels very cheap, not like the photos.", rating: 2 },
            { id: "6", text: "Best purchase I've made all year!", rating: 5 }
        ], null, 2);
    }

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        // UI Reset
        results.classList.add('d-none');
        loading.classList.remove('d-none');
        analyzeBtn.disabled = true;

        try {
            const rawText = reviewInput.value;
            let reviews;

            try {
                reviews = JSON.parse(rawText);
            } catch (err) {
                throw new Error("Invalid JSON format. Please ensure it is a valid list of objects.");
            }

            if (!Array.isArray(reviews)) {
                throw new Error("Input must be a JSON array.");
            }

            const response = await fetch('/api/v1/analyze', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ reviews })
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.detail || "API request failed");
            }

            const data = await response.json();
            renderResults(data);

        } catch (error) {
            showError(error.message);
        } finally {
            loading.classList.add('d-none');
            analyzeBtn.disabled = false;
        }
    });

    function renderResults(data) {
        results.classList.remove('d-none');

        // 1. Risk Score
        const risk = data.risk_assessment.risk_score;
        const riskScoreEl = document.getElementById('riskScore');
        const riskBar = document.getElementById('riskBar');
        const riskLabel = document.getElementById('riskLabel');

        riskScoreEl.textContent = risk.toFixed(1);
        const riskPercent = (risk / 10) * 100;
        riskBar.style.width = `${riskPercent}%`;

        if (risk < 3) {
            riskBar.className = 'progress-bar bg-success';
            riskLabel.className = 'badge rounded-pill bg-success-subtle text-success border border-success-subtle mt-1';
            riskLabel.textContent = 'Low Risk';
        } else if (risk < 7) {
            riskBar.className = 'progress-bar bg-warning';
            riskLabel.className = 'badge rounded-pill bg-warning-subtle text-warning border border-warning-subtle mt-1';
            riskLabel.textContent = 'Medium Risk';
        } else {
            riskBar.className = 'progress-bar bg-danger';
            riskLabel.className = 'badge rounded-pill bg-danger-subtle text-danger border border-danger-subtle mt-1';
            riskLabel.textContent = 'High Risk';
        }

        // 2. Reliability
        const reliability = data.risk_assessment.reliability_score;
        document.getElementById('reliabilityScore').textContent = reliability.toFixed(0) + '%';

        // 3. Summary
        document.getElementById('aiSummary').textContent = data.ai_summary;

        // 4. Topics
        const topicsContainer = document.getElementById('topicsContainer');
        topicsContainer.innerHTML = '';
        data.analysis.topics.forEach(topic => {
            const span = document.createElement('span');
            span.className = 'topic-badge';
            span.textContent = topic.name;
            topicsContainer.appendChild(span);
        });

        // 5. Anomalies
        const anomaliesList = document.getElementById('anomaliesList');
        anomaliesList.innerHTML = '';
        if (data.anomalies && data.anomalies.length > 0) {
            data.anomalies.forEach(a => {
                const li = document.createElement('li');
                li.className = 'list-group-item list-group-item-warning d-flex justify-content-between align-items-center';
                li.innerHTML = `
                    <div>
                        <span class="fw-bold small d-block">Review ID: ${a.review_id}</span>
                        <span>${a.reason}</span>
                    </div>
                    <span class="badge bg-danger rounded-pill">Anomaly</span>
                `;
                anomaliesList.appendChild(li);
            });
        } else {
            anomaliesList.innerHTML = '<li class="list-group-item text-muted small fst-italic ps-0">No anomalies detected.</li>';
        }
    }

    function showError(msg) {
        const toastEl = document.getElementById('errorToast');
        document.getElementById('errorMessage').textContent = msg;
        const toast = new bootstrap.Toast(toastEl);
        toast.show();
    }
});
