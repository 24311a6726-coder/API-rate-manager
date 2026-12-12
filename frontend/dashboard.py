
import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="API Rate Manager",
    page_icon="🚦",
    layout="wide"
)

st.title("🚦 API Rate Manager")
st.write("Compare Fixed Window, Sliding Window and Token Bucket algorithms.")

st.sidebar.header("Rate Limit Settings")

client_id = st.sidebar.text_input("Client ID", "user1")

algorithm = st.sidebar.selectbox(
    "Choose Algorithm",
    ["fixed", "sliding", "token"]
)

limit = st.sidebar.number_input(
    "Request Limit", min_value=1, value=3
)

window = st.sidebar.number_input(
    "Window (seconds)", min_value=1, value=10
)

capacity = st.sidebar.number_input(
    "Token Bucket Capacity", min_value=1, value=3
)

refill_rate = st.sidebar.number_input(
    "Token Refill Rate (per second)",
    min_value=0.0,
    value=0.5
)

st.subheader("Send API Requests")

if "results" not in st.session_state:
    st.session_state.results = []

if "request_number" not in st.session_state:
    st.session_state.request_number = 0

timestamp = st.number_input(
    "Request Timestamp (seconds)",
    min_value=0.0,
    value=0.0,
    step=1.0
)

if st.button("Send Request"):
    payload = {
        "client_id": client_id,
        "algorithm": algorithm,
        "limit": limit,
        "window": window,
        "capacity": capacity,
        "refill_rate": refill_rate,
        "timestamp": timestamp
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/request",
            json=payload,
            timeout=5
        )

        if response.status_code == 200:
            result = response.json()

            st.session_state.request_number += 1

            st.session_state.results.append({
                "Request": st.session_state.request_number,
                "Timestamp": timestamp,
                "Algorithm": algorithm,
                "Result": result["result"]
            })

            if result["allowed"]:
                st.success("REQUEST ALLOWED")
            else:
                st.error("REQUEST BLOCKED")

        else:
            st.error(response.text)

    except requests.exceptions.RequestException:
        st.error("Backend is not running. Start FastAPI first.")

if st.button("Clear Results"):
    st.session_state.results = []
    st.session_state.request_number = 0

st.subheader("Request History")

if st.session_state.results:
    df = pd.DataFrame(st.session_state.results)
    st.dataframe(df, use_container_width=True)

    allowed = sum(
        item["Result"] == "ALLOW"
        for item in st.session_state.results
    )

    blocked = sum(
        item["Result"] == "BLOCK"
        for item in st.session_state.results
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Requests", len(st.session_state.results))
    col2.metric("Allowed", allowed)
    col3.metric("Blocked", blocked)

else:
    st.info("No requests sent yet. Send your first request!")
