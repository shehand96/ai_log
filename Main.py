import streamlit as st
import plotly.express as px

from parser import parse_logs
from analyzer import detect_patterns
from ai_engine import generate_summary

st.set_page_config(page_title="AI Log Analyzer")

st.title("AI Log Analyzer")

uploaded_file = st.file_uploader("Upload Log File")

if uploaded_file:

    df = parse_logs(
        uploaded_file.getvalue().decode("utf-8").splitlines()
    )

    st.subheader("Parsed Logs")
    st.dataframe(df)

    # Error chart
    level_counts = df['level'].value_counts()

    fig = px.bar(
        x=level_counts.index,
        y=level_counts.values,
        labels={"x": "Log Level", "y": "Count"}
    )

    st.plotly_chart(fig)

    # AI Pattern Detection
    labels = detect_patterns(df['message'])

    df['cluster'] = labels

    st.subheader("Detected Patterns")
    st.dataframe(df)

    # AI Summary
    st.subheader("AI Summary")

    summary = generate_summary(df)

    st.write(summary)