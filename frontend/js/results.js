// ============================================================
// WELLSYNC AI - RESULTS PAGE
// ============================================================
// Reads:
//   sessionStorage.wellSyncResult
//   sessionStorage.wellSyncInput
//
// Designed to work with the current recommendation structure:
// {
//   overall: {
//      score,
//      label,
//      meaning,
//      risks,
//      guidance
//   },
//   positive_factors: [],
//   concerns: [],
//   improvement_plan: [],
//   screen: {},
//   study: {},
//   activity: {},
//   sleep: {},
//   phone_use: {},
//   professional_support: {}
// ============================================================

document.addEventListener("DOMContentLoaded", function () {

    const storedResult = sessionStorage.getItem("wellSyncResult");
    const storedInput = sessionStorage.getItem("wellSyncInput");

    // --------------------------------------------------------
    // No result found
    // --------------------------------------------------------

    if (!storedResult) {
        window.location.href = "index.html";
        return;
    }

    let result;
    let input = null;

    try {
        result = JSON.parse(storedResult);
    } catch (error) {
        console.error("Unable to read prediction result:", error);
        window.location.href = "index.html";
        return;
    }

    try {
        if (storedInput) {
            input = JSON.parse(storedInput);
        }
    } catch (error) {
        console.warn("Unable to read saved input:", error);
    }

    console.log("WellSync result:", result);
    console.log("WellSync input:", input);

    // ========================================================
    // NORMALIZE RESULT
    // ========================================================

    /*
        Backend may return:

        {
            score: 5.9,
            category: "...",
            meaning: "...",
            ...
        }

        OR:

        {
            overall: {
                score: 5.9,
                label: "...",
                meaning: "...",
                risks: [...],
                guidance: "..."
            },
            positive_factors: [],
            concerns: [],
            improvement_plan: []
        }
    */

    const overall =
        result.overall ||
        result.recommendation ||
        result.recommendations_data ||
        result;

    // ========================================================
    // SCORE
    // ========================================================

    let score = Number(
        overall.score ??
        result.score ??
        result.wellness_score ??
        result.prediction ??
        0
    );

    if (!Number.isFinite(score)) {
        score = 0;
    }

    // Convert 0-100 model output into 0-10 if necessary.
    if (score > 10 && score <= 100) {
        score = score / 10;
    }

    score = Math.max(0, Math.min(10, score));

    // ========================================================
    // CATEGORY
    // ========================================================

    let category =
        overall.label ||
        overall.category ||
        result.category ||
        result.label ||
        result.status ||
        "";

    if (!category) {
        category = getCategory(score);
    }

    // ========================================================
    // MAIN TEXT
    // ========================================================

    const meaning =
        overall.meaning ||
        result.meaning ||
        getDefaultMeaning(score);

    const riskData =
        overall.risks ??
        overall.risk ??
        result.risks ??
        result.risk ??
        result.possible_long_term_effects ??
        [];

    const guidance =
        overall.guidance ||
        result.guidance ||
        getDefaultGuidance(score);

    // ========================================================
    // UPDATE HERO
    // ========================================================

    setText(
        "resultTitle",
        `${category} Digital Wellbeing`
    );

    setText(
        "resultSubtitle",
        getSubtitle(score, category)
    );

    // ========================================================
    // UPDATE SCORE
    // ========================================================

    setText(
        "scoreValue",
        score.toFixed(2)
    );

    setText(
        "scoreCategory",
        category
    );

    updateScoreRing(score, category);

    // ========================================================
    // MEANING
    // ========================================================

    setText(
        "meaningText",
        formatText(meaning)
    );

    // ========================================================
    // RISKS
    // ========================================================

    setText(
        "riskText",
        formatRiskText(riskData, score)
    );

    // ========================================================
    // GUIDANCE
    // ========================================================

    setText(
        "guidanceText",
        formatText(guidance)
    );

    // ========================================================
    // POSITIVE FACTORS
    // ========================================================

    const positiveFactors =
        Array.isArray(result.positive_factors)
            ? result.positive_factors
            : Array.isArray(overall.positive_factors)
                ? overall.positive_factors
                : [];

    renderPositiveFactors(positiveFactors);

    // ========================================================
    // CONCERNS
    // ========================================================

    const concerns =
        Array.isArray(result.concerns)
            ? result.concerns
            : Array.isArray(overall.concerns)
                ? overall.concerns
                : [];

    renderConcerns(concerns);

    // ========================================================
    // PERSONALIZED GUIDANCE
    // ========================================================

    const improvementPlan =
        result.improvement_plan ||
        overall.improvement_plan ||
        result.recommendations ||
        [];

    renderRecommendations(improvementPlan);

    // ========================================================
    // PROFILE SUMMARY
    // ========================================================

    renderProfile(input);

    // ========================================================
    // OPTIONAL DETAILED SIGNAL INFORMATION
    // ========================================================

    renderDetailedSignals(result, input);

    // ========================================================
    // PROFESSIONAL SUPPORT
    // ========================================================

    renderProfessionalSupport(
        result.professional_support
    );
});


// ============================================================
// TEXT HELPER
// ============================================================

function setText(id, value) {

    const element = document.getElementById(id);

    if (!element) {
        return;
    }

    element.textContent =
        value === undefined ||
        value === null ||
        value === ""
            ? ""
            : String(value);
}


// ============================================================
// SCORE CATEGORY
// ============================================================

function getCategory(score) {

    if (score >= 9) {
        return "Excellent";
    }

    if (score >= 7) {
        return "Healthy";
    }

    if (score >= 5) {
        return "Moderate";
    }

    if (score >= 3) {
        return "Mild Risk";
    }

    return "Needs Attention";
}


// ============================================================
// HERO SUBTITLE
// ============================================================

function getSubtitle(score, category) {

    if (score >= 8) {
        return "Your current lifestyle shows several strong digital wellbeing habits. Keep building on what is already working.";
    }

    if (score >= 6.5) {
        return "Your profile shows a generally balanced routine, with a few areas where small improvements can make it even stronger.";
    }

    if (score >= 5) {
        return "Your profile shows a mixed pattern of healthy habits and areas that may benefit from gradual improvement.";
    }

    if (score >= 3) {
        return "Some lifestyle signals may be placing extra pressure on your wellbeing. Small, consistent changes can help.";
    }

    return "Several lifestyle signals deserve attention. Focus on one manageable change at a time and seek support if difficulties continue.";
}


// ============================================================
// DEFAULT MEANING
// ============================================================

function getDefaultMeaning(score) {

    if (score >= 8) {
        return "Your selected lifestyle pattern is generally supportive of digital wellbeing. Several of your habits appear to be working together in a positive direction.";
    }

    if (score >= 6.5) {
        return "Your lifestyle appears reasonably balanced, although there may be a few habits that could be improved for better long-term wellbeing.";
    }

    if (score >= 5) {
        return "Your profile contains both supportive and potentially challenging lifestyle signals. Improving the weaker areas gradually may help create a healthier routine.";
    }

    if (score >= 3) {
        return "Your profile contains several signals that may benefit from attention. This does not mean that something is medically wrong, but your routine may be placing additional pressure on wellbeing.";
    }

    return "Your profile contains multiple signals that suggest your current routine could benefit from meaningful changes. Consider making gradual improvements and seeking professional support if you are struggling.";
}


// ============================================================
// DEFAULT GUIDANCE
// ============================================================

function getDefaultGuidance(score) {

    if (score >= 8) {
        return "Maintain the habits that are already working well. Continue protecting your sleep, physical activity, study or work time, and healthy boundaries around device use.";
    }

    if (score >= 6.5) {
        return "Keep your strongest habits consistent and make one or two small improvements in the areas that are less balanced.";
    }

    if (score >= 5) {
        return "Start with the easiest high-impact change, such as improving sleep consistency, reducing unnecessary screen time, increasing movement, or creating focused study periods.";
    }

    return "Begin with simple changes rather than trying to change everything at once. Prioritize sleep, regular movement, focused study or work periods, and intentional phone use.";
}


// ============================================================
// SCORE RING
// ============================================================

function updateScoreRing(score, category) {

    const ring =
        document.getElementById("scoreRing");

    if (!ring) {
        return;
    }

    const percentage =
        Math.max(
            0,
            Math.min(
                100,
                score * 10
            )
        );

    ring.style.setProperty(
        "--score",
        `${percentage}%`
    );

    ring.setAttribute(
        "data-score",
        score.toFixed(2)
    );

    ring.setAttribute(
        "data-category",
        category
    );
}


// ============================================================
// POSITIVE FACTORS
// ============================================================

function renderPositiveFactors(items) {

    const container =
        document.getElementById("positiveFactors");

    if (!container) {
        return;
    }

    container.innerHTML = "";

    if (!Array.isArray(items) || items.length === 0) {

        const empty =
            document.createElement("div");

        empty.className =
            "result-list-item positive-item";

        empty.innerHTML = `
            <span class="check-mark">✓</span>
            <span>
                Your profile contains habits that can be strengthened further.
            </span>
        `;

        container.appendChild(empty);

        return;
    }

    items.forEach(function (item) {

        const text =
            typeof item === "object"
                ? (
                    item.text ||
                    item.description ||
                    item.title ||
                    JSON.stringify(item)
                )
                : item;

        const element =
            document.createElement("div");

        element.className =
            "result-list-item positive-item";

        element.innerHTML = `
            <span class="check-mark">✓</span>
            <span>${escapeHtml(text)}</span>
        `;

        container.appendChild(element);
    });
}


// ============================================================
// CONCERNS
// ============================================================

function renderConcerns(items) {

    const container =
        document.getElementById("concerns");

    if (!container) {
        return;
    }

    container.innerHTML = "";

    if (!Array.isArray(items) || items.length === 0) {

        const element =
            document.createElement("div");

        element.className =
            "result-list-item positive-item";

        element.innerHTML = `
            <span class="check-mark">✓</span>
            <span>
                No major concern was identified from the selected lifestyle signals.
            </span>
        `;

        container.appendChild(element);

        return;
    }

    items.forEach(function (item) {

        const text =
            typeof item === "object"
                ? (
                    item.text ||
                    item.description ||
                    item.title ||
                    JSON.stringify(item)
                )
                : item;

        const element =
            document.createElement("div");

        element.className =
            "result-list-item concern-item";

        element.innerHTML = `
            <span class="warning-mark">!</span>
            <span>${escapeHtml(text)}</span>
        `;

        container.appendChild(element);
    });
}


// ============================================================
// RECOMMENDATIONS
// ============================================================

function renderRecommendations(items) {

    const container =
        document.getElementById("recommendations");

    if (!container) {
        return;
    }

    container.innerHTML = "";

    // Handle string instead of array.
    if (typeof items === "string") {
        items = [items];
    }

    if (!Array.isArray(items) || items.length === 0) {

        items = [
            {
                title: "Protect your sleep",
                description:
                    "Keep a consistent sleep schedule and avoid unnecessary device use close to bedtime."
            },
            {
                title: "Create focused periods",
                description:
                    "Set aside distraction-free periods for study, work, or other important activities."
            },
            {
                title: "Use your phone intentionally",
                description:
                    "Reduce unnecessary checking and turn off notifications that are not important."
            }
        ];
    }

    items.forEach(function (item, index) {

        let title = "";
        let description = "";

        if (typeof item === "string") {

            title =
                `Step ${index + 1}`;

            description =
                item;

        } else if (item && typeof item === "object") {

            title =
                item.title ||
                item.name ||
                item.heading ||
                `Step ${index + 1}`;

            description =
                item.description ||
                item.text ||
                item.guidance ||
                item.action ||
                "";
        }

        const element =
            document.createElement("div");

        element.className =
            "recommendation-card";

        element.innerHTML = `
            <div class="recommendation-number">
                ${String(index + 1).padStart(2, "0")}
            </div>

            <div>
                <h3>
                    ${escapeHtml(title)}
                </h3>

                <p>
                    ${escapeHtml(description)}
                </p>
            </div>
        `;

        container.appendChild(element);
    });
}


// ============================================================
// PROFILE SUMMARY
// ============================================================

function renderProfile(input) {

    const container =
        document.getElementById("profileSummary");

    if (!container) {
        return;
    }

    container.innerHTML = "";

    if (!input) {

        container.innerHTML = `
            <div class="profile-item">
                <span>Profile</span>
                <strong>Information unavailable</strong>
            </div>
        `;

        return;
    }

    const profileItems = [

        ["Age", input.Age],

        ["Gender", input.Gender],

        ["Academic Level", input.Academic_Level],

        ["Study Hours / Day", input.Study_Hours],

        ["Device Usage / Day",
            input.Avg_Daily_Usage_Hours],

        ["Daily Unlocks",
            input.Daily_Unlocks],

        ["Sleep / Night",
            input.Sleep_Hours_Per_Night],

        ["Physical Activity",
            input.Physical_Activity_Hours],

        ["Stress",
            input.Stress_Level],

        ["Platform",
            input.Most_Used_Platform],

        ["Purpose",
            input.Purpose_Of_Use],

        ["Country",
            input.Grouped_country]
    ];

    profileItems.forEach(
        function ([label, value]) {

            if (
                value === undefined ||
                value === null ||
                value === ""
            ) {
                return;
            }

            const element =
                document.createElement("div");

            element.className =
                "profile-item";

            element.innerHTML = `
                <span>
                    ${escapeHtml(label)}
                </span>

                <strong>
                    ${escapeHtml(String(value))}
                </strong>
            `;

            container.appendChild(element);
        }
    );
}


// ============================================================
// DETAILED SIGNALS
// ============================================================
// This function safely stores the information for future UI
// expansion. It does not require extra HTML elements.
// ============================================================

function renderDetailedSignals(result, input) {

    if (!result) {
        return;
    }

    console.log(
        "Detailed wellbeing signals:",
        {
            screen: result.screen,
            study: result.study,
            activity: result.activity,
            sleep: result.sleep,
            phone_use: result.phone_use
        }
    );
}


// ============================================================
// PROFESSIONAL SUPPORT
// ============================================================

function renderProfessionalSupport(data) {

    if (!data) {
        return;
    }

    if (!data.show) {
        return;
    }

    const existing =
        document.getElementById(
            "professionalSupport"
        );

    // If HTML has a dedicated container, use it.
    if (existing) {

        existing.innerHTML = `
            <strong>
                ${escapeHtml(
                    data.title ||
                    "Consider additional support"
                )}
            </strong>

            <p>
                ${escapeHtml(
                    data.message ||
                    "If these difficulties are affecting your daily life, consider speaking with a qualified professional."
                )}
            </p>
        `;

        return;
    }

    // Do not create a new visible section automatically.
    // This preserves the existing design.
    console.log(
        "Professional support recommendation:",
        data
    );
}


// ============================================================
// RISK FORMATTER
// ============================================================

function formatRiskText(data, score) {

    if (Array.isArray(data)) {

        if (data.length === 0) {

            return "No major risk signal was identified from the selected lifestyle pattern. Continue maintaining your positive habits.";
        }

        return data
            .map(function (item) {

                if (
                    typeof item === "object" &&
                    item !== null
                ) {
                    return (
                        item.description ||
                        item.text ||
                        item.title ||
                        ""
                    );
                }

                return String(item);
            })
            .filter(Boolean)
            .join(" ");
    }

    if (
        typeof data === "string" &&
        data.trim() !== ""
    ) {
        return data;
    }

    return getDefaultRisk(score);
}


// ============================================================
// DEFAULT RISK
// ============================================================

function getDefaultRisk(score) {

    if (score >= 8) {

        return "Your current profile does not indicate a major concern from the selected lifestyle signals. Maintaining your habits is important because wellbeing can change as routines change.";
    }

    if (score >= 6.5) {

        return "If less-balanced habits continue for a long period, they may contribute to tiredness, reduced concentration, sleep disruption, or increased everyday stress.";
    }

    if (score >= 5) {

        return "Continuing an unbalanced routine may contribute to sleep problems, reduced concentration, lower physical activity, increased stress, or excessive dependence on digital devices.";
    }

    if (score >= 3) {

        return "If the current pattern continues for a long period, it may increase the likelihood of problems such as persistent tiredness, poor sleep, difficulty concentrating, stress, or reduced physical activity.";
    }

    return "A prolonged unhealthy routine may contribute to significant sleep disruption, stress, concentration difficulties, inactivity, and unhealthy patterns of device use. These are possible effects, not a diagnosis.";
}


// ============================================================
// FORMAT SIMPLE TEXT
// ============================================================

function formatText(value) {

    if (Array.isArray(value)) {

        return value
            .map(function (item) {

                if (
                    typeof item === "object" &&
                    item !== null
                ) {
                    return (
                        item.description ||
                        item.text ||
                        item.title ||
                        ""
                    );
                }

                return String(item);
            })
            .filter(Boolean)
            .join(" ");
    }

    if (
        value === undefined ||
        value === null
    ) {
        return "";
    }

    return String(value);
}


// ============================================================
// HTML ESCAPE
// ============================================================

function escapeHtml(value) {

    return String(value)
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#039;");
}