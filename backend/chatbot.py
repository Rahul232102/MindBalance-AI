
import os
import re
import requests

from dotenv import load_dotenv

try:
    from .faq_data import find_faq_answer
except ImportError:
    from faq_data import find_faq_answer


# ============================================================
# LOAD ENVIRONMENT
# ============================================================

load_dotenv()


# ============================================================
# MISTRAL CONFIGURATION
# ============================================================

MISTRAL_API_KEY = os.getenv(
    "MISTRAL_API_KEY",
    ""
).strip()


MISTRAL_MODEL = os.getenv(
    "MISTRAL_MODEL",
    "mistral-small-latest"
).strip()


MISTRAL_URL = (
    "https://api.mistral.ai/v1/chat/completions"
)


# ============================================================
# QUESTION CATEGORIES
# ============================================================

GREETING_WORDS = [
    "hello",
    "hi",
    "hey",
    "hii",
    "hiii",
    "namaste",
    "good morning",
    "good afternoon",
    "good evening",
]


QUESTION_CATEGORIES = {

    "good question": [

        "what",
        "why",
        "how",
        "which",
        "can",
        "should",
        "does",
        "do",
        "is",
        "are",
        "explain",
        "tell me",
        "meaning",
        "difference",
        "improve",
        "reduce",
        "increase",
        "help me",
    ],

    "general question": []

}


# ============================================================
# CLEAN TEXT
# ============================================================

def clean_text(text: str):

    text = text.lower().strip()

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text


# ============================================================
# QUESTION LABEL
# ============================================================

def get_label(question: str):

    q = clean_text(question)

    # --------------------------------------------------------
    # Empty
    # --------------------------------------------------------

    if not q:
        return "general question"


    # --------------------------------------------------------
    # Greeting
    # --------------------------------------------------------

    for greeting in GREETING_WORDS:

        if q == greeting:
            return "general question"


    # --------------------------------------------------------
    # Real question indicators
    # --------------------------------------------------------

    question_indicators = [
        "what ",
        "why ",
        "how ",
        "which ",
        "when ",
        "where ",
        "who ",
        "can ",
        "could ",
        "should ",
        "does ",
        "do ",
        "is ",
        "are ",
        "explain ",
        "tell me ",
        "help me ",
    ]


    for indicator in question_indicators:

        if q.startswith(indicator):
            return "good question"


    # --------------------------------------------------------
    # Keyword based useful question
    # --------------------------------------------------------

    useful_topics = [

        "score",
        "wellbeing",
        "digital wellbeing",
        "screen time",
        "screen",
        "phone",
        "mobile",
        "sleep",
        "study",
        "stress",
        "exercise",
        "physical activity",
        "machine learning",
        "model",
        "prediction",
        "healthy",
        "routine",
        "habits",
        "improve",
        "reduce",
        "increase",
    ]


    for topic in useful_topics:

        if topic in q:
            return "good question"


    # --------------------------------------------------------
    # Default
    # --------------------------------------------------------

    return "general question"


# ============================================================
# LOCAL ANSWER
# ============================================================

def fallback_answer(question: str):

    q = clean_text(question)


    # --------------------------------------------------------
    # Greetings
    # --------------------------------------------------------

    for greeting in GREETING_WORDS:

        if q == greeting:

            return (
                "Hello! I am MindBot. "
                "I can help you understand your wellbeing score, "
                "screen time, sleep, study habits, stress, physical "
                "activity and healthier digital routines."
            )


    # --------------------------------------------------------
    # Sleep
    # --------------------------------------------------------

    if (
        "sleep" in q
        or "sleeping" in q
    ):

        return (
            "For better sleep, try maintaining a consistent sleep "
            "schedule and reducing unnecessary screen use before "
            "bedtime. A calm screen-free wind-down period can also help."
        )


    # --------------------------------------------------------
    # Screen time
    # --------------------------------------------------------

    if (
        "screen" in q
        or "device usage" in q
        or "mobile usage" in q
    ):

        return (
            "To reduce unnecessary screen time, turn off non-essential "
            "notifications, set app limits and create phone-free periods "
            "during study, meals and sleep."
        )


    # --------------------------------------------------------
    # Phone
    # --------------------------------------------------------

    if (
        "phone" in q
        or "mobile" in q
        or "unlock" in q
    ):

        return (
            "Try checking your phone at planned times instead of "
            "repeatedly. Turning off non-essential notifications and "
            "keeping your phone away during focused work can help."
        )


    # --------------------------------------------------------
    # Study
    # --------------------------------------------------------

    if (
        "study" in q
        or "concentration" in q
        or "focus" in q
    ):

        return (
            "For better study focus, use short distraction-free "
            "sessions and keep your phone away from your workspace. "
            "Take planned breaks rather than repeatedly checking "
            "your phone."
        )


    # --------------------------------------------------------
    # Stress
    # --------------------------------------------------------

    if "stress" in q:

        return (
            "For everyday stress management, try short breaks, "
            "breathing exercises, physical activity, outdoor time "
            "and conversations with people you trust."
        )


    # --------------------------------------------------------
    # Physical activity
    # --------------------------------------------------------

    if (
        "exercise" in q
        or "physical activity" in q
        or "workout" in q
    ):

        return (
            "Regular physical activity can support a balanced routine. "
            "Even walking, stretching or a short exercise session can "
            "be a useful way to add movement to your day."
        )


    # --------------------------------------------------------
    # Score
    # --------------------------------------------------------

    if (
        "score" in q
        or "prediction" in q
    ):

        return (
            "Your wellbeing score is generated from the lifestyle "
            "information you provide to the trained machine-learning "
            "model. It should be treated as a wellbeing indicator, "
            "not a medical diagnosis."
        )


    # --------------------------------------------------------
    # Machine learning
    # --------------------------------------------------------

    if (
        "machine learning" in q
        or "model" in q
    ):

        return (
            "The machine-learning model learns patterns from lifestyle "
            "and digital behaviour data. WellSync AI uses features such "
            "as study hours, device usage, phone unlocks, sleep, physical "
            "activity and stress to estimate a wellbeing score."
        )


    # --------------------------------------------------------
    # Healthy routine
    # --------------------------------------------------------

    if (
        "routine" in q
        or "habit" in q
        or "healthy" in q
    ):

        return (
            "A healthier daily routine can include consistent sleep, "
            "focused study periods, regular physical activity, planned "
            "screen breaks and some offline time for hobbies, friends "
            "or relaxation."
        )


    # --------------------------------------------------------
    # General
    # --------------------------------------------------------

    return (
        "I can help you with WellSync AI, the machine-learning score, "
        "screen time, sleep, study habits, phone usage, physical "
        "activity, stress and healthier digital routines. "
        "Try asking a specific question such as "
        "\"How can I reduce screen time?\""
    )


# ============================================================
# ASK MISTRAL
# ============================================================

def ask_mistral(question: str):

    # No API key
    if not MISTRAL_API_KEY:
        return None


    headers = {

        "Authorization":
            f"Bearer {MISTRAL_API_KEY}",

        "Content-Type":
            "application/json",

    }


    payload = {

        "model":
            MISTRAL_MODEL,

        "messages": [

            {
                "role": "system",

                "content": (
                    "You are MindBot, a friendly AI assistant "
                    "inside WellSync AI, a digital wellbeing "
                    "machine-learning application.\n\n"

                    "Your job is to answer the user's actual "
                    "question, not repeat a generic description.\n\n"

                    "You can discuss:\n"
                    "- digital wellbeing\n"
                    "- wellbeing score\n"
                    "- machine learning\n"
                    "- screen time\n"
                    "- phone usage\n"
                    "- sleep\n"
                    "- study habits\n"
                    "- physical activity\n"
                    "- stress\n"
                    "- healthy routines\n"
                    "- the WellSync AI application\n\n"

                    "Answer directly and naturally.\n"
                    "Use simple language.\n"
                    "Do not repeat the same answer for unrelated questions.\n"
                    "Do not diagnose medical or mental health conditions.\n"
                    "For medical concerns, suggest speaking with a qualified professional.\n"
                    "Keep normal answers around 2 to 5 short sentences."
                )
            },

            {
                "role": "user",

                "content":
                    question
            }

        ],

        "temperature":
            0.5,

        "max_tokens":
            300,
    }


    try:

        response = requests.post(

            MISTRAL_URL,

            headers=headers,

            json=payload,

            timeout=20,
        )


        # ----------------------------------------------------
        # RATE LIMIT
        # ----------------------------------------------------

        if response.status_code == 429:

            print(
                "Mistral API rate limit reached. "
                "Using local fallback."
            )

            return None


        # ----------------------------------------------------
        # INVALID KEY
        # ----------------------------------------------------

        if response.status_code in [401, 403]:

            print(
                "Mistral API authentication failed. "
                "Using local fallback."
            )

            return None


        # ----------------------------------------------------
        # SERVER ERROR
        # ----------------------------------------------------

        if response.status_code >= 500:

            print(
                "Mistral server error. "
                "Using local fallback."
            )

            return None


        # ----------------------------------------------------
        # OTHER ERROR
        # ----------------------------------------------------

        if response.status_code != 200:

            print(
                "Mistral HTTP error:",
                response.status_code
            )

            return None


        # ----------------------------------------------------
        # JSON
        # ----------------------------------------------------

        result = response.json()


        choices = result.get(
            "choices",
            []
        )


        if not choices:
            return None


        message = choices[0].get(
            "message",
            {}
        )


        answer = message.get(
            "content",
            ""
        )


        if not answer:

            return None


        return answer.strip()


    except requests.exceptions.Timeout:

        print(
            "Mistral request timed out. "
            "Using local fallback."
        )

        return None


    except requests.exceptions.ConnectionError:

        print(
            "Could not connect to Mistral. "
            "Using local fallback."
        )

        return None


    except requests.exceptions.RequestException as error:

        print(
            "Mistral request error:",
            error
        )

        return None


    except Exception as error:

        print(
            "Unexpected chatbot error:",
            error
        )

        return None


# ============================================================
# MAIN CHAT FUNCTION
# ============================================================

def chat(question: str):

    question = question.strip()


    # --------------------------------------------------------
    # Empty question
    # --------------------------------------------------------

    if not question:

        return {

            "success":
                False,

            "label":
                "general question",

            "source":
                "local",

            "answer":
                "Please type a question first."

        }


    # --------------------------------------------------------
    # Label
    # --------------------------------------------------------

    label = get_label(
        question
    )


    # --------------------------------------------------------
    # FAQ
    # --------------------------------------------------------

    faq_answer = find_faq_answer(
        question
    )


    if faq_answer:

        return {

            "success":
                True,

            "label":
                label,

            "source":
                "faq",

            "answer":
                faq_answer,

        }


    # --------------------------------------------------------
    # MISTRAL
    # --------------------------------------------------------

    mistral_answer = ask_mistral(
        question
    )


    if mistral_answer:

        return {

            "success":
                True,

            "label":
                label,

            "source":
                "mistral",

            "answer":
                mistral_answer,

        }


    # --------------------------------------------------------
    # LOCAL FALLBACK
    # --------------------------------------------------------

    return {

        "success":
            True,

        "label":
            label,

        "source":
            "local",

        "answer":
            fallback_answer(
                question
            ),

    }

