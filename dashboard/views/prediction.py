import json
from pathlib import Path

import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parents[2]
from prediction.predictor import predict_supply_chain_risk
EVENT_FILE = PROJECT_ROOT / "data" / "events.json"


def load_events():

    with open(
        EVENT_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def show_prediction():

    st.title(
        "Supply Chain Risk Prediction"
    )

    st.caption(
        "Select a disruption event and generate an AI-powered prediction."
    )

    events = load_events()

    risk_events = [

        event

        for event in events

        if event.get(
            "is_supply_chain_risk",
            False
        )

    ]

    if not risk_events:

        st.warning(
            "No supply chain events found."
        )

        return

    options = [

        f"{event['location']} | {event['title']}"

        for event in risk_events

    ]

    st.markdown("**Select Event**")

    col1, col2 = st.columns([5, 1])

    with col1:
        selected = st.selectbox(
            "",
            options,
            label_visibility="collapsed"
        )

    event = risk_events[options.index(selected)]

    with col2:
        if event.get("url"):
            st.link_button(
                "↗ Article",
                event["url"],
                use_container_width=True
            )
    event = risk_events[
        options.index(selected)
    ]

    st.divider()

    left, right = st.columns(
        [3, 1]
    )

    with left:

        st.subheader(
            "Event Summary"
        )

        st.write(
            event["summary"]
        )

        st.subheader(
            "Supply Chain Impact"
        )

        st.write(
            event["supply_chain_impact"]
        )

    with right:

        st.metric(
            "Severity",
            event["severity"]
        )

        st.metric(
            "Event Type",
            event["event_type"]
        )

        st.metric(
            "Location",
            event["location"]
        )

        st.metric(
            "Country",
            event["country"] or "N/A"
        )

    st.divider()

    if st.button(

            "Run Prediction",

            use_container_width=True,

            type="primary"

    ):
        status = st.empty()

        status.info("Loading normalized enrichment...")

        with st.spinner("Running AI prediction..."):
            prediction = predict_supply_chain_risk(

                location=event["location"],

                severity=event["severity"],

                event_type=event["event_type"],

                summary=event["summary"],

                impact=event["supply_chain_impact"]

            )

        status.success("Prediction completed!")

        st.divider()

        st.subheader("AI Supply Chain Risk Assessment")

        risk = prediction.get("overall_risk", "UNKNOWN")

        color = {
            "LOW": "🟢",
            "MEDIUM": "🟡",
            "HIGH": "🟠",
            "CRITICAL": "🔴"
        }.get(risk, "⚪")

        st.metric(
            "Overall Risk",
            f"{color} {risk}"
        )

        st.subheader("Affected Commodities")

        for item in prediction.get("affected_commodities", []):
            with st.expander(
                    f"{item['commodity']} ({item['impact']})"
            ):
                st.write(
                    f"**Price Direction:** {item['price_direction']}"
                )

                st.write(item["reason"])

        st.subheader("Affected Countries")

        for item in prediction.get("affected_countries", []):
            with st.expander(
                    f"{item['country']} ({item['impact']})"
            ):
                st.write(item["reason"])

        st.subheader("Alternative Suppliers")

        rows = []

        for item in prediction.get("alternative_suppliers", []):
            rows.append({
                "Commodity": item["commodity"],
                "Supplier": item["supplier"]
            })

        if rows:

            st.table(rows)

        else:

            st.info("No alternative suppliers identified.")

        st.subheader("Executive Summary")

        st.info(
            prediction.get(
                "summary",
                "No summary available."
            )
        )

        with st.expander("View Raw JSON"):

            st.json(prediction)
