# ==========================================
# JOBSHIELD AI - SCAM DETECTOR
# File: modules/scam_detector.py
# ==========================================

from dataclasses import dataclass


@dataclass
class ScamAnalysis:
    level: str
    score: int
    advice: list

SCAM_KEYWORDS = {
    # English scam keywords
    "registration fee": 25,
    "processing fee": 25,
    "pay now": 20,
    "urgent payment": 25,
    "otp": 30,
    "upi pin": 30,
    "bank details": 25,
    "password": 25,
    "guaranteed job": 15,
    "no interview": 15,
    "limited vacancies": 10,
    "job offer": 5,
    "training fee": 20,
    "security deposit": 25,
    "work from home fee": 25,

    # Telugu scam keywords
    "డబ్బులు కట్టండి": 25,
    "రిజిస్ట్రేషన్ ఫీజు": 25,
    "ఉద్యోగం ఖాయం": 15,
    "ఓటిపి": 30,
    "బ్యాంక్ వివరాలు": 25,
    "ముందుగా డబ్బులు": 25,
    "ఉద్యోగం కోసం ఫీజు": 25
}


def detect_scam(message):

    if not isinstance(message, str) or not message.strip():
        return {
            "risk_score": 0,
            "risk_level": "LOW RISK",
            "detected_flags": []
        }

    message_lower = message.lower()

    risk_score = 0
    detected_flags = []

    # Check scam keywords
    for keyword, score in SCAM_KEYWORDS.items():

        if keyword.lower() in message_lower:

            risk_score += score
            detected_flags.append(keyword)

    # Maximum risk score is 100
    risk_score = min(risk_score, 100)

    # Determine risk level
    if risk_score >= 60:
        risk_level = "HIGH RISK"

    elif risk_score >= 30:
        risk_level = "MEDIUM RISK"

    else:
        risk_level = "LOW RISK"

    return {
        "risk_score": risk_score,
        "risk_level": risk_level,
        "detected_flags": detected_flags
    }


def find_warning_signals(message):
    """Return named warning categories for text used by the unit-test API."""

    if not isinstance(message, str):
        return []

    text = message.lower()
    signals = []

    payment_terms = [
        "registration fee", "processing fee", "pay now",
        "training fee", "security deposit", "work from home fee",
        "urgent payment", "advance payment", "interview fee",
    ]
    if any(term in text for term in payment_terms):
        signals.append("advance payment")

    if any(term in text for term in ("otp", "upi pin", "password", "bank details")):
        signals.append("sensitive information request")

    if any(term in text for term in ("guaranteed job", "no interview")):
        signals.append("unverified recruitment")

    if any(term in text for term in ("limited vacancies", "act now", "today only")):
        signals.append("urgency or pressure")

    return signals


def analyze_offer(message):
    """Compatibility API for callers and tests that use the test-suite model."""

    result = detect_scam(message)
    score = result["risk_score"]
    warning_count = len(find_warning_signals(message))

    if warning_count >= 2:
        score = max(score, 60)

    if score >= 60:
        level = "HIGH"
    elif score >= 15:
        level = "MEDIUM"
    else:
        level = "LOW"

    if level == "LOW":
        advice = [
            "No major scam indicators were found.",
            "Recruiter and company verification is not verification of a complete offer.",
        ]
    else:
        advice = [
            "Do not pay fees or share OTPs, passwords, or bank details.",
            "Verify the recruiter and company independently.",
        ]

    return ScamAnalysis(level=level, score=score, advice=advice)


# ==========================================
# TESTING SECTION
# ==========================================

if __name__ == "__main__":

    print("\n================================")
    print("       JOBSHIELD AI")
    print("       SCAM DETECTOR TEST")
    print("================================")

    test_message = """
    Congratulations! You got a guaranteed job.
    Pay registration fee now.
    Send your OTP and UPI PIN.
    """

    print("\nTesting Message:")
    print(test_message)

    result = detect_scam(test_message)

    print("\n---------- TEST RESULT ----------")

    print("Risk Score:", result["risk_score"])

    print("Risk Level:", result["risk_level"])

    print("Detected Flags:", result["detected_flags"])

    print("--------------------------------")
