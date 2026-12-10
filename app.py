import streamlit as st
import pandas as pd
from graph import app

st.set_page_config(page_title="Issue Detection System")

st.title("Issue Detection System")
with open("sample_dataset.xlsx", "rb") as file:
    st.download_button(
        label="Download Sample Dataset",
        data=file.read(),
        file_name="sample_dataset.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

uploaded_file = st.file_uploader(
    "Upload Excel File",
    type=["xlsx"]
)


if uploaded_file is not None:

    df = pd.read_excel(uploaded_file)

    st.success("File uploaded successfully!")

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    summary = f"""
First 20 rows:
{df.head(20).to_string()}

Dataset Info:
Columns: {list(df.columns)}
Shape: {df.shape}

Missing Values:
{df.isnull().sum().to_string()}

Statistics:
{df.describe(include='all').to_string()}
"""

    if st.button("Run Issue Detection"):

        initial_state = {
            "data_summary": summary,
            "quality_findings": "",
            "consistency_findings": "",
            "final_report": ""
        }

        with st.spinner("Running agents..."):
            result = app.invoke(initial_state)

        st.subheader("Master Agent Report")
        st.write(result["final_report"])

        st.subheader("Quality Findings")
        st.write(result["quality_findings"])

        st.subheader("Consistency Findings")
        st.write(result["consistency_findings"])
