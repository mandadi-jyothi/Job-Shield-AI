import streamlit as st  # type: ignore[import-not-found]


def show_homepage():
    """Display the JobShield AI homepage."""

    st.markdown("""
        <style>
        .hero {
            background: linear-gradient(135deg, #fff3e8, #ffffff);
            padding: 30px;
            border-radius: 18px;
            border: 1px solid #ffe0c2;
            text-align: center;
        }
        .hero h1 {
            color: #e87516;
            font-size: 42px;
            margin-bottom: 8px;
        }
        .hero p {
            color: #555;
            font-size: 17px;
        }
        .feature {
            background: #ffffff;
            border: 1px solid #eeeeee;
            padding: 18px;
            border-radius: 14px;
            min-height: 125px;
        }
        </style>
    """, unsafe_allow_html=True)

    st.markdown("""
        <div class="hero">
            <h1>🛡️ JobShield AI</h1>
            <p>Your Smart Protection Against Fake Job Offers</p>
            <p>Detect job scams. Protect your future.</p>
        </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.subheader("Welcome to JobShield AI")
    st.write(
        "Check suspicious job offers using text, screenshots "
        "and voice input. Get risk alerts and safety recommendations."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
            <div class="feature">
                <h3>📝 Text Scan</h3>
                <p>Analyze suspicious job messages.</p>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
            <div class="feature">
                <h3>📷 Image Scan</h3>
                <p>Extract and check text from screenshots.</p>
            </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
            <div class="feature">
                <h3>🎤 Voice Scan</h3>
                <p>Convert spoken job offers into text.</p>
            </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.info(
        "Safety Tip: Never pay money or share OTPs "
        "to secure a job."
    )