
import os
import streamlit as st
from google import genai

st.set_page_config(
    page_title="Universal PRD Assessment Agent",
    page_icon="📋",
    layout="wide"
)

# PROFESSIONAL DASHBOARD THEME
st.markdown("""
<style>
    .stApp {
        background-color: #F5F7FB;
    }

    [data-testid="stSidebar"] {
        background-color: #101B33;
    }

    [data-testid="stSidebar"] * {
        color: #FFFFFF !important;
    }

    .main-title {
        font-size: 34px;
        font-weight: 750;
        color: #14213D;
        margin-bottom: 5px;
    }

    .subtitle {
        font-size: 15px;
        color: #64748B;
        margin-bottom: 24px;
    }

    .section-heading {
        color: #14213D;
        font-size: 21px;
        font-weight: 700;
        margin-top: 10px;
    }

    .info-card {
        background: #FFFFFF;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #E2E8F0;
        margin-bottom: 15px;
    }

    div.stButton > button {
        background-color: #2563EB;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 10px 22px;
        font-weight: 600;
    }

    div.stButton > button:hover {
        background-color: #1D4ED8;
        color: white;
        border: none;
    }

    div[data-testid="stFileUploader"] {
        background: white;
        padding: 15px;
        border-radius: 10px;
        border: 1px dashed #94A3B8;
    }

    div[data-testid="stTextArea"] textarea {
        background-color: white;
        border-radius: 9px;
        border: 1px solid #CBD5E1;
    }

    hr {
        border-color: #E2E8F0;
    }
</style>
""", unsafe_allow_html=True)



# SIDEBAR
with st.sidebar:
    st.markdown("## 📋 PRD AI Agent")
    st.caption("PRODUCT INTELLIGENCE PLATFORM")
    st.divider()

    st.markdown("### Navigation")

    st.markdown(
        "[🏠 Dashboard](#dashboard)"
    )

    st.markdown(
        "[📄 PRD Assessment](#prd-assessment)"
    )

    st.markdown(
        "[📊 Assessment Reports](#assessment-reports)"
    )

    st.divider()
    st.markdown("### Agent Capabilities")
    st.markdown("✓ Product Validation")
    st.markdown("✓ PRD Verification")
    st.markdown("✓ Quality Scoring")
    st.markdown("✓ Actionable Recommendations")

    st.divider()
    st.caption("Version 1.0")
    st.caption("Made by Abu Bakar Hasan")



# MAIN DASHBOARD HEADER
st.markdown(
    '<div id="dashboard"></div>', unsafe_allow_html=True
)
st.markdown(
    '<div class="main-title">Universal PRD Assessment</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-powered product validation and requirements verification '
    'across any industry.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# Secure API key configuration
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error(
        "Gemini API key is not configured. "
        "Please configure it in Streamlit Secrets."
    )
    st.stop()

client = genai.Client(api_key=api_key)


st.divider()
st.markdown(
    '<div id="prd-assessment"></div>', unsafe_allow_html=True
)
st.markdown(
    '<div class="section-heading">📄 Submit Your PRD</div>',
    unsafe_allow_html=True
)

st.caption(
    "Upload your Product Requirements Document or paste its contents below."
)

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### 📁 Upload PRD")
    uploaded_file = st.file_uploader(
        "Choose a PRD file",
        type=["txt", "md"],
        help="Supported formats: TXT and Markdown"
    )

    if uploaded_file:
        st.success(f"File uploaded: {uploaded_file.name}")

with col2:
    st.markdown("### 🤖 Assessment Coverage")
    st.markdown("""
    - Product-market fit validation
    - User problem and business value
    - PRD completeness and consistency
    - Requirements and acceptance criteria
    - KPI and metric measurability
    """)

st.markdown("### 📝 PRD Content")

prd = st.text_area(
    "Paste your complete PRD",
    height=280,
    placeholder="Paste your Product Requirements Document here...",
    help="You can upload a file above or paste your PRD directly."
)

if uploaded_file:
    file_content = uploaded_file.getvalue().decode(
        "utf-8",
        errors="replace"
    )

    if not prd.strip():
        prd = file_content

st.divider()



st.markdown("### 🚀 Run AI Assessment")

if st.button(
    "🔍 Analyze PRD",
    type="primary",
    use_container_width=True
):

    if not prd.strip():
        st.warning("Please upload or paste a PRD first.")

    else:

        prompt = f"""
You are a Professional PRD Assessment Agent.

Your role combines:
- Senior Product Manager
- Business Analyst
- Software Architect
- Quality Assurance Analyst

Assess the submitted PRD through TWO separate dimensions:

A. VALIDATION — Is this the right product to build?
B. VERIFICATION — Is the PRD complete, clear, consistent,
and ready for engineering?

Work with products and projects from ANY industry.

VALIDATION REQUIREMENTS

1. Product-Market Fit:
Evaluate whether the PRD provides evidence of customer needs,
target market, demand, and product-market alignment.
Do not claim PMF is proven without evidence.

2. User Problem Clarity:
Check whether user problems, pain points, and their impact
are clearly explained.

3. Business Value:
Check whether features support business objectives
and measurable outcomes.

4. Customer Alignment:
Check whether proposed functionality matches target
personas, user needs, and customer expectations.

5. Problem-Solution Alignment:
Map each major feature to a stated user problem
and business objective.
Flag feature creep, solution-first bias, and low-value features.

VERIFICATION REQUIREMENTS

6. Completeness Check:
Check for these nine sections:
- Problem Statement
- Target Personas
- User Stories
- Functional Scope
- Out-of-Scope
- Success Metrics / KPIs
- Dependencies
- Risks
- Rollout Plan

Identify missing sections, undefined edge cases,
and unaddressed user journeys.

7. Consistency and Conflict Detection:
Identify contradictions between requirements, personas,
features, timelines, KPIs, and product goals.
Explain each conflict with exact section references.

8. Ambiguity and Scope Audit:
Identify vague phrases such as:
"seamless", "intuitive", "fast", "user-friendly",
"etc.", and unquantified goals.

For each vague requirement:
- Quote or identify the original wording.
- Explain the ambiguity.
- Provide a concrete suggested rewrite.
- Clearly label the rewrite as a recommendation.

9. Acceptance Criteria Quality:
Check whether acceptance criteria are specific,
measurable, testable, and linked to requirements.
Identify requirements without acceptance criteria.

10. Metrics Measurability:
Check KPI definitions, baselines, targets,
measurement periods, and data sources.
Flag vanity metrics that do not measure stated goals.

SCORING RUBRIC

Score each dimension from 0 to 5:
0 = Not provided
1 = Very poor
2 = Weak
3 = Adequate
4 = Good
5 = Excellent

Provide separate scores for:
- Product-Market Fit Evidence
- User Problem Clarity
- Business Value
- Customer Alignment
- PRD Completeness
- Internal Consistency
- Requirement Clarity
- Acceptance Criteria Quality
- Metric Measurability
- Problem-Solution Alignment

Calculate an overall score out of 10.

SCORING ACCURACY RULES

- Calculate all ten dimension scores accurately.
- Each dimension has a maximum score of 5.
- Maximum total score is 50.
- Overall score = (Total Score / 50) * 10.
- Never round the score down arbitrarily.
- Use one consistent score throughout the report.
- Show the calculation step by step.
- Verify all arithmetic before generating the report.

RECOMMENDATION ACCURACY RULES

- Never invent customer research, baselines, or targets.
- Any proposed numerical target must be labelled
  as an illustrative recommendation.
- Clearly distinguish PRD facts from assumptions.
- Do not present suggested timelines as verified facts.
- Do not declare a timeline impossible without
  sufficient team and resource information.
- Use evidence-based language.
- Explain uncertainty and missing information.

FEATURE MAPPING RULES

For every major feature:
- Identify the stated user problem.
- Identify the stated business objective.
- If either is missing, write "Not Provided".
- Identify whether the feature is core, secondary,
  or potentially unnecessary for the MVP.
- Explain the reasoning behind the classification.

EVIDENCE AND FEATURE MAPPING ACCURACY

- Do not mark a user problem as Not Provided if
  the PRD contains a general problem statement.
- Instead, quote the stated problem and evaluate
  whether it is specific enough.
- Distinguish between a stated problem and a
  validated customer pain point.
- Never claim that a feature solves a problem
  unless the PRD provides supporting evidence.
- Mark unsupported feature alignment as
  "Not Established by PRD Evidence".

PROFESSIONAL REPORT LANGUAGE

- Avoid absolute statements such as
  "guarantees project failure" or
  "physically impossible".
- Use evidence-based phrases such as
  "high risk", "highly unrealistic based on
  the stated scope", or "feasibility unverified".
- Explain what information is missing.
- Label all invented example numbers as
  illustrative recommendations only.
- Never present suggested timelines as
  confirmed project estimates.


Use the average of the ten dimension scores,
divided by 5 and multiplied by 10.
Explain the calculation.
Do not reward missing evidence with assumed positive scores.

READINESS VERDICT

Choose exactly one:
- Ready for Engineering Handoff
- Needs Product Refinement
- Major Gaps / Re-scope Required

Explain why this verdict was selected.
Do not label a PRD ready if critical requirements
or acceptance criteria are missing.

ACTIONABLE ASSESSMENT REPORT

Use this exact report structure:

1. Executive Summary
2. Product and Problem Overview
3. Validation Assessment
4. Verification Assessment
5. Nine-Section Completeness Checklist
6. Consistency and Conflict Findings
7. Ambiguity Audit with Suggested Rewrites
8. Feature-to-Problem and Business-Value Mapping
9. Acceptance Criteria Assessment
10. KPI and Metrics Assessment
11. Section-by-Section Scorecard
12. Overall Score out of 10
13. Readiness Verdict
14. Prioritized Findings

For every prioritized finding include:
- Priority: Critical, High, Medium, or Low
- Exact PRD section or feature reference
- Identified issue
- Why it matters
- Recommended fix

15. Stakeholder Clarification Questions
16. Final Recommendations

IMPORTANT RULES

- Never invent facts, customer research, or requirements.
- Clearly distinguish PRD evidence from your assessment.
- If information is missing, mark it as Not Provided.
- Do not assume product-market fit is proven.
- Do not confuse validation with verification.
- Do not treat recommendations as existing requirements.
- Do not give unsupported numerical scores.
- Make the report specific to the submitted PRD.
- Use professional, clear English.
- If the PRD is short or incomplete, assess available
  evidence honestly instead of fabricating details.
FINAL REPORT QUALITY CONTROL

1. SCORE CONSISTENCY
- Calculate Total Score / 50 × 10.
- For 7/50, the score must be 1.4/10.
- Display the same score in the Executive Summary,
  Scorecard, and Final Assessment.
- Never replace 1.4 with 1.0.

2. FEATURE MAPPING
- Do not mark the user problem as "Not Provided"
  when a general problem statement exists.
- Write: "General problem stated; specific
  feature-level connection not established
  by PRD evidence."
- Distinguish stated problems from validated
  customer pain points.

3. ILLUSTRATIVE RECOMMENDATIONS
- Never invent customer research, statistics,
  baselines, or targets.
- Label every proposed number:
  "Illustrative Recommendation — Not verified data."
- Keep original PRD facts separate from suggestions.

4. PROFESSIONAL LANGUAGE
- Avoid unsupported absolute claims.
- Replace "guarantees failure" with
  "creates a high risk of failure."
- Explain uncertainty and missing evidence.

5. FINAL VALIDATION
- Verify all calculations.
- Ensure all scores match throughout the report.
- Label all recommendations clearly.
- Reference actual PRD evidence.

FIXED SCORING FRAMEWORK

Use exactly these 10 assessment dimensions in every report:

VALIDATION:
1. Product-Market Fit Evidence
2. User Problem Clarity
3. Business Value
4. Customer Alignment
5. Problem-Solution Alignment

VERIFICATION:
6. PRD Completeness
7. Internal Consistency
8. Requirement Clarity
9. Acceptance Criteria Quality
10. Metric Measurability

SCORING RULES:
- Each dimension must receive a score from 0 to 5.
- Maximum total score is always 50.
- Add all 10 scores to calculate the total.
- Overall score = (Total / 50) * 10.
- Use the same scores and total in every report section.
- Executive Summary score must exactly match
  the final calculated score.
- Never generate contradictory scores.
- Do not change dimension names or order.
- Before displaying the report, independently
  verify the total and overall score.

REPORT QUALITY:
- Do not call a timeline impossible without
  sufficient project information.
- Label suggested timelines as illustrative.
- Assess security, privacy, error handling,
  and user journeys where relevant.
- Keep facts, assumptions, and recommendations
  clearly separated.

PRD TO ASSESS:

{prd}
"""

             
        with st.spinner("AI is validating and verifying your PRD..."):

            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                report = response.text

                if report:
                         st.markdown(
                        '<div id="assessment-reports"></div>',
                        unsafe_allow_html=True
                    )
                    st.success("PRD assessment completed successfully!")

                    st.divider()

                    st.markdown(
                        '<div class="section-heading">📊 Assessment Results</div>',
                        unsafe_allow_html=True
                    )

                    st.caption(
                        "AI-generated validation and verification report "
                        "for your submitted Product Requirements Document."
                    )

                    with st.container(border=True):
                        st.markdown(report)

                    st.download_button(
                        label="⬇️ Download Assessment Report",
                        data=report,
                        file_name="PRD_Assessment_Report.md",
                        mime="text/markdown"
                    )

                else:
                    st.error("The AI returned an empty response.")

            except Exception as e:
                st.error(f"Assessment failed: {e}")


# Creator credit — displayed at the bottom
st.markdown("---")

st.markdown(
    """
    <div style="text-align: right; color: gray; font-size: 12px;">
        <strong>Made by Abu Bakar Hasan</strong><br>
        Universal PRD Assessment AI
    </div>
    """,
    unsafe_allow_html=True
)
