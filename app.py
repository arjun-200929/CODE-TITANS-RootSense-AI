import streamlit as st
import pandas as pd

from datetime import datetime

from monitor import get_metrics
from detector import run_detection
from investigator import investigate
from diagnosis import diagnose
from gemini_diagnosis import analyze_with_gemini
from agent_orchestrator import run_agent


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="CODEXON - RootSense AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 CODEXON - RootSense AI")

st.subheader("Live CPU & RAM Monitoring")

st.write("System automatically updates every 3 seconds.")


# ==========================================
# SESSION STATE
# ==========================================

if "history" not in st.session_state:
    st.session_state.history = []

if "anomalies" not in st.session_state:
    st.session_state.anomalies = []


# ==========================================
# LIVE MONITORING
# ==========================================

@st.fragment(run_every="3s")
def live_monitor():

    metrics = get_metrics()

    cpu = metrics["cpu"]
    ram = metrics["ram"]

    current_time = datetime.now().strftime(
        "%H:%M:%S.%f"
    )[:-3]

    st.session_state.history.append({
        "Time": current_time,
        "CPU (%)": cpu,
        "RAM (%)": ram
    })

    st.session_state.history = (
        st.session_state.history[-120:]
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "💻 CPU Usage",
            f"{cpu}%"
        )

    with col2:
        st.metric(
            "🧠 RAM Usage",
            f"{ram}%"
        )

    problems = []

    if cpu > 80:
        problems.append("High CPU Usage")

    if ram > 85:
        problems.append("High RAM Usage")

    if problems:

        problem_text = ", ".join(problems)

        st.error(
            f"🚨 Abnormal Activity: {problem_text}"
        )

        st.session_state.anomalies.append({
            "Time": current_time,
            "Problem": problem_text,
            "CPU (%)": cpu,
            "RAM (%)": ram
        })

        st.session_state.anomalies = (
            st.session_state.anomalies[-100:]
        )

    else:
        st.success("✅ System Running Normally")

    st.write(
        "Last Updated:",
        metrics["timestamp"]
    )

    st.divider()

    st.subheader("📈 Live CPU & RAM Graph")

    df = pd.DataFrame(
        st.session_state.history
    )

    if not df.empty:

        st.line_chart(
            df.set_index("Time")[
                ["CPU (%)", "RAM (%)"]
            ]
        )

    st.divider()

    st.subheader("🚨 Anomaly History")

    if st.session_state.anomalies:

        anomaly_df = pd.DataFrame(
            st.session_state.anomalies
        )

        st.dataframe(
            anomaly_df.iloc[::-1],
            width="stretch"
        )

        st.download_button(
            "Download Anomaly History",
            data=anomaly_df.to_csv(
                index=False
            ),
            file_name="anomaly_history.csv",
            mime="text/csv"
        )

    else:
        st.info("No anomalies detected yet.")


live_monitor()


# ==========================================
# DETECTION AGENT
# ==========================================

st.divider()

st.subheader("RootSense AI - Detection Agent")

if st.button("Run Detection Agent"):

    result = run_detection()

    st.metric(
        "CPU Usage",
        f"{result['cpu']}%"
    )

    st.metric(
        "RAM Usage",
        f"{result['ram']}%"
    )

    if result["incident"]:

        st.error("System Anomaly Detected!")

        for alert in result["alerts"]:
            st.warning(alert["message"])

    else:
        st.success("System Running Normally")


# ==========================================
# GEMINI AI INVESTIGATION
# ==========================================

st.divider()

st.header("RootSense AI - Gemini Investigation")

st.write(
    "Live Monitoring + Incident Detection + "
    "AI Root Cause Analysis"
)

if st.button(
    "Run Gemini AI Investigation",
    key="rootsense_gemini_run"
):

    alert = run_detection()

    if not alert["incident"]:

        st.session_state.pop(
            "rootsense_result",
            None
        )

        st.warning(
            "No active incident detected."
        )

    else:

        try:

            with st.spinner(
                "Investigating system..."
            ):

                investigation = investigate(
                    alert
                )

                preliminary = diagnose(
                    investigation
                )

            with st.spinner(
                "Gemini analyzing evidence..."
            ):

                ai_report = analyze_with_gemini(
                    investigation,
                    preliminary
                )

            st.session_state["rootsense_result"] = {
                "alert": alert,
                "investigation": investigation,
                "preliminary": preliminary,
                "ai_report": ai_report
            }

        except Exception as error:

            st.error(
                f"Gemini investigation failed: "
                f"{type(error).__name__}: {error}"
            )


if "rootsense_result" in st.session_state:

    result = st.session_state[
        "rootsense_result"
    ]

    st.success(
        "AI Investigation Completed!"
    )

    st.subheader("1. Detection Result")
    st.json(result["alert"])

    st.subheader("2. Investigation Evidence")
    st.json(result["investigation"])

    st.subheader("3. Preliminary Diagnosis")
    st.json(result["preliminary"])

    st.subheader("4. Gemini AI Report")
    st.markdown(result["ai_report"])


# ==========================================
# ADAPTIVE AI INVESTIGATION DASHBOARD
# ==========================================

st.divider()

st.header(
    "CODEXON - Adaptive AI Investigation"
)

incident_type = st.selectbox(
    "Select Incident Type",
    [
        "DB_CONNECTION_TIMEOUT",
        "HTTP_429",
        "SCHEMA_VALIDATION_FAILED",
        "HIGH_RAM",
        "HIGH_CPU"
    ],
    key="adaptive_incident_type"
)

if st.button(
    "Run Adaptive AI Investigation",
    key="adaptive_investigation_button"
):

    try:

        with st.spinner(
            "Investigating incident..."
        ):

            result = run_agent(
                incident_type
            )

        # Correct session state key
        st.session_state[
            "adaptive_result"
        ] = result

    except Exception as error:

        st.error(
            f"Investigation failed: "
            f"{type(error).__name__}: {error}"
        )


# ==========================================
# DISPLAY ADAPTIVE RESULTS
# ==========================================

if "adaptive_result" in st.session_state:

    result = st.session_state[
        "adaptive_result"
    ]

    st.success(
        "Adaptive AI Investigation Completed!"
    )

    st.subheader(
        "1. Investigation Status"
    )

    st.write(
        result.get(
            "status",
            "UNKNOWN"
        )
    )

    st.subheader(
        "2. Selected Tools"
    )

    st.json(
        result.get(
            "investigation", {}
        ).get(
            "selected_tools", []
        )
    )

    st.subheader(
        "3. Collected Evidence"
    )

    st.json(
        result.get(
            "investigation", {}
        ).get(
            "evidence", {}
        )
    )

    st.subheader(
        "4. Audit Trail"
    )

    st.json(
        result.get(
            "audit", {}
        )
    )

    st.subheader(
        "5. Gemini AI Diagnosis"
    )

    if result.get("ai_report"):

        st.markdown(
            result["ai_report"]
        )

    else:

        st.warning(
            "No AI diagnosis available."
        )