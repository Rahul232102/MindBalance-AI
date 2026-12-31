// ============================================================
// BACKEND URL
// ============================================================

const API_BASE_URL = "https://mindbalance-ai-3.onrender.com";


// ============================================================
// QUICK PROFILE PRESETS
// ============================================================

const profiles = {

    balanced: {
        Age: 21,
        Gender: "Male",
        Academic_Level: "Undergraduate",
        Grouped_country: "India",

        Study_Hours: 4,
        Sleep_Hours_Per_Night: 8,
        Physical_Activity_Hours: 1,

        Stress_Level: "Low",

        Avg_Daily_Usage_Hours: 4,
        Daily_Unlocks: 50,

        Most_Used_Platform: "YouTube",
        Purpose_Of_Use: "Education"
    },


    study: {
        Age: 21,
        Gender: "Male",
        Academic_Level: "Undergraduate",
        Grouped_country: "India",

        Study_Hours: 8,
        Sleep_Hours_Per_Night: 7,
        Physical_Activity_Hours: 1,

        Stress_Level: "Medium",

        Avg_Daily_Usage_Hours: 5,
        Daily_Unlocks: 60,

        Most_Used_Platform: "YouTube",
        Purpose_Of_Use: "Education"
    },


    screen: {
        Age: 21,
        Gender: "Male",
        Academic_Level: "Undergraduate",
        Grouped_country: "India",

        Study_Hours: 2,
        Sleep_Hours_Per_Night: 5,
        Physical_Activity_Hours: 0.5,

        Stress_Level: "High",

        Avg_Daily_Usage_Hours: 10,
        Daily_Unlocks: 150,

        Most_Used_Platform: "Instagram",
        Purpose_Of_Use: "Entertainment"
    },


    active: {
        Age: 21,
        Gender: "Male",
        Academic_Level: "Undergraduate",
        Grouped_country: "India",

        Study_Hours: 5,
        Sleep_Hours_Per_Night: 8,
        Physical_Activity_Hours: 2,

        Stress_Level: "Low",

        Avg_Daily_Usage_Hours: 4,
        Daily_Unlocks: 40,

        Most_Used_Platform: "WhatsApp",
        Purpose_Of_Use: "Networking"
    }
};


// ============================================================
// SET FIELD
// ============================================================

function setField(id, value) {

    const element = document.getElementById(id);

    if (!element) {
        return;
    }

    element.value = String(value);

    // Trigger change event
    element.dispatchEvent(
        new Event("change", {
            bubbles: true
        })
    );
}


// ============================================================
// APPLY PROFILE
// ============================================================

function applyProfile(profile) {

    Object.entries(profile).forEach(
        ([key, value]) => {
            setField(key, value);
        }
    );
}


// ============================================================
// QUICK PROFILE EVENT
// ============================================================

const quickProfile =
    document.getElementById("quickProfile");


if (quickProfile) {

    quickProfile.addEventListener(
        "change",
        function () {

            const selected =
                profiles[this.value];

            if (selected) {
                applyProfile(selected);
            }

        }
    );
}


// ============================================================
// FORM
// ============================================================

const predictionForm =
    document.getElementById("predictionForm");


if (predictionForm) {

    predictionForm.addEventListener(
        "submit",
        async function (event) {

            event.preventDefault();


            const button =
                document.getElementById("analyzeButton");


            // ------------------------------------------------
            // DISABLE BUTTON
            // ------------------------------------------------

            button.disabled = true;

            button.innerHTML =
                "Analyzing profile...";


            // ------------------------------------------------
            // COLLECT DATA
            // ------------------------------------------------

            const data = {

                Study_Hours:
                    Number(
                        document.getElementById(
                            "Study_Hours"
                        ).value
                    ),

                Age:
                    Number(
                        document.getElementById(
                            "Age"
                        ).value
                    ),

                Avg_Daily_Usage_Hours:
                    Number(
                        document.getElementById(
                            "Avg_Daily_Usage_Hours"
                        ).value
                    ),

                Daily_Unlocks:
                    Number(
                        document.getElementById(
                            "Daily_Unlocks"
                        ).value
                    ),

                Physical_Activity_Hours:
                    Number(
                        document.getElementById(
                            "Physical_Activity_Hours"
                        ).value
                    ),

                Sleep_Hours_Per_Night:
                    Number(
                        document.getElementById(
                            "Sleep_Hours_Per_Night"
                        ).value
                    ),

                Stress_Level:
                    document.getElementById(
                        "Stress_Level"
                    ).value,

                Gender:
                    document.getElementById(
                        "Gender"
                    ).value,

                Academic_Level:
                    document.getElementById(
                        "Academic_Level"
                    ).value,

                Most_Used_Platform:
                    document.getElementById(
                        "Most_Used_Platform"
                    ).value,

                Purpose_Of_Use:
                    document.getElementById(
                        "Purpose_Of_Use"
                    ).value,

                Grouped_country:
                    document.getElementById(
                        "Grouped_country"
                    ).value
            };


            // ------------------------------------------------
            // SEND TO BACKEND
            // ------------------------------------------------

            try {

                const response =
                    await fetch(
                        `${API_BASE_URL}/api/predict`,
                        {
                            method: "POST",

                            headers: {
                                "Content-Type":
                                    "application/json"
                            },

                            body:
                                JSON.stringify(data)
                        }
                    );


                if (!response.ok) {

                    let errorMessage =
                        "Prediction request failed.";

                    try {

                        const errorData =
                            await response.json();

                        if (errorData.detail) {
                            errorMessage =
                                errorData.detail;
                        }

                    } catch (e) {}

                    throw new Error(
                        errorMessage
                    );
                }


                const result =
                    await response.json();


                if (!result.success) {
                    throw new Error(
                        "Prediction was not successful."
                    );
                }


                // ------------------------------------------------
                // SAVE DATA
                // ------------------------------------------------

                sessionStorage.setItem(
                    "wellSyncResult",
                    JSON.stringify(
                        result.prediction
                    )
                );


                sessionStorage.setItem(
                    "wellSyncInput",
                    JSON.stringify(data)
                );


                // ------------------------------------------------
                // OPEN RESULTS
                // ------------------------------------------------

                window.location.href =
                    "results.html";


            } catch (error) {

                console.error(
                    "Prediction error:",
                    error
                );

                alert(
                    "Unable to connect to the backend.\n\n" +
                    "Make sure FastAPI is running on:\n" +
                    "http://127.0.0.1:8000"
                );


                button.disabled = false;

                button.innerHTML =
                    'Analyze My Wellbeing <span>→</span>';
            }

        }
    );
}