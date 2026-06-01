import streamlit as st
import pandas as pd
import sys

sys.path.append(".")

from src.preprocessing import *
from src.feature_engineering import *
from src.prediction import *
from src.risk_segmentation import *
from src.strategy import *
from src.allocation import *
from src.priority import *
from src.escalation import *
from src.anomaly_detection import *

st.set_page_config(
    page_title="AI Collections Intelligence System",
    layout="wide"
)

st.title("AI Collections Intelligence System")

uploaded_file = st.file_uploader(
    "Upload Customer CSV",
    type=["csv"]
)

if uploaded_file is not None:

    # =========================
    # LOAD DATA
    # =========================

    df = pd.read_csv(uploaded_file)

    st.subheader("Raw Dataset")
    st.dataframe(df.head())

    # =========================
    # PREPROCESSING
    # =========================

    df = handle_missing_values(df)
    df = remove_unnecessary_columns(df)

    # =========================
    # FEATURE ENGINEERING
    # =========================

    df = create_total_late_payments(df)

    df = create_weighted_late_score(df)

    df = create_income_per_dependent(df)

    df = create_credit_stress_index(df)

    # =========================
    # ANOMALY DETECTION
    # =========================

    df = detect_anomalies(df)

    # =========================
    # PREDICTION
    # =========================

    X, y = prepare_data(df)

    X_train, X_test, y_train, y_test = split_data(
        X,
        y
    )

    model = train_model(
        X_train,
        y_train
    )

    probabilities = predict_probabilities(
        model,
        X_test
    )

    # =========================
    # RESULTS DATAFRAME
    # =========================

    results_df = X_test.copy()

    # =========================
    # RISK SEGMENTATION
    # =========================

    results_df = create_risk_segments(
        results_df,
        probabilities
    )

    # =========================
    # STRATEGY
    # =========================

    results_df = apply_strategy(
        results_df
    )

    # =========================
    # AGENT ALLOCATION
    # =========================

    results_df = allocate_agents(
        results_df
    )

    # =========================
    # PRIORITY SCORING
    # =========================

    results_df = apply_priority_scoring(
        results_df
    )

    # =========================
    # ESCALATION
    # =========================

    results_df = apply_escalation(
        results_df
    )

    # =========================
    # ADD ANOMALY COLUMN
    # =========================

    results_df["Anomaly"] = df.loc[
        results_df.index,
        "Anomaly"
    ]

    # =========================
    # KPI SECTION
    # =========================

    st.subheader("Portfolio Overview")

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric(
        "Customers",
        len(results_df)
    )

    col2.metric(
        "High Risk",
        (
            results_df["RiskSegment"]
            == "High Risk"
        ).sum()
    )

    col3.metric(
        "Critical Risk",
        (
            results_df["RiskSegment"]
            == "Critical Risk"
        ).sum()
    )

    col4.metric(
        "Suspicious",
        (
            results_df["Anomaly"]
            == -1
        ).sum()
    )

    col5.metric(
        "Avg Default Probability",
        round(
            results_df["DefaultProbability"].mean(),
            2
        )
    )

    # =========================
    # RISK CHART
    # =========================

    st.subheader("Risk Distribution")

    risk_counts = (
        results_df["RiskSegment"]
        .value_counts()
    )

    st.bar_chart(risk_counts)

    # =========================
    # RESULTS TABLE
    # =========================

    st.subheader("AI Decision Results")

    st.dataframe(
        results_df.head(50)
    )

    # =========================
    # DEBUG
    # =========================

    with st.expander("Available Columns"):
        st.write(results_df.columns.tolist())
    