"""
Personalized wellbeing recommendations.

This module does NOT diagnose medical conditions.
It interprets lifestyle signals and provides practical
wellbeing guidance based on the user's prediction inputs.
"""

# ============================================================================
# BAND DEFINITIONS
# ============================================================================

OVERALL_BANDS = [
    {
        "range": (0, 2),
        "label": "Minimal Risk",
        "color": "#5B8266",
        "meaning": (
            "Your current lifestyle pattern looks well balanced across "
            "screen use, sleep, study, physical activity, and stress. "
            "There are no strong warning signals in the information provided."
        ),
        "risks": [
            "No major lifestyle-related concerns are indicated by this assessment.",
            "Small changes in sleep, screen use, or activity can still affect balance over time.",
        ],
        "guidance": [
            "Maintain the healthy habits you already have.",
            "Keep regular sleep, study, movement, and offline/social time.",
            "Monitor your screen habits occasionally so they do not gradually increase.",
        ],
    },
    {
        "range": (3, 4),
        "label": "Mild Risk",
        "color": "#7C9A56",
        "meaning": (
            "Your routine is generally manageable, but one or more lifestyle "
            "signals may be starting to compete with healthy daily habits."
        ),
        "risks": [
            "Occasional sleep disruption from late-night device use.",
            "Mild difficulty maintaining concentration during long tasks.",
            "Increasing reliance on frequent phone checking.",
        ],
        "guidance": [
            "Create at least one phone-free period during the day.",
            "Protect your sleep schedule and reduce recreational screen use before bed.",
            "Keep a regular study or work routine instead of relying on last-minute sessions.",
        ],
    },
    {
        "range": (5, 6),
        "label": "Moderate Risk",
        "color": "#B08A2E",
        "meaning": (
            "Some aspects of your current routine may be competing with "
            "sleep, study, physical activity, or focused time."
        ),
        "risks": [
            "Reduced sleep quality when screen use extends into the evening.",
            "Difficulty maintaining sustained attention.",
            "Higher daily stress when several unhealthy habits occur together.",
            "Less physical activity when long periods are spent sitting or using devices.",
        ],
        "guidance": [
            "Set a fixed screen-time limit for your highest-use activities.",
            "Create a phone-free study or work block every day.",
            "Protect 7–9 hours of sleep where possible.",
            "Add at least 20–30 minutes of movement to your daily routine.",
            "Use short breathing or relaxation breaks when stress starts increasing.",
        ],
    },
    {
        "range": (7, 8),
        "label": "High Risk",
        "color": "#C1602B",
        "meaning": (
            "Your current combination of lifestyle factors suggests that "
            "digital habits may be regularly interfering with sleep, focus, "
            "study, physical activity, or daily responsibilities."
        ),
        "risks": [
            "Persistent sleep disruption and daytime tiredness.",
            "Greater difficulty concentrating on academic or work tasks.",
            "Higher stress when heavy device use combines with insufficient sleep.",
            "Eye strain, headaches, or neck discomfort from prolonged screen use.",
            "Reduced time for physical activity and offline relationships.",
        ],
        "guidance": [
            "Start with one change rather than trying to change everything at once.",
            "Keep your phone away from your bed and create a screen-free period before sleep.",
            "Reduce your highest-use recreational app gradually.",
            "Create one protected 25–45 minute study or work session each day.",
            "Add a short walk or other enjoyable physical activity daily.",
            "If these difficulties continue or significantly affect daily life, consider speaking with a qualified healthcare or mental-health professional.",
        ],
    },
    {
        "range": (9, 10),
        "label": "Severe Risk",
        "color": "#A23B2E",
        "meaning": (
            "The lifestyle pattern represented by your inputs contains several "
            "strong warning signals. If this pattern continues, it may have a "
            "meaningful effect on sleep, concentration, physical activity, "
            "stress management, and everyday functioning."
        ),
        "risks": [
            "Significant disruption of normal sleep and recovery.",
            "Persistent difficulty concentrating or completing responsibilities.",
            "Increased stress when heavy device use and poor sleep occur together.",
            "Physical discomfort associated with prolonged sedentary screen use.",
            "Reduced time for offline activities, relationships, and personal routines.",
        ],
        "guidance": [
            "Prioritize sleep first and establish a consistent sleep/wake schedule.",
            "Remove non-essential notifications and make high-use apps less accessible.",
            "Rebuild focused study/work time gradually, starting with 10–25 minutes.",
            "Introduce small amounts of physical activity and increase gradually.",
            "Tell someone you trust if changing the routine feels difficult.",
            "If your habits are seriously affecting sleep, studies, work, relationships, or mood, seek professional support rather than trying to manage everything alone.",
        ],
    },
]


SCREEN_BANDS = [
    {
        "range": (0, 2),
        "label": "Healthy Screen Time",
        "color": "#5B8266",
        "meaning": (
            "Your daily device use appears relatively light and is less likely "
            "to interfere with other important parts of your routine."
        ),
        "risks": [
            "No major screen-related concerns are indicated at this level."
        ],
        "guidance": [
            "Maintain phone-free periods during meals, study, and before sleep.",
            "Keep unnecessary notifications turned off.",
        ],
    },
    {
        "range": (3, 4),
        "label": "Mild Overuse",
        "color": "#7C9A56",
        "meaning": (
            "Device use is becoming a regular part of your day and may be "
            "starting to become habitual."
        ),
        "risks": [
            "Mild digital eye strain after prolonged sessions.",
            "Possible delay in bedtime caused by evening scrolling.",
            "More frequent reflex checking of the phone.",
        ],
        "guidance": [
            "Use the 20-20-20 rule during long screen sessions.",
            "Reduce recreational phone use during the last 30–60 minutes before bed.",
            "Set a timer for your most frequently used app.",
        ],
    },
    {
        "range": (5, 6),
        "label": "Moderate Overuse",
        "color": "#B08A2E",
        "meaning": (
            "Screen use is becoming significant enough that it may compete "
            "with sleep, study, movement, or offline activities."
        ),
        "risks": [
            "Reduced sleep quality when devices are used close to bedtime.",
            "Eye strain or headaches after long sessions.",
            "Neck and shoulder discomfort caused by prolonged phone posture.",
            "Difficulty maintaining attention during uninterrupted tasks.",
        ],
        "guidance": [
            "Set a screen cut-off approximately 60 minutes before bed.",
            "Keep your phone away during focused study sessions.",
            "Take a short movement or stretching break every hour.",
            "Use app timers to control the highest-use activities.",
        ],
    },
    {
        "range": (7, 8),
        "label": "High Overuse",
        "color": "#C1602B",
        "meaning": (
            "Your current device use is high enough that it may regularly "
            "displace sleep, movement, focused work, or offline activities."
        ),
        "risks": [
            "Ongoing sleep loss and daytime fatigue.",
            "Persistent eye strain or headaches.",
            "Neck, shoulder, or back discomfort.",
            "Reduced sustained attention during academic or work tasks.",
            "Less time available for exercise and offline relationships.",
        ],
        "guidance": [
            "Choose your highest-use app and reduce it by 30 minutes first.",
            "Keep the phone outside the bedroom while sleeping.",
            "Turn off non-essential notifications.",
            "Schedule specific times for checking social media instead of checking continuously.",
            "If headaches, vision problems, or significant sleep problems persist, discuss them with a healthcare professional.",
        ],
    },
    {
        "range": (9, 10),
        "label": "Severe Overuse",
        "color": "#A23B2E",
        "meaning": (
            "Your reported screen-use pattern is extremely high and may be "
            "displacing important activities such as sleep, movement, study, "
            "or offline interaction."
        ),
        "risks": [
            "Large amounts of lost sleep and daytime fatigue.",
            "Significant eye strain, headaches, or musculoskeletal discomfort.",
            "Difficulty maintaining focused attention.",
            "Greater difficulty controlling device use when it becomes habitual.",
        ],
        "guidance": [
            "Begin by protecting sleep rather than attempting an immediate total detox.",
            "Remove the highest-use app from your home screen or temporarily uninstall it.",
            "Turn off non-essential notifications.",
            "Ask someone you trust to support you while rebuilding your routine.",
            "If device use feels difficult to control or is seriously affecting daily functioning, consider professional support.",
        ],
    },
]


STUDY_BANDS = [
    {
        "range": (0, 2),
        "label": "Healthy Study Routine",
        "color": "#5B8266",
        "meaning": (
            "Your reported study time appears consistent with maintaining "
            "a regular academic routine."
        ),
        "risks": [
            "No major study-related concern is indicated."
        ],
        "guidance": [
            "Continue using consistent study blocks.",
            "Protect focused study time from unnecessary phone notifications.",
        ],
    },
    {
        "range": (3, 4),
        "label": "Mild Study Deficit",
        "color": "#7C9A56",
        "meaning": (
            "Your study time may be slightly lower than ideal and could become "
            "a problem if it continues to decrease."
        ),
        "risks": [
            "Last-minute preparation before exams or deadlines.",
            "Lower retention when revision becomes inconsistent.",
        ],
        "guidance": [
            "Start with two 25-minute focused study sessions.",
            "Study the most difficult subject when your energy is highest.",
            "Review important material within 24 hours of learning it.",
        ],
    },
    {
        "range": (5, 6),
        "label": "Moderate Study Deficit",
        "color": "#B08A2E",
        "meaning": (
            "Your study time appears noticeably low and may begin affecting "
            "academic confidence or preparation."
        ),
        "risks": [
            "Increasing academic pressure before deadlines.",
            "Knowledge gaps that become harder to correct later.",
            "Avoidance and frustration when work accumulates.",
        ],
        "guidance": [
            "Schedule study sessions in advance like fixed appointments.",
            "Start with manageable 20–30 minute sessions.",
            "Keep the phone away during study.",
            "Ask a teacher, tutor, or classmate for help with the topic causing the most difficulty.",
        ],
    },
    {
        "range": (7, 8),
        "label": "High Study Deficit",
        "color": "#C1602B",
        "meaning": (
            "Your study time is quite low and may be making it difficult "
            "to keep up with academic responsibilities."
        ),
        "risks": [
            "Lower academic performance compared with your normal baseline.",
            "Increasing anxiety about falling behind.",
            "More pressure when sleep, study, and deadlines begin competing.",
        ],
        "guidance": [
            "Create one non-negotiable 45–60 minute study block each day.",
            "Use app blockers during that period.",
            "Break large assignments into smaller daily tasks.",
            "Speak with a teacher, tutor, or academic advisor if you are consistently falling behind.",
        ],
    },
    {
        "range": (9, 10),
        "label": "Severe Study Deficit",
        "color": "#A23B2E",
        "meaning": (
            "Your reported study time is very low and may place your academic "
            "progress at considerable risk if the pattern continues."
        ),
        "risks": [
            "Greater chance of missed deadlines or poor academic preparation.",
            "Increasing academic stress and avoidance.",
            "Loss of confidence caused by repeatedly falling behind.",
        ],
        "guidance": [
            "Start with a very small 10-minute study session rather than waiting for motivation.",
            "Repeat the session at the same time every day.",
            "Identify whether screen use, sleep, stress, or another factor is reducing your study time.",
            "Ask a teacher, advisor, tutor, or trusted person for support.",
        ],
    },
]


ACTIVITY_BANDS = [
    {
        "range": (0, 2),
        "label": "Active Lifestyle",
        "color": "#5B8266",
        "meaning": (
            "Your reported physical activity is a positive part of your routine "
            "and can help support energy, sleep, and general wellbeing."
        ),
        "risks": [
            "No major inactivity concern is indicated."
        ],
        "guidance": [
            "Maintain your current activity routine.",
            "Mix different activities such as walking, sport, strength, or stretching.",
        ],
    },
    {
        "range": (3, 4),
        "label": "Mildly Sedentary",
        "color": "#7C9A56",
        "meaning": (
            "You are getting some movement, but increasing it slightly could "
            "make your daily routine more balanced."
        ),
        "risks": [
            "Lower energy during parts of the day.",
            "Mild stiffness after long periods of sitting.",
        ],
        "guidance": [
            "Add a 15–20 minute walk each day.",
            "Stand or stretch briefly every hour.",
            "Choose enjoyable activities that are easy to repeat consistently.",
        ],
    },
    {
        "range": (5, 6),
        "label": "Moderately Sedentary",
        "color": "#B08A2E",
        "meaning": (
            "Your physical activity is noticeably low and may be reducing "
            "some of the benefits associated with regular movement."
        ),
        "risks": [
            "Lower cardiovascular fitness over time.",
            "More stiffness from prolonged sitting.",
            "Potential difficulty managing everyday stress.",
        ],
        "guidance": [
            "Schedule 20–30 minutes of moderate activity on several days each week.",
            "Treat exercise as a planned activity rather than something optional.",
            "Use 10–15 minute home workouts when longer sessions are not possible.",
        ],
    },
    {
        "range": (7, 8),
        "label": "Highly Sedentary",
        "color": "#C1602B",
        "meaning": (
            "Very little daily movement is being reported. Increasing activity "
            "gradually would be an important improvement."
        ),
        "risks": [
            "Reduced stamina and physical fitness over time.",
            "More neck, back, or posture discomfort from prolonged sitting.",
            "Lower energy and difficulty managing stress.",
        ],
        "guidance": [
            "Start with 10 minutes of movement each day.",
            "Set a reminder to stand or walk every 45–60 minutes.",
            "Choose an activity you genuinely enjoy.",
            "Increase duration gradually rather than starting with an intense routine.",
        ],
    },
    {
        "range": (9, 10),
        "label": "Severely Sedentary",
        "color": "#A23B2E",
        "meaning": (
            "Very little physical activity is being reported. If this continues, "
            "it may negatively affect physical fitness, energy, sleep, and general wellbeing."
        ),
        "risks": [
            "Reduced cardiovascular and physical fitness over time.",
            "Musculoskeletal discomfort caused by prolonged sitting.",
            "Lower energy and possible difficulty maintaining a regular sleep routine.",
        ],
        "guidance": [
            "Begin with a small 5–10 minute walk.",
            "Repeat the activity daily before increasing its duration.",
            "Anchor movement to an existing habit, such as after waking or after a meal.",
            "If you have health concerns or have been inactive for a long period, discuss an appropriate starting level with a healthcare professional.",
        ],
    },
]


# ============================================================================
# GAUGE INFORMATION
# ============================================================================

GAUGE_STOPS = [
    {"range": [0, 2], "color": "#5B826633"},
    {"range": [2, 4], "color": "#7C9A5633"},
    {"range": [4, 6], "color": "#B08A2E33"},
    {"range": [6, 8], "color": "#C1602B33"},
    {"range": [8, 10], "color": "#A23B2E33"},
]


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def _safe_float(value, default=0.0):
    """Convert a value safely to float."""
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def _get_band(bands, score):
    """
    Find the correct interpretation band for a 0–10 score.
    """
    score = max(0.0, min(10.0, _safe_float(score)))

    for band in bands:
        low, high = band["range"]

        if low <= score <= high:
            return band

    return bands[-1]


def _copy_band(band):
    """
    Return a clean dictionary so the original band definitions
    are never modified accidentally.
    """
    return {
        "range": list(band["range"]),
        "label": band["label"],
        "color": band["color"],
        "meaning": band["meaning"],
        "risks": list(band["risks"]),
        "guidance": list(band["guidance"]),
    }


# ============================================================================
# PERSONALIZED SIGNAL DETECTION
# ============================================================================

def _positive_factors(data):
    """
    Identify positive lifestyle factors from the user's actual inputs.
    """

    factors = []

    study = _safe_float(
        data.get("Study_Hours", data.get("study_hours", 0))
    )

    screen = _safe_float(
        data.get(
            "Avg_Daily_Usage_Hours",
            data.get("avg_daily_usage_hours", 0)
        )
    )

    sleep = _safe_float(
        data.get(
            "Sleep_Hours_Per_Night",
            data.get("sleep_hours_per_night", 0)
        )
    )

    activity = _safe_float(
        data.get(
            "Physical_Activity_Hours",
            data.get("physical_activity_hours", 0)
        )
    )

    unlocks = _safe_float(
        data.get(
            "Daily_Unlocks",
            data.get("daily_unlocks", 0)
        )
    )

    stress = str(
        data.get("Stress_Level", data.get("stress_level", ""))
    ).strip().lower()

    if 7 <= sleep <= 9:
        factors.append(
            "Your sleep duration is within a generally healthy range."
        )

    if activity >= 1:
        factors.append(
            "You are including regular physical activity in your routine."
        )

    if screen <= 5:
        factors.append(
            "Your reported daily device use is relatively controlled."
        )

    if unlocks <= 60:
        factors.append(
            "Your number of daily phone unlocks is relatively low."
        )

    if study >= 4:
        factors.append(
            "You are maintaining a meaningful amount of study time."
        )

    if stress == "low":
        factors.append(
            "You reported a low level of daily stress."
        )

    return factors


def _concerns(data):
    """
    Identify specific lifestyle concerns from actual inputs.
    """

    concerns = []

    study = _safe_float(
        data.get("Study_Hours", data.get("study_hours", 0))
    )

    screen = _safe_float(
        data.get(
            "Avg_Daily_Usage_Hours",
            data.get("avg_daily_usage_hours", 0)
        )
    )

    sleep = _safe_float(
        data.get(
            "Sleep_Hours_Per_Night",
            data.get("sleep_hours_per_night", 0)
        )
    )

    activity = _safe_float(
        data.get(
            "Physical_Activity_Hours",
            data.get("physical_activity_hours", 0)
        )
    )

    unlocks = _safe_float(
        data.get(
            "Daily_Unlocks",
            data.get("daily_unlocks", 0)
        )
    )

    stress = str(
        data.get("Stress_Level", data.get("stress_level", ""))
    ).strip().lower()

    if screen > 7:
        concerns.append(
            "Daily device use is high and may be competing with sleep, study, or offline activities."
        )

    if unlocks > 100:
        concerns.append(
            "Frequent phone unlocking may indicate repeated checking throughout the day."
        )

    if sleep < 6:
        concerns.append(
            "Your reported sleep duration is low and should be treated as a priority."
        )

    if activity < 0.5:
        concerns.append(
            "Very little physical activity is being reported."
        )

    if stress in {"high", "very high"}:
        concerns.append(
            "Your reported stress level is high and may make other routine changes harder to maintain."
        )

    if study < 2:
        concerns.append(
            "Your study time is low and may make it harder to maintain consistent academic progress."
        )

    return concerns


# ============================================================================
# STEP-BY-STEP PERSONALIZED GUIDANCE
# ============================================================================

def _step_by_step_plan(data):
    """
    Generate an ordered improvement plan based on the strongest
    lifestyle concerns.
    """

    steps = []

    study = _safe_float(
        data.get("Study_Hours", data.get("study_hours", 0))
    )

    screen = _safe_float(
        data.get(
            "Avg_Daily_Usage_Hours",
            data.get("avg_daily_usage_hours", 0)
        )
    )

    sleep = _safe_float(
        data.get(
            "Sleep_Hours_Per_Night",
            data.get("sleep_hours_per_night", 0)
        )
    )

    activity = _safe_float(
        data.get(
            "Physical_Activity_Hours",
            data.get("physical_activity_hours", 0)
        )
    )

    unlocks = _safe_float(
        data.get(
            "Daily_Unlocks",
            data.get("daily_unlocks", 0)
        )
    )

    stress = str(
        data.get("Stress_Level", data.get("stress_level", ""))
    ).strip().lower()

    # ------------------------------------------------------------
    # STEP 1 — Sleep
    # ------------------------------------------------------------

    if sleep < 6:
        steps.append({
            "step": 1,
            "title": "Prioritize sleep",
            "action": (
                "Protect your sleep first. Aim for a consistent sleep and "
                "wake schedule and create a screen-free period before bedtime."
            ),
            "reason": (
                "Low sleep can make concentration, stress management, "
                "motivation, and daily routines harder."
            ),
        })

    # ------------------------------------------------------------
    # STEP 2 — Screen time
    # ------------------------------------------------------------

    if screen > 7:
        steps.append({
            "step": len(steps) + 1,
            "title": "Reduce screen time gradually",
            "action": (
                "Start by reducing your highest-use recreational activity "
                "by about 30 minutes rather than trying to eliminate everything."
            ),
            "reason": (
                "Gradual changes are easier to maintain and can create "
                "more time for sleep, study, movement, and offline activities."
            ),
        })

    # ------------------------------------------------------------
    # STEP 3 — Phone checking
    # ------------------------------------------------------------

    if unlocks > 100:
        steps.append({
            "step": len(steps) + 1,
            "title": "Reduce unnecessary checking",
            "action": (
                "Turn off non-essential notifications and keep your phone "
                "away during focused tasks."
            ),
            "reason": (
                "Reducing interruptions makes it easier to stay focused "
                "without repeatedly checking the phone."
            ),
        })

    # ------------------------------------------------------------
    # STEP 4 — Study
    # ------------------------------------------------------------

    if study < 2:
        steps.append({
            "step": len(steps) + 1,
            "title": "Rebuild your study routine",
            "action": (
                "Start with one 10–25 minute distraction-free study session "
                "at the same time every day."
            ),
            "reason": (
                "A small consistent routine is easier to maintain than "
                "trying to suddenly study for several hours."
            ),
        })

    # ------------------------------------------------------------
    # STEP 5 — Physical activity
    # ------------------------------------------------------------

    if activity < 0.5:
        steps.append({
            "step": len(steps) + 1,
            "title": "Add small amounts of movement",
            "action": (
                "Begin with a 5–10 minute walk or another comfortable "
                "activity and increase it gradually."
            ),
            "reason": (
                "Small amounts of movement can help break long periods "
                "of sitting and make an active routine easier to build."
            ),
        })

    # ------------------------------------------------------------
    # STEP 6 — Stress
    # ------------------------------------------------------------

    if stress in {"high", "very high"}:
        steps.append({
            "step": len(steps) + 1,
            "title": "Create a stress-management break",
            "action": (
                "Take 5–10 minutes for slow breathing, walking, stretching, "
                "or another calming activity."
            ),
            "reason": (
                "Managing stress separately can make it easier to maintain "
                "improvements in sleep, study, and screen habits."
            ),
        })

    # ------------------------------------------------------------
    # If no major concerns exist
    # ------------------------------------------------------------

    if not steps:
        steps = [
            {
                "step": 1,
                "title": "Protect your current balance",
                "action": (
                    "Continue your current sleep, study, physical activity, "
                    "and screen-use habits."
                ),
                "reason": (
                    "Your current inputs do not show a strong lifestyle warning signal."
                ),
            },
            {
                "step": 2,
                "title": "Keep screen use intentional",
                "action": (
                    "Maintain phone-free periods during meals, study, "
                    "and before sleep."
                ),
                "reason": (
                    "Healthy habits are easier to maintain when they are protected "
                    "from gradual increases in unnecessary screen use."
                ),
            },
            {
                "step": 3,
                "title": "Keep moving",
                "action": (
                    "Continue regular physical activity and choose activities "
                    "that you enjoy."
                ),
                "reason": (
                    "Consistency is more important than making occasional large changes."
                ),
            },
            {
                "step": 4,
                "title": "Review your routine regularly",
                "action": (
                    "Check your sleep, screen time, study, and activity habits "
                    "occasionally and adjust before small problems become bigger."
                ),
                "reason": (
                    "Early adjustments can help preserve an already healthy routine."
                ),
            },
        ]

    return steps


# ============================================================================
# PROFESSIONAL SUPPORT GUIDANCE
# ============================================================================

def _professional_support(score, concerns):
    """
    Provide responsible guidance without diagnosing the user.
    """

    if score >= 7 or len(concerns) >= 4:
        return {
            "show": True,
            "title": "When professional support may help",
            "message": (
                "This assessment is not a medical diagnosis. If these habits "
                "continue to interfere with your sleep, studies, work, relationships, "
                "physical health, or mood, consider talking with a qualified healthcare "
                "or mental-health professional."
            ),
        }

    return {
        "show": False,
        "title": "Professional support",
        "message": (
            "If your routine starts affecting your daily functioning or wellbeing "
            "in a significant way, professional support can be useful."
        ),
    }


# ============================================================================
# MAIN RECOMMENDATION FUNCTION
# ============================================================================

def generate_recommendations(data, score=None):
    """
    Generate the complete personalized recommendation object.

    Parameters
    ----------
    data : dict
        User lifestyle inputs.

    score : float
        Model wellbeing score normalized to 0–10.

    Returns
    -------
    dict
        Structured recommendations for the results page.
    """

    # ------------------------------------------------------------
    # Normalize score
    # ------------------------------------------------------------

    if score is None:
        score = data.get("score", data.get("wellness_score", 0))

    score = _safe_float(score)
    score = max(0.0, min(10.0, score))

    # ------------------------------------------------------------
    # Determine overall band
    # ------------------------------------------------------------

    overall_band = _copy_band(
        _get_band(OVERALL_BANDS, score)
    )

    # ------------------------------------------------------------
    # Calculate supporting interpretation scores
    # ------------------------------------------------------------

    screen_hours = _safe_float(
        data.get(
            "Avg_Daily_Usage_Hours",
            data.get("avg_daily_usage_hours", 0)
        )
    )

    study_hours = _safe_float(
        data.get(
            "Study_Hours",
            data.get("study_hours", 0)
        )
    )

    activity_hours = _safe_float(
        data.get(
            "Physical_Activity_Hours",
            data.get("physical_activity_hours", 0)
        )
    )

    sleep_hours = _safe_float(
        data.get(
            "Sleep_Hours_Per_Night",
            data.get("sleep_hours_per_night", 0)
        )
    )

    unlocks = _safe_float(
        data.get(
            "Daily_Unlocks",
            data.get("daily_unlocks", 0)
        )
    )

    # ------------------------------------------------------------
    # Convert lifestyle values to simple 0–10 interpretation scores
    #
    # These are NOT ML predictions.
    # They are only used to select explanatory guidance.
    # ------------------------------------------------------------

    screen_score = min(10, max(0, screen_hours))

    study_score = min(
        10,
        max(
            0,
            round((4 - study_hours) * 2.5, 2)
        )
    )

    activity_score = min(
        10,
        max(
            0,
            round((1 - activity_hours) * 5, 2)
        )
    )

    # Low sleep receives higher concern score.
    if sleep_hours >= 7:
        sleep_score = 0
    elif sleep_hours >= 6:
        sleep_score = 3
    elif sleep_hours >= 5:
        sleep_score = 6
    else:
        sleep_score = 9

    unlock_score = min(
        10,
        max(
            0,
            round(unlocks / 30, 2)
        )
    )

    # ------------------------------------------------------------
    # Get lifestyle bands
    # ------------------------------------------------------------

    screen_band = _copy_band(
        _get_band(SCREEN_BANDS, screen_score)
    )

    study_band = _copy_band(
        _get_band(STUDY_BANDS, study_score)
    )

    activity_band = _copy_band(
        _get_band(ACTIVITY_BANDS, activity_score)
    )

    # ------------------------------------------------------------
    # Personalized factors
    # ------------------------------------------------------------

    positive_factors = _positive_factors(data)
    concerns = _concerns(data)

    # ------------------------------------------------------------
    # Add combined-pattern concerns
    # ------------------------------------------------------------

    if screen_hours > 7 and sleep_hours < 6:
        concerns.append(
            "High screen use combined with low sleep is an important pattern to address."
        )

    if screen_hours > 7 and study_hours < 2:
        concerns.append(
            "High device use and low study time may be competing for the same limited time."
        )

    if screen_hours > 7 and activity_hours < 0.5:
        concerns.append(
            "High screen use together with very low activity may increase the amount of time spent sedentary."
        )

    # Remove duplicates while preserving order.
    concerns = list(dict.fromkeys(concerns))

    # ------------------------------------------------------------
    # Step-by-step plan
    # ------------------------------------------------------------

    improvement_plan = _step_by_step_plan(data)

    # ------------------------------------------------------------
    # Professional support
    # ------------------------------------------------------------

    professional_support = _professional_support(
        score,
        concerns
    )

    # ------------------------------------------------------------
    # Build final response
    # ------------------------------------------------------------

    return {
        "overall": {
            "score": round(score, 2),
            "label": overall_band["label"],
            "color": overall_band["color"],
            "meaning": overall_band["meaning"],
            "risks": overall_band["risks"],
            "guidance": overall_band["guidance"],
        },

        "positive_factors": positive_factors,

        "concerns": concerns,

        "possible_long_term_effects": overall_band["risks"],

        "improvement_plan": improvement_plan,

        "screen": {
            "score": round(screen_score, 2),
            "label": screen_band["label"],
            "color": screen_band["color"],
            "meaning": screen_band["meaning"],
            "risks": screen_band["risks"],
            "guidance": screen_band["guidance"],
        },

        "study": {
            "score": round(study_score, 2),
            "label": study_band["label"],
            "color": study_band["color"],
            "meaning": study_band["meaning"],
            "risks": study_band["risks"],
            "guidance": study_band["guidance"],
        },

        "activity": {
            "score": round(activity_score, 2),
            "label": activity_band["label"],
            "color": activity_band["color"],
            "meaning": activity_band["meaning"],
            "risks": activity_band["risks"],
            "guidance": activity_band["guidance"],
        },

        "sleep": {
            "hours": sleep_hours,
            "meaning": (
                "Your sleep duration is an important part of your overall "
                "digital wellbeing routine."
            ),
            "guidance": (
                "Aim for a consistent sleep schedule and reduce recreational "
                "screen use before bedtime."
            ),
        },

        "phone_use": {
            "daily_unlocks": unlocks,
            "meaning": (
                "Frequent phone checking can interrupt focused activities "
                "even when total screen time is not extremely high."
            ),
            "guidance": (
                "Turn off non-essential notifications and create phone-free "
                "periods during study, meals, and before sleep."
            ),
        },

        "professional_support": professional_support,

        "gauge_stops": GAUGE_STOPS,

        "disclaimer": (
            "This assessment is an educational wellbeing tool based on the "
            "information entered and the trained machine-learning model. "
            "It does not diagnose depression, anxiety, addiction, sleep disorders, "
            "or any other medical condition."
        ),
    }