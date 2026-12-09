# Issue Detection System

An Agentic AI-powered application for detecting data quality and consistency issues in Excel datasets using a multi-agent architecture.

## Live Demo

[Launch Application](https://manvith-issue-detection.streamlit.app)

## Features

- Excel dataset upload and preview
- Missing and null value detection
- Potential duplicate and outlier identification
- Data consistency analysis
- Severity classification
- Automated AI-generated assessment reports

## System Architecture

```mermaid
flowchart TD
    A[Excel Dataset] --> B[Data Preprocessing]
    B --> C[Data Quality Agent]
    C --> D[Consistency Agent]
    D --> E[Master Report Agent]
    E --> F[Final Assessment Report]
```

## Technology Stack

- **Language:** Python
- **Frontend:** Streamlit
- **Agent Orchestration:** LangGraph
- **AI Framework:** LangChain
- **LLM:** GPT-OSS 20B
- **Inference:** Groq API
- **Data Processing:** Pandas
- **Deployment:** Streamlit Community Cloud

## How to Use

1. Open the live application.
2. Upload an Excel (.xlsx) file.
3. Review the dataset preview.
4. Click Run Issue Detection.
5. Review the generated findings and recommendations.

## Project Structure

- `app.py` — Streamlit user interface
- `agents.py` — AI agent definitions
- `graph.py` — Multi-agent workflow
- `requirements.txt` — Project dependencies

## Limitations

The AI agents analyze dataset samples and summary statistics. Generated findings require validation and may not capture every issue in the complete dataset. Avoid uploading confidential or sensitive information.

## Developer

Manvith Kandregula
