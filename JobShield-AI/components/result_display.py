import streamlit as st


def show_result(result):
    """Display JobShield AI scam analysis results."""

    if not isinstance(result, dict):
        st.error("Invalid analysis result.")
        return

    risk_level = str(result.get("risk_level", "LOW")).upper()
    risk_score = result.get("risk_score", result.get("score", 0))

    if not isinstance(risk_score, (int, float)):
        risk_score = 0

    risk_score = max(0, min(100, int(risk_score)))

    colors = {
        "HIGH": "#dc2626",
        "MEDIUM": "#f59e0b",
        "LOW": "#16a34a",
    }

    color = colors.get(risk_level, "#64748b")

    st.markdown(f"""
        <div style="
            background:#ffffff;
            border:2px solid {color};
            border-radius:15px;
            padding:22px;
            text-align:center;
        ">
            <h2 style="color:{color};">
                {risk_level} RISK
            </h2>
            <h1 style="color:{color};">
                {risk_score}/100
            </h1>
            <p>Job Scam Risk Assessment</p>
        </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.progress(risk_score)

    st.subheader("⚠️ Warning Signs")

    reasons = result.get("reasons", [])

    if isinstance(reasons, str):
        reasons = [reasons]

    if reasons:
        for reason in reasons:
            st.warning(str(reason).replace("_", " ").title())
    else:
        st.write("No specific warning signs were returned.")

    st.subheader("🛡️ Safety Recommendations")

    recommendations = result.get("recommendations", [])

    if isinstance(recommendations, str):
        recommendations = [recommendations]

    if recommendations:
        for recommendation in recommendations:
            st.write("✅", recommendation)
    else:
        st.write("Verify the recruiter and company independently.")

    st.caption(
        "This is an automated preliminary assessment, "
        "not a guarantee that a job offer is genuine or fraudulent."
    )
