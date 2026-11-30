import streamlit as st

from modules.scam_detector import detect_scam
from modules.risk_analyzer import analyze_risk
from modules.image_analyzer import extract_text_from_image
from modules.translator import translate_text

from components.voice_input import transcribe_audio
from components.homepage import show_homepage
from components.result_display import show_result


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="JobShield AI",
    page_icon="🛡️",
    layout="wide"
)


# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #071426, #102b46);
    color: white;
}

h1, h2, h3, p, label {
    color: white;
}

.stButton > button {
    background: linear-gradient(90deg, #00c896, #00a6a6);
    color: #001c2b;
    font-weight: bold;
    border-radius: 10px;
    border: none;
    padding: 10px;
}

.stButton > button:hover {
    transform: scale(1.02);
    box-shadow: 0 0 12px #00c896;
}

div[data-testid="stTextArea"] textarea {
    background-color: #f4f8fc;
    color: #102030;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LANGUAGE CONFIGURATION
# ==========================================

language = st.selectbox(
    "Choose Your Language / భాషను ఎంచుకోండి",
    ["English", "తెలుగు"]
)

is_telugu = language == "తెలుగు"

speech_language = "te-IN" if is_telugu else "en-IN"


# ==========================================
# TRANSLATION HELPER
# ==========================================

def display_translation(text):

    if is_telugu:
        try:
            return translate_text(str(text), "te")
        except Exception:
            return str(text)

    return str(text)


# ==========================================
# CENTRAL ANALYSIS FUNCTION
# ==========================================

def analyze_job_offer(message):

    if not isinstance(message, str) or not message.strip():
        return None

    # Step 1: Scam detection
    scam_result = detect_scam(message)

    # Step 2: Risk analysis
    risk_result = analyze_risk(
        message,
        scam_result={
            "score": scam_result.get("risk_score", 0)
        }
    )

    # Step 3: Combine warning signs
    reasons = list(risk_result.get("reasons", []))

    for flag in scam_result.get("detected_flags", []):
        if flag not in reasons:
            reasons.append(flag)

    # Step 4: Prepare final result
    return {
        "risk_level": risk_result.get("risk_level", "LOW"),
        "risk_score": risk_result.get("risk_score", 0),
        "reasons": [
            display_translation(reason)
            for reason in reasons
        ],
        "recommendations": [
            display_translation(item)
            for item in risk_result.get("recommendations", [])
        ]
    }


# ==========================================
# DISPLAY ANALYSIS
# ==========================================

def display_analysis(message):

    result = analyze_job_offer(message)

    if result is None:
        st.warning(
            "దయచేసి ఉద్యోగ సమాచారం నమోదు చేయండి."
            if is_telugu
            else "Please provide job offer information."
        )
        return

    st.divider()

    st.header(
        "విశ్లేషణ ఫలితం"
        if is_telugu
        else "Analysis Result"
    )

    show_result(result)

    st.caption(
        "ఇది ప్రాథమిక పరిశీలన మాత్రమే. కంపెనీని స్వతంత్రంగా ధృవీకరించండి."
        if is_telugu
        else "This is a preliminary screening tool. Verify the company independently."
    )


# ==========================================
# HOMEPAGE
# ==========================================

show_homepage()

st.divider()

st.header(
    "ఉద్యోగ ఆఫర్‌ను పరిశీలించండి"
    if is_telugu
    else "Check a Job Offer"
)

st.write(
    "Text, Screenshot లేదా Voice ద్వారా ఉద్యోగ ఆఫర్‌ను పరీక్షించండి."
    if is_telugu
    else "Analyze a job offer using Text, Screenshot or Voice."
)


# ==========================================
# INPUT TABS
# ==========================================

text_tab, image_tab, voice_tab = st.tabs([
    "📝 Text Analysis",
    "📷 Screenshot Analysis",
    "🎤 Voice Analysis"
])


# ==========================================
# 1. TEXT ANALYSIS
# ==========================================

with text_tab:

    st.subheader(
        "ఉద్యోగ మెసేజ్ నమోదు చేయండి"
        if is_telugu
        else "Enter Job Offer Message"
    )

    job_message = st.text_area(
        "Job Offer",
        placeholder=(
            "ఉద్యోగ ఆఫర్ మెసేజ్ ఇక్కడ నమోదు చేయండి..."
            if is_telugu
            else "Paste your job offer message here..."
        ),
        height=180,
        key="job_text"
    )

    if st.button(
        "విశ్లేషించండి" if is_telugu else "Analyze Job Offer",
        key="text_analyze",
        use_container_width=True
    ):

        if job_message.strip():
            with st.spinner("Analyzing job offer..."):
                display_analysis(job_message)
        else:
            st.warning(
                "దయచేసి మెసేజ్ నమోదు చేయండి."
                if is_telugu
                else "Please enter a job offer message."
            )


# ==========================================
# 2. IMAGE / SCREENSHOT ANALYSIS
# ==========================================

with image_tab:

    st.subheader(
        "ఉద్యోగ ఆఫర్ స్క్రీన్‌షాట్ అప్‌లోడ్ చేయండి"
        if is_telugu
        else "Upload Job Offer Screenshot"
    )

    uploaded_image = st.file_uploader(
        "Upload PNG or JPG",
        type=["png", "jpg", "jpeg"],
        key="job_image"
    )

    if uploaded_image is not None:

        st.image(
            uploaded_image,
            caption="Uploaded Job Screenshot",
            use_container_width=True
        )

        if st.button(
            "స్క్రీన్‌షాట్ పరిశీలించండి"
            if is_telugu
            else "Analyze Screenshot",
            key="image_analyze",
            use_container_width=True
        ):

            with st.spinner("Extracting text using OCR..."):

                ocr_result = extract_text_from_image(
                    uploaded_image,
                    language="eng+tel"
                )

            if ocr_result["success"]:

                extracted_text = ocr_result["extracted_text"]

                st.success(
                    "టెక్స్ట్ విజయవంతంగా పొందబడింది."
                    if is_telugu
                    else "Text extracted successfully."
                )

                st.subheader("Extracted Text")
                st.text_area(
                    "OCR Text",
                    value=extracted_text,
                    height=150,
                    disabled=True
                )

                display_analysis(extracted_text)

            else:
                st.error(ocr_result["message"])


# ==========================================
# 3. VOICE ANALYSIS
# ==========================================

with voice_tab:

    st.subheader(
        "మీ ఉద్యోగ ఆఫర్‌ను మాట్లాడండి"
        if is_telugu
        else "Speak Your Job Offer"
    )

    st.info(
        "రికార్డింగ్ ప్రారంభించి ఉద్యోగ ఆఫర్ గురించి మాట్లాడండి."
        if is_telugu
        else "Record your voice and speak about the job offer."
    )

    audio_file = None

    # Native Streamlit microphone recorder
    if hasattr(st, "audio_input"):

        audio_file = st.audio_input(
            "Record your voice",
            key="voice_recorder"
        )

    else:

        st.warning(
            "మీ Streamlit versionలో microphone recorder అందుబాటులో లేదు. WAV audio upload చేయండి."
            if is_telugu
            else "Microphone recording is unavailable in this Streamlit version. Upload a WAV file."
        )

        audio_file = st.file_uploader(
            "Upload WAV audio",
            type=["wav"],
            key="voice_upload"
        )

    if audio_file is not None:

        st.audio(audio_file)

        if st.button(
            "వాయిస్ విశ్లేషించండి"
            if is_telugu
            else "Analyze Voice",
            key="voice_analyze",
            use_container_width=True
        ):

            with st.spinner("Converting voice to text..."):

                voice_result = transcribe_audio(
                    audio_file,
                    language=speech_language
                )

            if voice_result["success"]:

                recognized_text = voice_result["text"]

                st.success(
                    "మీ వాయిస్ టెక్స్ట్‌గా మార్చబడింది."
                    if is_telugu
                    else "Voice converted into text successfully."
                )

                st.text_area(
                    "Recognized Speech",
                    value=recognized_text,
                    height=120,
                    disabled=True
                )

                display_analysis(recognized_text)

            else:
                st.error(voice_result["error"])


# ==========================================
# SAFETY INFORMATION
# ==========================================

st.divider()

st.header(
    "⚠️ భద్రతా సూచనలు"
    if is_telugu
    else "⚠️ Stay Safe"
)

safety_points = [
    "ఉద్యోగం కోసం డబ్బులు చెల్లించవద్దు."
    if is_telugu
    else "Never pay money to get a job.",

    "OTP, Password లేదా UPI PIN ఎవరికీ చెప్పవద్దు."
    if is_telugu
    else "Never share OTPs, passwords or UPI PINs.",

    "రిక్రూటర్ మరియు కంపెనీని ధృవీకరించండి."
    if is_telugu
    else "Verify recruiters and companies independently."
]

for point in safety_points:
    st.write("🛡️", point)


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "JobShield AI | Protecting Job Seekers"
)
