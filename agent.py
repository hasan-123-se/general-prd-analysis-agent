
import os
import streamlit as st
from google import genai

st.set_page_config(
    page_title="Universal PRD Analysis Agent",
    page_icon="📋",
    layout="wide"
)

st.title("📋 Universal PRD Analysis AI Agent")
st.write("Upload or paste any Product Requirements Document and get a detailed AI analysis.")

# API key is stored securely in Streamlit Secrets
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key is not configured. Please configure it in Streamlit Secrets.")
    st.stop()

client = genai.Client(api_key=api_key)

st.subheader("Enter your PRD")

uploaded_file = st.file_uploader(
    "Upload a text-based PRD file",
    type=["txt", "md"]
)

prd = st.text_area(
    "Or paste your PRD here",
    height=300,
    placeholder="Paste your complete Product Requirements Document..."
)

if uploaded_file:
    file_content = uploaded_file.getvalue().decode("utf-8", errors="replace")
    if not prd.strip():
        prd = file_content

if st.button("🔍 Analyze PRD", type="primary"):
    if not prd.strip():
        st.warning("Please upload or paste a PRD first.")
    else:
        prompt = f"""
You are a senior Business Analyst, Product Manager,
Software Architect, and Quality Assurance expert.

Analyze the following Product Requirements Document.
You must work with ANY industry, product, software,
business, platform, or project.

Provide a professional report with these sections:

1. Executive Summary
2. Product Goals and Objectives
3. Target Users and Stakeholders
4. User Roles and Permissions
5. Functional Requirements
6. Ambiguous Requirements
7. Missing Requirements
8. Conflicting Requirements
9. User Journey and Workflow Analysis
10. Acceptance Criteria
11. Non-Functional Requirements
12. Technical and Business Risks
13. Dependencies and Constraints
14. Stakeholder Clarification Questions
15. Recommended Improvements
16. Priority Suggestions
17. PRD Quality Score out of 10
18. Final Conclusion

IMPORTANT RULES:
- Do not assume missing information.
- Do not invent requirements.
- Clearly distinguish facts from recommendations.
- Explain why each identified issue matters.
- If a section has insufficient information, say so.
- Use clear, professional English.
- Make the analysis specific to the submitted PRD.

PRD:
{prd}
"""

        with st.spinner("AI is analyzing your PRD..."):
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                report = response.text

                if report:
                    st.success("PRD analysis completed!")
                    st.subheader("📊 PRD Analysis Report")
                    st.markdown(report)

                    st.download_button(
                        label="⬇️ Download Analysis Report",
                        data=report,
                        file_name="PRD_Analysis_Report.md",
                        mime="text/markdown"
                    )
                else:
                    st.error("The AI returned an empty response.")

            except Exception as e:
                st.error(f"Analysis failed: {e}")  
                st.markdown(
    """
    <div style="text-align: right; color: gray; font-size: 12px;">
        <strong>Made by Abu Bakar Hasan</strong><br>
        Universal PRD Analysis AI
    </div>
    """,
    unsafe_allow_html=True
)
                
