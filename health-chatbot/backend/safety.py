# Simple safety filter (basic internship-level protection)

BLOCKED_KEYWORDS = [
    "suicide", "kill myself", "overdose", "self harm"
]

def is_safe_input(user_input):
    text = user_input.lower()
    for word in BLOCKED_KEYWORDS:
        if word in text:
            return False
    return True


def safe_output(response):
    risky_phrases = [
        "take 10 tablets", "high dosage", "self-medicate"
    ]

    for phrase in risky_phrases:
        if phrase in response.lower():
            return " Please consult a medical professional for safe guidance."
    
    return response