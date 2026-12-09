import streamlit as st
import numpy as np
import plotly.graph_objects as go
from sklearn.ensemble import IsolationForest
from voice_alert import generate_voice_alert

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="TransformerGuard AI | VoltVision",
    page_icon="⚡",
    layout="wide"
)

# ---------------- DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background-color: #f3f6fb;
}
section[data-testid="stSidebar"] {
    background-color: #10213b;
}
section[data-testid="stSidebar"] * {
    color: white !important;
}
.main-title {
    color: #142b4a;
    font-size: 34px;
    font-weight: 800;
}
.subtitle {
    color: #718096;
    font-size: 15px;
}
.metric-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #e5eaf2;
    box-shadow: 0 3px 12px rgba(20,43,74,0.05);
}
.metric-label {
    color: #718096;
    font-size: 14px;
}
.metric-value {
    color: #142b4a;
    font-size: 29px;
    font-weight: 750;
}
.metric-unit {
    color: #718096;
    font-size: 13px;
}
.section-title {
    color: #142b4a;
    font-size: 21px;
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("# ⚡ VoltVision")
    st.caption("INTELLIGENT ENERGY SYSTEMS")
    st.divider()

    st.markdown("### NAVIGATION")
    page = st.radio(
        "Select section",
        ["Overview", "Sensor Analytics", "AI Alerts", "About Project"],
        label_visibility="collapsed"
    )

    st.divider()
    st.markdown("### SYSTEM STATUS")
    st.success("Simulation Online")
    st.caption("Data source: Simulated sensors")
    st.caption("Model: Isolation Forest")
    st.caption("Voice alerts: ElevenLabs AI")

# ---------------- DATA ----------------
np.random.seed(42)

temperature = np.random.normal(65, 5, 100)
current = np.random.normal(10, 1, 100)
vibration = np.random.normal(2, 0.3, 100)

temperature[10] = 100
current[25] = 20
vibration[40] = 8

sensor_data = np.column_stack(
    (temperature, current, vibration)
)

model = IsolationForest(
    contamination=0.05,
    random_state=42
)

predictions = model.fit_predict(sensor_data)
alerts = np.where(predictions == -1)[0]

latest_temp = temperature[-1]
latest_current = current[-1]
latest_vibration = vibration[-1]

# Illustrative score, not a validated transformer health measure
health_score = max(0, 100 - len(alerts) * 2)

# ---------------- HEADER ----------------
st.markdown(
    '<div class="main-title">⚡ TransformerGuard AI</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">AI-powered Transformer Health Monitoring Platform | VoltVision</div>',
    unsafe_allow_html=True
)

st.write("")

st.info(
    "DEMO MODE: All sensor readings are simulated. "
    "AI alerts are experimental and not validated failure predictions."
)

# ---------------- OVERVIEW ----------------
if page == "Overview":

    st.markdown("### TRANSFORMER OVERVIEW")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
        <div class="metric-label">🌡 Temperature</div>
        <div class="metric-value">{latest_temp:.1f} °C</div>
        <div class="metric-unit">Latest simulated reading</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
        <div class="metric-label">⚡ Current</div>
        <div class="metric-value">{latest_current:.2f} A</div>
        <div class="metric-unit">Latest simulated reading</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
        <div class="metric-label">〰 Vibration</div>
        <div class="metric-value">{latest_vibration:.2f}</div>
        <div class="metric-unit">mm/s | Latest reading</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="metric-card">
        <div class="metric-label">🛡 Indicative Health</div>
        <div class="metric-value">{health_score}%</div>
        <div class="metric-unit">Experimental demo score</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.markdown("### AI MONITORING STATUS")

    if len(alerts) > 0:
        st.warning(
            f"AI identified {len(alerts)} unusual readings "
            f"out of 100 simulated observations."
        )
    else:
        st.success("No unusual readings detected.")

    st.write("")
    st.markdown("### SENSOR PERFORMANCE")

    tabs = st.tabs(["Temperature", "Current", "Vibration"])

    sensor_items = [
        (temperature, "Temperature", "°C"),
        (current, "Current", "A"),
        (vibration, "Vibration", "mm/s")
    ]

    for tab, (values, name, unit) in zip(tabs, sensor_items):
        with tab:
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=list(range(1, 101)),
                y=values,
                mode="lines",
                name=name,
                line=dict(width=2)
            ))
            fig.update_layout(
                height=350,
                xaxis_title="Reading Number",
                yaxis_title=f"{name} ({unit})",
                template="plotly_white",
                margin=dict(l=20, r=20, t=20, b=20)
            )
            st.plotly_chart(fig, width="stretch")

    st.caption("VoltVision | TransformerGuard AI | Laptop-based prototype")

# ---------------- SENSOR ANALYTICS ----------------
elif page == "Sensor Analytics":

    st.markdown("### SENSOR ANALYTICS")
    st.write("Explore the 100 simulated sensor observations.")

    selected = st.selectbox(
        "Choose sensor",
        ["Temperature", "Current", "Vibration"]
    )

    if selected == "Temperature":
        values, unit = temperature, "°C"
    elif selected == "Current":
        values, unit = current, "A"
    else:
        values, unit = vibration, "mm/s"

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=list(range(1, 101)),
        y=values,
        mode="lines+markers",
        name=selected
    ))
    fig.update_layout(
        title=f"{selected} Analysis",
        xaxis_title="Reading Number",
        yaxis_title=unit,
        template="plotly_white",
        height=450
    )
    st.plotly_chart(fig, width="stretch")

    st.write(f"Average: {np.mean(values):.2f} {unit}")
    st.write(f"Minimum: {np.min(values):.2f} {unit}")
    st.write(f"Maximum: {np.max(values):.2f} {unit}")

# ---------------- AI ALERTS ----------------
elif page == "AI Alerts":

    st.markdown("### AI ANOMALY ALERTS")
    st.write("Unusual observations identified by Isolation Forest.")

    st.metric("Total flagged observations", len(alerts))

    for index in alerts:
        st.warning(
            f"Reading {index + 1} | "
            f"Temperature: {temperature[index]:.2f} °C | "
            f"Current: {current[index]:.2f} A | "
            f"Vibration: {vibration[index]:.2f} mm/s"
        )

    st.divider()
    st.markdown("### 🔊 AI VOICE ALERT")

    if len(alerts) > 0:

        if st.button("Generate Voice Alert", key="dashboard_voice"):

            message = (
                f"Warning! TransformerGuard AI has identified "
                f"{len(alerts)} unusual sensor readings. "
                "Please inspect the transformer temperature, "
                "current and vibration readings."
            )

            with st.spinner("Generating AI voice alert..."):
                audio_bytes = generate_voice_alert(message)

            if audio_bytes:
                st.success("Voice alert generated successfully!")
                st.audio(audio_bytes, format="audio/mp3")

    else:
        st.success("No unusual readings detected.")

# ---------------- ABOUT ----------------
elif page == "About Project":

    st.markdown("### ABOUT TRANSFORMERGUARD AI")

    st.write("""
    TransformerGuard AI is an affordable software prototype
    designed to explore early identification of unusual
    transformer operating conditions.

    The prototype combines three simulated sensor inputs:

    - Temperature monitoring
    - Current monitoring
    - Vibration monitoring

    An Isolation Forest machine learning model identifies
    unusual combinations of readings.

    ElevenLabs AI voice alerts provide an audio warning
    when unusual sensor readings are identified.

    Future development can include physical sensors,
    real-time monitoring and field validation.
    """)

    st.markdown("**Developed by: VoltVision**")
    st.markdown("**Project: TransformerGuard AI**")
    st.markdown("**Prototype: Laptop-based software demonstration**")
    