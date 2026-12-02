
import os
from datetime import datetime

import joblib
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# ---------------- CONFIGURATION ----------------

st.set_page_config(
    page_title="Cyber Sentinel | Admin",
    page_icon="🛡️",
    layout="wide"
)

USERNAME = st.secrets["APP_USERNAME"]
PASSWORD = st.secrets["APP_PASSWORD"]

MODEL_PATH = "model/threat_model.pkl"
HISTORY_PATH = "data/threat_history.csv"
LOGIN_PATH = "data/login_history.csv"

os.makedirs("data", exist_ok=True)


# ---------------- SESSION STATE ----------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "page" not in st.session_state:
    st.session_state.page = "Security Overview"


# ---------------- DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: #080f20;
    color: #f1f5f9;
}
[data-testid="stSidebar"] {
    background: #111c32;
}
h1, h2, h3, p, label {
    color: #f1f5f9;
}
.metric-card {
    background: linear-gradient(135deg, #174b83, #0879bd);
    padding: 22px;
    border-radius: 15px;
    text-align: center;
    margin-bottom: 10px;
    box-shadow: 0 4px 14px #00000040;
}
.metric-label {
    font-size: 13px;
    font-weight: bold;
    color: #dbeafe;
}
.metric-value {
    font-size: 29px;
    font-weight: bold;
    color: white;
    margin-top: 8px;
}
.alert-box {
    background: #163b36;
    border-left: 5px solid #13c89a;
    padding: 15px;
    border-radius: 8px;
}
.footer {
    color: #9ca3af;
    font-size: 12px;
    padding-top: 25px;
    border-top: 1px solid #334155;
    margin-top: 30px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HELPER FUNCTIONS ----------------

def load_history():
    if os.path.exists(HISTORY_PATH):
        try:
            return pd.read_csv(HISTORY_PATH)
        except Exception:
            return pd.DataFrame()
    return pd.DataFrame()


def load_login_history():
    if os.path.exists(LOGIN_PATH):
        try:
            return pd.read_csv(LOGIN_PATH)
        except Exception:
            return pd.DataFrame()
    return pd.DataFrame()


def save_login(username, status):
    record = pd.DataFrame([{
        "Date_Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Username": username,
        "Status": status
    }])

    if os.path.exists(LOGIN_PATH):
        record.to_csv(LOGIN_PATH, mode="a", header=False, index=False)
    else:
        record.to_csv(LOGIN_PATH, index=False)


def save_threat_event(upload, download, score, prediction):
    """Save a manual prediction in the shared threat history CSV."""

    record = pd.DataFrame([{
        "Date_Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Upload_Rate": upload,
        "Download_Rate": download,
        "Threat_Probability": round(score, 2),
        "Prediction": prediction
    }])

    if os.path.exists(HISTORY_PATH):
        record.to_csv(HISTORY_PATH, mode="a", header=False, index=False)
    else:
        record.to_csv(HISTORY_PATH, index=False)


def metric_card(label, value):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def footer():
    st.markdown(
        '<div class="footer">Cyber Sentinel | Educational AI/ML Cyber Security Project</div>',
        unsafe_allow_html=True
    )


# ---------------- LOGIN PAGE ----------------

if not st.session_state.logged_in:

    st.markdown("<br><br>", unsafe_allow_html=True)

    left, center, right = st.columns([1, 1.5, 1])

    with center:
        st.title("🛡️ CYBER SENTINEL")
        st.subheader("Admin Login")
        st.write("AI-Powered Cyber Threat Detection System")

        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            login_button = st.form_submit_button(
                "🔒 Login",
                use_container_width=True
            )

        if login_button:
            if username == USERNAME and password == PASSWORD:
                st.session_state.logged_in = True
                st.session_state.username = username
                save_login(username, "Successful")
                st.success("Login successful!")
                st.rerun()
            else:
                save_login(username or "Unknown", "Failed")
                st.error("Invalid username or password.")

        st.caption("Demo credentials are configured in app.py.")

    st.stop()


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("🛡️ CYBER SENTINEL")
    st.caption("ADMIN CONTROL PANEL")

    st.success(f"Logged in: {st.session_state.username}")

    st.markdown("---")
    st.subheader("NAVIGATION")

    pages = [
        "Security Overview",
        "Manual Threat Prediction",
        "Threat History",
        "Login Activity",
        "Security Alerts"
    ]

    selected_page = st.radio(
        "Select Page",
        pages,
        label_visibility="collapsed",
        key="navigation"
    )

    st.session_state.page = selected_page

    st.markdown("---")

    if st.button("🚪 Logout", use_container_width=True):
        save_login(st.session_state.username, "Logout")
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()


# ---------------- COMMON DATA ----------------

history = load_history()
login_history = load_login_history()

st.title("🛡️ AI Cyber Threat Detection System")
st.caption("Administrator Dashboard | Network Security Monitoring")


# ---------------- SECURITY OVERVIEW ----------------

if st.session_state.page == "Security Overview":

    st.header("📊 Security Overview")

    if not history.empty and "Prediction" in history.columns:
        total = len(history)
        threats = (history["Prediction"] == "Threat").sum()
        normal = (history["Prediction"] == "Normal").sum()

        if "Threat_Probability" in history.columns:
            average_score = history["Threat_Probability"].mean()
        else:
            average_score = 0
    else:
        total = threats = normal = 0
        average_score = 0

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("TOTAL EVENTS", total)

    with c2:
        metric_card("THREAT EVENTS", threats)

    with c3:
        metric_card("NORMAL EVENTS", normal)

    with c4:
        metric_card("AVERAGE THREAT SCORE", f"{average_score:.2f}%")

    st.markdown("---")

    if not history.empty:

        if "Threat_Probability" in history.columns:
            left, right = st.columns(2)

            with left:
                st.subheader("📈 Threat Probability Trend")

                chart_data = history.copy()
                chart_data["Event"] = range(1, len(chart_data) + 1)

                fig = px.line(
                    chart_data,
                    x="Event",
                    y="Threat_Probability",
                    markers=True,
                    title="Threat Probability by Event"
                )

                fig.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="#111c32",
                    plot_bgcolor="#111c32",
                    yaxis_title="Threat Probability (%)",
                    xaxis_title="Event"
                )

                st.plotly_chart(fig, use_container_width=True)

            with right:
                st.subheader("🌐 Network Activity Distribution")

                fig = px.pie(
                    names=["Threat", "Normal"],
                    values=[threats, normal],
                    hole=0.55,
                    title="Network Events"
                )

                fig.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="#111c32"
                )

                st.plotly_chart(fig, use_container_width=True)

        st.subheader("📋 Recent Network Events")
        st.dataframe(history.tail(10), use_container_width=True)

    else:
        st.info("No threat history records yet. Start network_monitor.py to collect records.")

    st.caption("Dashboard data refreshes when the page reruns.")


# ---------------- MANUAL THREAT PREDICTION ----------------

elif st.session_state.page == "Manual Threat Prediction":

    st.header("🔍 Manual Threat Prediction")
    st.write("Enter network activity details for an ML model prediction.")

    if not os.path.exists(MODEL_PATH):
        st.error("Model not found. Run train_model.py first.")

    else:
        model = joblib.load(MODEL_PATH)

        with st.form("prediction_form"):

            c1, c2 = st.columns(2)

            with c1:
                upload = st.number_input(
                    "Upload Rate",
                    min_value=0,
                    value=50000
                )

                login_hour = st.slider(
                    "Login Hour",
                    0, 23, 12
                )

                failed_logins = st.number_input(
                    "Failed Logins",
                    min_value=0,
                    value=0
                )

            with c2:
                download = st.number_input(
                    "Download Rate",
                    min_value=0,
                    value=100000
                )

                data_access = st.number_input(
                    "Data Access (MB)",
                    min_value=0,
                    value=100
                )

                external_login = st.selectbox(
                    "External Login",
                    [0, 1],
                    format_func=lambda x: "Yes" if x == 1 else "No"
                )

            predict_button = st.form_submit_button(
                "🚨 Analyze Network Activity",
                use_container_width=True
            )

        if predict_button:

            input_data = pd.DataFrame([{
                "Upload_Rate": upload,
                "Download_Rate": download,
                "Login_Hour": login_hour,
                "Failed_Logins": failed_logins,
                "Data_Access_MB": data_access,
                "External_Login": external_login
            }])

            prediction = int(model.predict(input_data)[0])
            probabilities = model.predict_proba(input_data)[0]

            threat_index = list(model.classes_).index(1)
            score = float(probabilities[threat_index] * 100)

            if prediction == 1:
                result = "Threat"
            else:
                result = "Normal"

            # NEW: Save every manual prediction to shared history.
            save_threat_event(
                upload,
                download,
                score,
                result
            )

            st.success("Prediction saved successfully in Threat History!")

            st.subheader("Analysis Result")

            if prediction == 1:
                st.warning("⚠️ Possible Threat Detected")
            else:
                st.success("✅ Network Activity Normal")

            gauge = go.Figure(go.Indicator(
                mode="gauge+number",
                value=score,
                title={"text": "Threat Probability"},
                number={"suffix": "%"},
                gauge={
                    "axis": {"range": [0, 100]},
                    "steps": [
                        {"range": [0, 40], "color": "#087f65"},
                        {"range": [40, 70], "color": "#d69e24"},
                        {"range": [70, 100], "color": "#b83d4b"}
                    ],
                    "bar": {"color": "#08b9ee"}
                }
            ))

            gauge.update_layout(
                template="plotly_dark",
                paper_bgcolor="#080f20"
            )

            st.plotly_chart(gauge, use_container_width=True)

            st.caption(
                "This score is a prediction from a model trained on synthetic "
                "educational data. It is not a verified real-world security assessment."
            )


# ---------------- THREAT HISTORY ----------------

elif st.session_state.page == "Threat History":

    st.header("📁 Threat History")

    history = load_history()

    if not history.empty:

        st.dataframe(
            history.sort_index(ascending=False),
            use_container_width=True
        )

        csv_data = history.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Download Threat History CSV",
            data=csv_data,
            file_name="threat_history.csv",
            mime="text/csv"
        )

    else:
        st.info("No threat history records available yet.")


# ---------------- LOGIN ACTIVITY ----------------

elif st.session_state.page == "Login Activity":

    st.header("🔐 Administrator Login Activity")

    login_history = load_login_history()

    if not login_history.empty:

        successful = (login_history["Status"] == "Successful").sum()
        failed = (login_history["Status"] == "Failed").sum()
        logouts = (login_history["Status"] == "Logout").sum()

        c1, c2, c3 = st.columns(3)

        with c1:
            metric_card("SUCCESSFUL LOGINS", successful)

        with c2:
            metric_card("FAILED LOGINS", failed)

        with c3:
            metric_card("LOGOUTS", logouts)

        st.subheader("📋 Login Records")
        st.dataframe(login_history, use_container_width=True)

        st.download_button(
            "⬇️ Download Login Activity CSV",
            data=login_history.to_csv(index=False).encode("utf-8"),
            file_name="login_history.csv",
            mime="text/csv"
        )

    else:
        st.info("No login activity records available.")


# ---------------- SECURITY ALERTS ----------------

elif st.session_state.page == "Security Alerts":

    st.header("🚨 Security Alert Center")

    history = load_history()
    alerts = []

    if not history.empty and "Prediction" in history.columns:

        threat_records = history[
            history["Prediction"].astype(str).str.strip() == "Threat"
        ]

        for _, record in threat_records.iterrows():

            probability = record.get("Threat_Probability", 0)

            alerts.append({
                "Date_Time": record.get("Date_Time", "Unknown"),
                "Alert": "Possible Network Threat",
                "Threat Probability": probability
            })

    if alerts:

        st.error(f"{len(alerts)} possible threat prediction(s) found.")

        st.dataframe(
            pd.DataFrame(alerts),
            use_container_width=True
        )

    else:
        st.markdown(
            '<div class="alert-box">✅ No security alerts generated from current records.</div>',
            unsafe_allow_html=True
        )

    st.caption(
        "Alerts are generated from recorded model predictions. "
        "They are not independently verified security incidents."
    )


# ---------------- FOOTER ----------------

footer()
