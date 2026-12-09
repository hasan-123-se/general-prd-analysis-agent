# Universal PRD Assessment AI Agent

An AI-powered Product Requirements Document (PRD) assessment platform that validates product ideas and verifies requirements quality across different industries.

 Project Overview

The Universal PRD Assessment AI Agent helps product managers, business analysts, and development teams evaluate the quality and readiness of their PRDs before engineering handoff.

The system uses Google's Gemini API to analyze submitted PRDs and generate structured assessment reports with scores, findings, and actionable recommendations.

 Key Features

- Upload PRD files in TXT and Markdown formats.
- Paste PRD content directly into the application.
- Product-market fit and user problem validation.
- Business value and customer alignment assessment.
- PRD completeness and internal consistency checks.
- Requirement clarity and acceptance criteria evaluation.
- Success metrics and KPI measurability analysis.
- Feature-to-problem alignment.
- Overall quality scoring and recommendations.
- Downloadable Markdown assessment reports.

 Assessment Framework

The agent uses 10 assessment dimensions, each scored from 0 to 5.

 Validation

1. Product-Market Fit Evidence
2. User Problem Clarity
3. Business Value
4. Customer Alignment
5. Problem-Solution Alignment

 Verification

6. PRD Completeness
7. Internal Consistency
8. Requirement Clarity
9. Acceptance Criteria Quality
10. Metric Measurability
**Scoring Formula:**

Overall Score = (Total Score / 50) × 10

 Technology Stack

- Python
- Streamlit
- Google Gemini API
- GitHub
- Streamlit Community Cloud

 Project Structure

```text
universal-prd-agent/
│
├── agent.py
├── requirements.txt
└── README.md
```

 Installation and Setup

1. Clone the repository.
2. Install dependencies.
3. Configure the Gemini API key securely.
4. Run the Streamlit application.

### Dependencies

```text
streamlit
google-gemini
```

 API Configuration

Configure the environment variable `GEMINI_API_KEY` using Streamlit Community Cloud Secrets.

Never publish API keys in source code or public repositories.

How to Use

1. Open the deployed application.
2. Upload a PRD file or paste PRD content.
3. Run the AI assessment.
4. Review the validation and verification findings.
5. Review the overall score and recommendations.
6. Download the generated report.

 Testing

The agent is evaluated using sample PRDs from different domains, including:

- QuickCart — E-commerce application.
- MediConnect — Healthcare appointment management platform.

Testing focuses on identifying ambiguous requirements, missing sections, scope creep, weak metrics, and inconsistencies.

 Limitations

- Assessment quality depends on the information provided in the PRD.
- AI-generated recommendations require human review.
- Product-market fit cannot be conclusively established without real customer and market evidence.
- Gemini API availability may vary.

 Deployment

Hosted using Streamlit Community Cloud.

**Live Application:** https://general-prd-analysis-agent-8cqih9kz7hhq2ywwekcozj.streamlit.app/

 Author

Made by Abu Bakar Hasan
