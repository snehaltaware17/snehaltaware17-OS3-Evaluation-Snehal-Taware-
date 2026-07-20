import streamlit as st
from llm import ask_llm
from prompts import INCIDENT_PROMPT
from utils import save_report, current_time, clean_response

st.set_page_config(
    page_title="AI Incident Response Assistant",
    page_icon="🚨",
    layout="wide"
)

st.title("🚨 AI Incident Response Assistant")
st.write("Upload an incident log file and click **Analyze Incident**.")

uploaded_file = st.file_uploader(
    "Choose an Incident Log"
)

if uploaded_file:

    # Read uploaded file
    incident = uploaded_file.read().decode("utf-8")

    st.subheader("📄 Uploaded Incident Log")
    st.code(incident)

    if st.button("🚀 Analyze Incident"):

        prompt = INCIDENT_PROMPT.format(
            incident_log=incident
        )

        with st.spinner("Analyzing Incident..."):
            # st.subheader("🔍 Prompt Sent to LLM")
            # st.code(prompt)

            # Call the LLM, then clean unwanted text from the model output
            response = ask_llm(prompt)
            response = clean_response(response)

        st.success("Analysis Completed Successfully!")

        st.subheader("📋 Incident Report")
        st.markdown(response)

        report = f"""# AI Incident Report

**Generated On:** {current_time()}

---

{response}
"""

        save_report(report, "reports/incident_report.md")

        st.download_button(
            label="📥 Download Report",
            data=report,
            file_name="incident_report.md",
            mime="text/markdown"
        )

        st.info("Report saved successfully in reports/incident_report.md")