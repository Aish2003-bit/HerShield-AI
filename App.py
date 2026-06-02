import streamlit as st
import pandas as pd
import plotly.express as px
import os
from openai import OpenAI

st.set_page_config(page_title="HerShield-AI", layout="wide")

st.title("🛡️ HerShield-AI")
st.subheader("Dual-Mode Women Safety & Emergency Intelligence System")

language = st.sidebar.selectbox("Select Language", ["English", "Telugu", "Hindi"])

unsafe_zones = pd.DataFrame({
    "Area": ["Koti Womens College", "Sultan Bazaar", "Kacheguda", "Nampally", "Secunderabad Railway Station", "Ameerpet", "MGBS Bus Stand", "Dilsukhnagar", "Charminar", "Tank Bund", "Punjagutta", "Begumpet", "Madhapur", "Hitech City", "Kukatpally", "Hostel Road"],
    "Latitude": [17.38281, 17.38420, 17.38590, 17.39240, 17.43990, 17.43750, 17.37950, 17.36880, 17.36160, 17.42390, 17.42830, 17.44470, 17.44830, 17.44350, 17.49480, 17.38150],
    "Longitude": [78.48636, 78.49000, 78.49830, 78.47160, 78.49830, 78.44830, 78.48670, 78.52470, 78.47470, 78.47380, 78.44850, 78.46220, 78.39080, 78.37720, 78.39960, 78.48400],
    "Risk Level": ["Safe", "High", "Moderate", "Moderate", "High", "Moderate", "High", "High", "High", "Moderate", "Moderate", "Safe", "Safe", "Safe", "Moderate", "Moderate"],
    "Incidents": [2, 12, 7, 6, 14, 8, 15, 13, 11, 5, 7, 3, 2, 2, 6, 5]
})

mode = st.sidebar.radio(
    "Select Mode",
    ["Emergency Mode", "Location Safety Check", "Non-Emergency Mode", "Unsafe Zone Dashboard", "Incident Report", "About System"]
)

def openai_response(user_text, language):
    try:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            return None

        client = OpenAI(api_key=api_key)

        response = client.responses.create(
            model="gpt-5.5",
            instructions=f"""
You are HerShield-AI, a calm women safety companion.
Reply in {language}.
Give emotional support, safety advice, what not to do, and whether Emergency Mode is needed.
Keep it short, practical, and supportive.
Never blame the user.
""",
            input=user_text
        )

        return response.output_text

    except Exception:
        return None

def ai_response(text, language):
    text = text.lower()

    emergency_words = ["assault", "attack", "hurt", "fear", "unsafe", "danger", "violence", "rape", "force", "kidnap"]
    stalking_words = ["following", "stalking", "watching", "tracking", "chasing"]
    harassment_words = ["harassment", "abuse", "misbehave", "comment", "touch", "tease"]
    emotional_words = ["scared", "afraid", "panic", "crying", "trauma", "anxiety", "nervous"]

    if any(word in text for word in emergency_words):
        return """
🚨 **High-risk safety concern detected**

- Switch to Emergency Mode immediately if danger is active
- Move toward a public or crowded area
- Call 112 or 100
- Inform a trusted person immediately
- Do not stay alone with the person you fear
"""

    elif any(word in text for word in stalking_words):
        return """
⚠️ **Possible stalking situation detected**

- Do not go home directly
- Move toward a crowded/public area
- Stay on call with someone trusted
- Avoid isolated routes
- Use Emergency Mode if the person is still nearby
"""

    elif any(word in text for word in harassment_words):
        return """
⚠️ **Harassment-related concern detected**

- Do not handle it alone
- Save evidence if possible
- Note date, time, place, and person details
- Report through authority, police, or women helpline
"""

    elif any(word in text for word in emotional_words):
        return """
💙 **Emotional distress detected**

- Sit somewhere safe
- Take slow breaths
- Talk to someone trusted
- Do not blame yourself
- If danger is active, use Emergency Mode
"""

    else:
        return """
✅ **General safety guidance**

- Stay in public areas
- Share your location with trusted contacts
- Avoid isolated routes
- Report unsafe areas if needed
"""

if mode == "Emergency Mode":
    st.header("🚨 Emergency Mode")
    st.warning("This mode is for active danger situations.")
    st.info("Prototype Note: GPS and authority integration are simulated.")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📍 Unsafe Zone Monitoring")
        st.map(unsafe_zones.rename(columns={"Latitude": "lat", "Longitude": "lon"}))

        current_area = st.selectbox("Select Current Area", unsafe_zones["Area"])
        selected = unsafe_zones[unsafe_zones["Area"] == current_area].iloc[0]

        st.write("Current Area:", selected["Area"])
        st.write("Risk Level:", selected["Risk Level"])
        st.write("Reported Incidents:", selected["Incidents"])

        if selected["Risk Level"] == "High":
            st.error("⚠️ HIGH RISK ZONE DETECTED")
            st.write("Unsafe zone notification sent.")
            st.write("Very low public activity detected nearby.")
            st.write("Move toward a crowded/public location.")
        elif selected["Risk Level"] == "Moderate":
            st.warning("⚠️ MODERATE RISK ZONE")
            st.write("Stay alert while traveling.")
        else:
            st.success("✅ Area currently marked safe.")

    with col2:
        st.subheader("🆘 Emergency Trigger")
        phrase = st.selectbox(
            "Emergency Phrase",
            ["Select", "HELP", "I AM NOT SAFE", "SOMEONE IS FOLLOWING ME", "SOS", "I MAY BE ASSAULTED"]
        )

        if phrase != "Select":
            st.error("🚨 EMERGENCY ACTIVATED")
            st.metric("Threat Level", "CRITICAL")
            st.write("Live GPS location shared.")
            st.write("Authorities alerted.")
            st.write("Trusted contacts notified.")
            st.success("Response Status: ACTIVE")

        if st.button("SEND SOS ALERT"):
            st.error("🚨 SOS ALERT SENT")
            st.write("Emergency response initiated.")
            st.write("Safety department notified.")

elif mode == "Location Safety Check":
    st.header("🔍 Location Safety Check")
    location_input = st.text_input("Enter location name", placeholder="Example: Sultan Bazaar, MGBS Bus Stand, Hitech City")

    if st.button("Check Safety"):
        matched = unsafe_zones[
            unsafe_zones["Area"].str.lower().str.contains(location_input.lower(), na=False)
        ]

        if not matched.empty:
            area = matched.iloc[0]
            st.subheader(f"📍 Safety Result for {area['Area']}")
            st.write("Risk Level:", area["Risk Level"])
            st.write("Total Reported Incidents:", area["Incidents"])

            if area["Risk Level"] == "High":
                st.error("⚠️ This location is HIGH RISK.")
                st.write("Advice: Avoid travelling alone.")
            elif area["Risk Level"] == "Moderate":
                st.warning("⚠️ This location is MODERATE RISK.")
                st.write("Advice: Stay alert and avoid isolated paths.")
            else:
                st.success("✅ This location is currently SAFE.")
        else:
            st.info("Location not found in current database.")
            st.write("Unknown area → Needs more data.")

    st.subheader("Available Demo Locations")
    st.dataframe(unsafe_zones[["Area", "Risk Level", "Incidents"]])

elif mode == "Non-Emergency Mode":
    st.header("💙 AI Safety Companion")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    user_text = st.chat_input("Type your situation here...")

    if user_text:
        st.session_state.chat_history.append(("You", user_text))

        response = openai_response(user_text, language)
        if response is None:
            response = ai_response(user_text, language)

        st.session_state.chat_history.append(("HerShield-AI", response))

    for sender, message in st.session_state.chat_history:
        if sender == "You":
            with st.chat_message("user"):
                st.write(message)
        else:
            with st.chat_message("assistant"):
                st.markdown(message)

    st.subheader("Helpful Resources")
    st.write("📞 Emergency: 112")
    st.write("👮 Police: 100")
    st.write("👩 Women Helpline: 1091")

elif mode == "Unsafe Zone Dashboard":
    st.header("📊 Unsafe Zone Dashboard")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Zones", len(unsafe_zones))
    col2.metric("High Risk Zones", len(unsafe_zones[unsafe_zones["Risk Level"] == "High"]))
    col3.metric("Total Incidents", int(unsafe_zones["Incidents"].sum()))

    st.map(unsafe_zones.rename(columns={"Latitude": "lat", "Longitude": "lon"}))

    fig = px.bar(
        unsafe_zones,
        x="Area",
        y="Incidents",
        color="Risk Level",
        title="Incident Count by Area"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("AI-Based Risk Prediction")
    for _, row in unsafe_zones.iterrows():
        if row["Incidents"] >= 10:
            st.error(f"{row['Area']} → Predicted HIGH RISK")
        elif row["Incidents"] >= 5:
            st.warning(f"{row['Area']} → Predicted MODERATE RISK")
        else:
            st.success(f"{row['Area']} → Predicted SAFE")

elif mode == "Incident Report":
    st.header("📝 Incident Reporting")

    area = st.text_input("Area")
    incident_type = st.selectbox("Incident Type", ["Harassment", "Stalking", "Unsafe Road", "Physical Threat", "Other"])
    severity = st.slider("Severity", 1, 5, 3)
    description = st.text_area("Description")
    notify = st.checkbox("Forward complaint to safety department")

    if st.button("Submit Incident"):
        st.success("✅ Incident submitted successfully")
        st.write("Area:", area)
        st.write("Incident Type:", incident_type)
        st.write("Severity:", severity)

        if notify:
            st.success("Complaint forwarded to safety department.")
            st.info("Reference ID: HS-COMP-2026-014")

elif mode == "About System":
    st.header("🧠 About HerShield-AI")
    st.write("""
HerShield-AI is a dual-mode women safety system.

Features:
- Emergency Mode
- Location Safety Check
- AI Safety Companion
- Unsafe Zone Dashboard
- Incident Reporting

Frontend:
- Streamlit

Backend:
- Python logic for threat analysis, unsafe-zone prediction, emergency response, and AI guidance.

AI:
- OpenAI GenAI response
- Rule-based fallback if API fails

Prototype Note:
- GPS and authority alerts are simulated.
""")