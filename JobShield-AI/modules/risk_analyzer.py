"""
JobShield AI - Risk Analyzer
Evaluates suspicious job offers and returns a risk level.
"""

import re


HIGH_RISK_PATTERNS = {
    "upfront payment": [
        r"\bregistration fee\b",
        r"\bpay.*(?:fee|money|amount)\b",
        r"\bsecurity deposit\b",
        r"\btraining fee\b",
        r"\bపని కోసం డబ్బు\b",
        r"\bరిజిస్ట్రేషన్ ఫీజు\b",
        r"\bముందుగా డబ్బు\b",
    ],
    "sensitive information request": [
        r"\bshare.*(?:otp|password|pin)\b",
        r"\b(?:otp|password|pin).*(?:send|share)\b",
        r"\bbank details\b",
        r"\bcard details\b",
        r"\bఆటీపీ\b",
        r"\bపాస్‌వర్డ్\b",
        r"\bబ్యాంక్ వివరాలు\b",
    ],
    "suspicious payment link": [
        r"\bclick.*(?:payment|pay|verify).*link\b",
        r"\bpay.*through.*link\b",
    ],
}

MEDIUM_RISK_PATTERNS = {
    "unrealistic salary promise": [
        r"\b(?:earn|get).{0,20}(?:\d{2,3}\s*lpa|\d{2,3}\s*lakhs)\b",
        r"\bhigh salary.*no experience\b",
        r"\bguaranteed income\b",
    ],
    "urgency or pressure": [
        r"\b(?:urgent|immediately|limited slots|act now|today only)\b",
        r"\bవెంటనే\b",
        r"\bఅత్యవసరం\b",
        r"\bఈరోజే\b",
    ],
    "unverified recruitment": [
        r"\bno interview\b",
        r"\bjob confirmed without interview\b",
        r"\bselected without interview\b",
    ],
}


def _find_matches(text, pattern_groups):
    """Find matching scam indicators."""
    found = []

    for category, patterns in pattern_groups.items():
        for pattern in patterns:
            if re.search(pattern, text, re.IGNORECASE):
                found.append(category)
                break

    return found


def analyze_risk(text, scam_result=None):
    """
    Analyze a job offer.

    Args:
        text (str): Job offer text.
        scam_result (dict, optional): Result from scam_detector.py.

    Returns:
        dict: Risk level, score, reasons and safety advice.
    """

    if not isinstance(text, str) or not text.strip():
        return {
            "risk_level": "LOW",
            "risk_score": 0,
            "reasons": ["No job offer text was provided."],
            "recommendations": ["Enter a job offer to analyze it."],
        }

    high_matches = _find_matches(text, HIGH_RISK_PATTERNS)
    medium_matches = _find_matches(text, MEDIUM_RISK_PATTERNS)

    score = (len(high_matches) * 35) + (len(medium_matches) * 15)

    # Incorporate an existing scam detector score, if supplied.
    if isinstance(scam_result, dict):
        detector_score = scam_result.get("score")
        if isinstance(detector_score, (int, float)):
            score = max(score, min(int(detector_score), 100))

    score = min(score, 100)

    if high_matches or score >= 60:
        risk_level = "HIGH"
    elif medium_matches or score >= 25:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    reasons = high_matches + medium_matches

    if not reasons:
        reasons.append("No matching warning signs were found by this basic rule-based check.")

    if risk_level == "HIGH":
        recommendations = [
            "Do not pay any registration, security or training fee.",
            "Do not share OTPs, passwords or bank details.",
            "Verify the company using its official website and contact details.",
            "Do not click suspicious payment or verification links.",
        ]
    elif risk_level == "MEDIUM":
        recommendations = [
            "Verify the recruiter and company before proceeding.",
            "Ask for an official job description and company email.",
            "Be careful with urgent offers and unusually high salary promises.",
            "Never pay money to secure a job.",
        ]
    else:
        recommendations = [
            "No major warning signs were detected by this basic check.",
            "Still verify the company and recruiter independently.",
            "Never share OTPs, passwords or pay money for a job.",
        ]

    return {
        "risk_level": risk_level,
        "risk_score": score,
        "reasons": reasons,
        "recommendations": recommendations,
    }


if __name__ == "__main__":
    sample_offer = (
        "Congratulations! You are selected. Pay a registration fee "
        "immediately to confirm your job."
    )

    result = analyze_risk(sample_offer)

    print("JOBSHIELD AI - RISK ANALYSIS")
    print("Risk level:", result["risk_level"])
    print("Risk score:", result["risk_score"])
    print("Reasons:", result["reasons"])
    print("Recommendations:", result["recommendations"])
