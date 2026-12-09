from typing import TypedDict
from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq
import os


# ==========================================
# LLM
# ==========================================

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    groq_api_key=os.environ["GROQ_API_KEY"]
)


# ==========================================
# Shared State
# ==========================================

class AgentState(TypedDict):
    data_summary: str
    quality_findings: str
    consistency_findings: str
    final_report: str


# ==========================================
# Agent 1: Data Quality Agent
# ==========================================

def quality_agent(state: AgentState):

    print("Running Quality Agent...")

    prompt = f"""
    You are a Data Quality Detection Agent.

    Analyze the student dataset summary below.

    DATA:
    {state["data_summary"]}

    Detect ONLY:
    1. Missing values
    2. Null values
    3. Empty columns
    4. Duplicate records
    5. Suspicious numeric values
    6. Outliers

    IMPORTANT:
    - Give findings based ONLY on the dataset.
    - Do NOT explain coding methods or algorithms.
    - Do NOT mention pandas functions.
    - Mention exact column names and observations.

    Output format:

    Issues Found:
    - issue 1
    - issue 2

    Severity:
    Low / Medium / High
    """

    response = llm.invoke([
        HumanMessage(content=prompt)
    ])

    return {
        "quality_findings": response.content
    }


# ==========================================
# Agent 2: Consistency Agent
# ==========================================

def consistency_agent(state: AgentState):

    print("Running Consistency Agent...")

    prompt = f"""
    You are a Data Consistency Detection Agent.

    Analyze the student dataset summary below.

    DATA:
    {state["data_summary"]}

    Detect ONLY:
    1. Inconsistent formats
    2. Invalid categorical values
    3. Mixed data types
    4. Column inconsistencies
    5. Suspicious patterns

    IMPORTANT:
    - Use ONLY dataset evidence.
    - Do NOT explain techniques.
    - Do NOT mention Python or pandas functions.
    - Mention exact column names.

    Output format:

    Issues Found:
    - issue 1
    - issue 2

    Severity:
    Low / Medium / High
    """

    response = llm.invoke([
        HumanMessage(content=prompt)
    ])

    return {
        "consistency_findings": response.content
    }


# ==========================================
# Final Report Agent
# ==========================================

def report_agent(state: AgentState):

    print("Running Report Agent...")

    prompt = f"""
    Create a professional report using findings
    from two independent detection agents.

    Data Quality Findings:
    {state["quality_findings"]}

    Consistency Findings:
    {state["consistency_findings"]}

    Format:

    1. Summary
    2. Data Quality Issues
    3. Consistency Issues
    4. Recommendations
    """

    response = llm.invoke([
        HumanMessage(content=prompt)
    ])

    return {
        "final_report": response.content
    }