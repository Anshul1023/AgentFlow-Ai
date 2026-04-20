const form = document.getElementById("solver-form");
const results = document.getElementById("results");
const statusLabel = document.getElementById("status-label");
const submitButton = document.getElementById("submit-button");

const runSteps = [
  "Reading your problem",
  "Finding the main idea",
  "Turning it into simple steps",
  "Preparing your final plan",
];

function parseConstraints(value) {
  return value
    .split("\n")
    .map((line) => line.trim())
    .filter(Boolean);
}

function renderList(items) {
  return `<ul>${items.map((item) => `<li>${item}</li>`).join("")}</ul>`;
}

function renderRecommendations(items) {
  return `
    <div class="recommendation-list">
      ${items.map((item) => `<div class="recommendation-item">${item}</div>`).join("")}
    </div>
  `;
}

function renderRunState(activeIndex = 0) {
  results.classList.remove("empty");
  results.innerHTML = `
    <div class="result-block">
      <h3>Working on your plan</h3>
      <div class="simple-steps-grid">
        ${runSteps
          .map(
            (step, index) => `
              <div class="simple-step-card">
                <span class="step-pill">${index + 1}</span>
                <div>
                  <h4>${step}</h4>
                  <p>${index === activeIndex ? "This is happening now." : index < activeIndex ? "Done." : "Coming next."}</p>
                </div>
              </div>
            `,
          )
          .join("")}
      </div>
    </div>
  `;
}

function renderSimpleSteps(items) {
  return `
    <div class="simple-steps-grid">
      ${items
        .map(
          (item, index) => `
            <div class="simple-step-card">
              <span class="step-pill">Step ${index + 1}</span>
              <div>
                <p>${item}</p>
              </div>
            </div>
          `,
        )
        .join("")}
    </div>
  `;
}

function renderSources(sources) {
  return sources
    .map(
      (source) => `
        <div class="source-card">
          <span class="meta-label mono">${source.score}</span>
          <h4>${source.title}</h4>
          <p class="mono">${source.source}</p>
          <p>${source.excerpt}</p>
        </div>
      `,
    )
    .join("");
}

function renderTrace(trace) {
  return trace
    .map(
      (step) => `
        <div class="trace-card">
          <span class="meta-label">${step.agent.split(" ")[0][0]}</span>
          <h4>${step.agent}</h4>
          <p>${step.mission}</p>
          ${renderList(step.output)}
        </div>
      `,
    )
    .join("");
}

function renderResults(data) {
  results.classList.remove("empty");
  results.innerHTML = `
    <div class="result-block">
      <h3>Main Idea</h3>
      <p>${data.simple_idea}</p>
    </div>

    <div class="result-block">
      <h3>Timeline</h3>
      <p>${data.timeline_label}</p>
    </div>

    <div class="result-block">
      <h3>Step-by-Step Plan</h3>
      ${renderSimpleSteps(data.simple_steps)}
    </div>

    ${
      data.technical_recommendations.length
        ? `
      <div class="result-block">
        <h3>Tech Suggestions</h3>
        ${renderRecommendations(data.technical_recommendations)}
      </div>
    `
        : ""
    }

    <div class="result-block">
      <h3>What to Watch Out For</h3>
      ${renderList(data.watchouts)}
    </div>

    <div class="result-block">
      <h3>Why This Plan</h3>
      <p>${data.summary}</p>
    </div>

    <details class="advanced-output">
      <summary>Show more details</summary>
      <div class="results details-summary">
        <div class="result-block">
          <h3>Your Goal</h3>
          <p>${data.objective}</p>
        </div>
        <div class="result-block">
          <h3>Helpful Points</h3>
          ${renderList(data.key_insights)}
        </div>
        <div class="result-block">
          <h3>Full Plan</h3>
          ${renderList(data.final_strategy)}
        </div>
        ${
          data.assumptions.length
            ? `
          <div class="result-block">
            <h3>Assumptions</h3>
            ${renderList(data.assumptions)}
          </div>
        `
            : ""
        }
      </div>
    </details>
  `;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  const payload = {
    goal: document.getElementById("goal").value.trim(),
    industry: document.getElementById("industry").value.trim() || null,
    duration_value: document.getElementById("duration_value").value ? Number(document.getElementById("duration_value").value) : null,
    duration_unit: document.getElementById("duration_unit").value || "days",
    desired_outcome: document.getElementById("desired_outcome").value.trim() || null,
    constraints: parseConstraints(document.getElementById("constraints").value),
    context: document.getElementById("context").value.trim() || null,
  };

  submitButton.disabled = true;
  submitButton.textContent = "Making Your Plan...";
  statusLabel.textContent = "Reading your problem.";
  renderRunState(0);

  let currentStep = 0;
  const progressTimer = window.setInterval(() => {
    currentStep = Math.min(currentStep + 1, runSteps.length - 1);
    statusLabel.textContent = runSteps[currentStep];
    renderRunState(currentStep);
  }, 900);

  try {
    const response = await fetch("/api/solve", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    if (!response.ok) {
      throw new Error("Unable to build the plan.");
    }

    const data = await response.json();
    window.clearInterval(progressTimer);
    statusLabel.textContent = "Your step-by-step plan is ready.";
    renderResults(data);
  } catch (error) {
    window.clearInterval(progressTimer);
    results.classList.remove("empty");
    results.innerHTML = `
      <div class="result-block">
        <h3>Request Failed</h3>
        <p>${error.message}</p>
      </div>
    `;
    statusLabel.textContent = "Something went wrong while making the plan.";
  } finally {
    submitButton.disabled = false;
    submitButton.textContent = "Give Me the Plan";
  }
});
