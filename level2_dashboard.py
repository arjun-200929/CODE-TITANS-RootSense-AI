import json
import streamlit as st

from full_workflow import run_full_workflow
from human_approval import review_approval_package


st.set_page_config(
    page_title="RootSense AI - Level 2",
    layout="wide"
)

st.title("CODE TITANS - RootSense AI")
st.subheader("Level 2: Remediation and Human Approval")

st.warning(
    "Advisory-only system. No automatic remediation is executed."
)

incident_type = st.selectbox(
    "Select Incident Type",
    [
        "HIGH_CPU",
        "HIGH_RAM",
        "DB_CONNECTION_TIMEOUT",
        "HTTP_429",
        "SCHEMA_VALIDATION_FAILED",
    ]
)

if "workflow" not in st.session_state:
    st.session_state.workflow = None

if st.button("Run Investigation"):
    with st.spinner("Investigating incident..."):
        st.session_state.workflow = run_full_workflow(
            incident_type
        )

workflow = st.session_state.workflow

if workflow:
    st.subheader("Investigation Result")

    st.write("Status:", workflow["status"])

    with st.expander("Level 1 Evidence and Diagnosis"):
        st.json(workflow["level1"])

    package = workflow.get("level2")

    if package:
        st.subheader("Remediation Recommendation")

        st.write(
            "Recommendation:",
            package["proposed_remediation"]
        )

        st.write(
            "Risk Level:",
            package["risk_level"]
        )

        st.write(
            "Risk:",
            package["risk_description"]
        )

        st.write(
            "Expected Impact:",
            package["expected_impact"]
        )

        st.write(
            "Validation Plan:",
            package["validation_plan"]
        )

        st.write(
            "Rollback Plan:",
            package["rollback_plan"]
        )

        st.write(
            "Approval Status:",
            package["approval_status"]
        )

        if package["approval_status"] == "PENDING_HUMAN_REVIEW":

            st.subheader("Human Approval Gate")

            reviewer = st.text_input(
                "Reviewer Name"
            )

            decision = st.selectbox(
                "Decision",
                [
                    "APPROVE",
                    "REJECT",
                    "REQUEST_CHANGES"
                ]
            )

            comments = st.text_area(
                "Reviewer Comments"
            )

            if st.button("Submit Review"):
                try:
                    reviewed = review_approval_package(
                        package=package,
                        reviewer=reviewer,
                        decision=decision,
                        comments=comments
                    )

                    st.session_state.workflow["level2"] = reviewed

                    st.success(
                        "Human review recorded. No changes executed."
                    )

                    st.json(reviewed)

                except ValueError as error:
                    st.error(str(error))

        elif package["approval_status"] == "ADDITIONAL_EVIDENCE_REQUIRED":
            st.error(
                "Root cause is not sufficiently supported. "
                "Collect more evidence before approval."
            )

        st.download_button(
            "Download Approval Package JSON",
            data=json.dumps(package, indent=2, default=str),
            file_name="approval_package.json",
            mime="application/json"
        )