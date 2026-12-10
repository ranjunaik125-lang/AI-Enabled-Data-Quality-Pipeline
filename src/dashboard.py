import streamlit as st
import pandas as pd
import requests
import hashlib
import numpy as np
import plotly.express as px
from io import BytesIO

# FastAPI backend URL
API_URL = "http://127.0.0.1:8000"

# Page configuration
st.set_page_config(
    page_title="AI Data Quality Pipeline",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)
# Professional Pastel 3D Dashboard Theme
st.markdown("""
<style>

/* Main dashboard background */
.stApp {
    background: linear-gradient(
        135deg,
        #DCECE7 0%,
        #FCE9DA 45%,
        #F3C5B7 100%
    );
    color: #26332E;
}

/* Top header */
[data-testid="stHeader"] {
    background: transparent;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #657166,
        #4B5950
    );
    border-right: 1px solid #87958A;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] li {
    color: #FFFFFF !important;
}

/* Main headings */
h1, h2, h3 {
    color: #26332E !important;
    font-weight: 700 !important;
    letter-spacing: -0.5px;
}

/* Dashboard spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Raised 3D cards */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255, 250, 246, 0.88);
    border: 1px solid rgba(255,255,255,0.95);
    border-radius: 22px;
    box-shadow:
        8px 10px 20px rgba(74, 88, 78, 0.16),
        -5px -5px 15px rgba(255,255,255,0.7);
    padding: 12px;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: #DCECE7;
    border-radius: 20px;
    padding: 22px;
    border: 1px solid rgba(255,255,255,0.9);
    box-shadow:
        6px 8px 14px rgba(74,88,78,0.18),
        -4px -4px 10px rgba(255,255,255,0.8);
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #26332E !important;
    font-weight: 700;
}

/* Pastel metric variations */
[data-testid="stColumn"]:nth-child(1)
[data-testid="stMetric"] {
    background: #99CDD8;
}

[data-testid="stColumn"]:nth-child(2)
[data-testid="stMetric"] {
    background: #DCECE7;
}

[data-testid="stColumn"]:nth-child(3)
[data-testid="stMetric"] {
    background: #FCE9DA;
}

[data-testid="stColumn"]:nth-child(4)
[data-testid="stMetric"] {
    background: #F3C5B7;
}

/* 3D buttons */
.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(
        145deg,
        #87988C,
        #657166
    );
    color: white !important;
    border: 1px solid #87988C;
    border-radius: 14px;
    padding: 12px 22px;
    font-weight: 600;
    box-shadow:
        0px 5px 0px #4B5950,
        0px 8px 14px rgba(0,0,0,0.15);
    transition: all 0.2s ease;
}

.stButton > button p,
.stDownloadButton > button p {
    color: white !important;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    transform: translateY(-2px);
    background: #4B5950;
}

.stButton > button:active,
.stDownloadButton > button:active {
    transform: translateY(4px);
    box-shadow: none;
}

/* File uploader */
[data-testid="stFileUploaderDropzone"] {
    background: #DCECE7;
    border: 2px dashed #99CDD8;
    border-radius: 18px;
    padding: 22px;
}


/* Chart cards */
[data-testid="stPlotlyChart"] {
    background: #FFFAF6;
    border-radius: 22px;
    border: 1px solid #FFFFFF;
    padding: 0 !important;
    width: 100%;
    max-width: 100%;
    box-sizing: border-box;
    overflow: hidden;
    box-shadow:
        6px 8px 18px rgba(74,88,78,0.14);
}

/* Data tables */
[data-testid="stDataFrame"] {
    background: #FFFAF6;
    border-radius: 16px;
    padding: 0;
    max-width: 100%;
    overflow: hidden;
    box-shadow:
        5px 6px 14px rgba(74,88,78,0.12);
}

/* Expanders */
[data-testid="stExpander"] {
    background: rgba(255,250,246,0.8);
    border-radius: 16px;
}

/* Section dividers */
hr {
    border-color: rgba(101,113,102,0.25);
}

/* Refined pastel background */
.stApp {
    background: linear-gradient(
        135deg,
        #E5ECE8 0%,
        #F8F4EE 50%,
        #F3D4C8 100%
    );
}

/* Main content spacing */
.block-container {
    padding-top: 2.5rem !important;
    padding-bottom: 2rem !important;
}

/* Reduce section spacing */
[data-testid="stMain"] hr {
    margin: 12px 0 !important;
}

/* Improve text readability */
[data-testid="stMain"] p,
[data-testid="stMain"] label {
    color: #26332E !important;
}

/* Professional raised feature cards */
[class*="st-key-card_"] {
    border-radius: 22px !important;
    padding: 20px !important;
    border: 1px solid #FFFFFF !important;
    box-shadow:
        7px 9px 16px rgba(74,88,78,0.18),
        -4px -4px 12px rgba(255,255,255,0.8);
    min-height: 175px;
    transition: transform 0.2s ease;
}

[class*="st-key-card_"]:hover {
    transform: translateY(-4px);
}

/* Individual card colours */
.st-key-card_processing {
    background: #99CDD8 !important;
}

.st-key-card_cleaning {
    background: #DCECE7 !important;
}

.st-key-card_analytics {
    background: #FCE9DA !important;
}

.st-key-card_ai {
    background: #F3C5B7 !important;
}

/* Workspace panel */
.st-key-workspace {
    background: #FFFAF6 !important;
    border-radius: 22px !important;
    padding: 22px !important;
    box-shadow: 7px 9px 20px rgba(74,88,78,0.15);
}

/* Compact card headings */
[class*="st-key-card_"] h3 {
    font-size: 21px !important;
}

/* Button text */
.stButton > button p,
.stDownloadButton > button p {
    color: #FFFFFF !important;
}

/* Consistent light theme and readable controls */
[data-testid="stMain"] [data-testid="stWidgetLabel"] p,
[data-testid="stMain"] [data-testid="stMetricLabel"] p {
    color: #26332E !important;
}
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #F0F5F1 !important;
}
[data-testid="stMain"] [data-testid="stFileUploaderDropzone"] button {
    color: #26332E !important;
    background: #FFFAF6;
    border-color: #87988C;
}
[data-testid="stPlotlyChart"] > div {
    max-width: 100%;
}
.stButton > button:focus-visible,
.stDownloadButton > button:focus-visible {
    outline: 2px solid #26332E;
    outline-offset: 3px;
}
</style>
""", unsafe_allow_html=True)


# Consistent chart styling, independent of Streamlit's theme.
def pastel_chart(fig, **layout):
    defaults = dict(
        template="plotly_white",
        paper_bgcolor="#FFFAF6",
        plot_bgcolor="#FFFAF6",
        font=dict(color="#26332E", family="Arial", size=13),
        margin=dict(l=48, r=24, t=75, b=60),
        height=420,
    )
    defaults.update(layout)
    fig.update_layout(**defaults)
    return fig


# Sidebar
with st.sidebar:

    st.title("🗄️ Data Quality AI")
    st.caption("Version 1.0.0")

    st.divider()

    st.subheader("Pipeline Workflow")

    st.markdown("""
    - 📁 Dataset Upload
    - ⚙️ Data Cleaning
    - 📊 Quality Analysis
    - 🤖 AI Insights
    - 🗄️ Database
    """)

    st.divider()

    st.subheader("Technology Stack")

    st.markdown("""
    - Python
    - Pandas & NumPy
    - FastAPI
    - PostgreSQL
    - Gemini AI
    - Streamlit
    - Plotly
    """)

    st.divider()
    st.caption("Developed by Ranjan Naik")


# Main dashboard heading
st.title("📊 AI-Enabled Data Quality Pipeline")

st.caption(
    "Intelligent data processing, automatic cleaning "
    "and AI-powered quality monitoring platform"
)

st.divider()

# System features
st.header("System Features")

col1, col2, col3, col4 = st.columns(4)

with col1:
    with st.container(
        border=True,
        key="card_processing"
    ):
        st.subheader("📁 Data Processing")
        st.write("Upload and inspect customer datasets.")

with col2:
    with st.container(
        border=True,
        key="card_cleaning"
    ):
        st.subheader("⚙️ Auto Cleaning")
        st.write("Detect and handle data quality errors.")

with col3:
    with st.container(
        border=True,
        key="card_analytics"
    ):
        st.subheader("📊 Quality Analytics")
        st.write("Measure and compare data quality.")

with col4:
    with st.container(
        border=True,
        key="card_ai"
    ):
        st.subheader("🤖 Gemini AI")
        st.write("Generate intelligent recommendations.")

st.divider()

# Dataset workspace
st.header("Dataset Workspace")

with st.container(border=True, key="workspace"):
    st.subheader("📤 CSV Dataset Processing")

    uploaded_file = st.file_uploader(
        "Choose a CSV file",
        type=["csv"],
        help="Maximum supported file size: 5 MB"
    )

    if uploaded_file is not None:

        if uploaded_file.size > 5 * 1024 * 1024:
            st.error("File size exceeds 5 MB.")

        else:

            # Read uploaded file content
            file_bytes = uploaded_file.getvalue()

            # Identify the uploaded file
            file_id = hashlib.sha256(
                file_bytes
            ).hexdigest()

            # Reset old results for a new dataset
            if st.session_state.get("file_id") != file_id:
                st.session_state["file_id"] = file_id
                st.session_state.pop("cleaning_result", None)
                st.session_state.pop("ai_result", None)

            try:
                df = pd.read_csv(BytesIO(file_bytes))

            except Exception:
                st.error("Unable to read the CSV file.")
                st.stop()

            if df.empty:
                st.warning("Dataset contains no records.")
                st.stop()

            st.success("Dataset uploaded successfully!")

            st.write("File Name:", uploaded_file.name)

            # Dataset overview
            st.subheader("Dataset Overview")

            m1, m2, m3, m4 = st.columns(4)

            m1.metric("Total Records", len(df))
            m2.metric("Total Columns", len(df.columns))

            m3.metric(
                "Missing Values",
                int(df.isnull().sum().sum())
            )

            m4.metric(
                "Duplicate Records",
                int(df.duplicated().sum())
            )

            # Display original dataset
            st.subheader("Original Dataset")

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.divider()

            # Automatic cleaning button
            if st.button(
                "⚙️ Clean Dataset",
                type="primary"
            ):

                st.session_state.pop(
                    "cleaning_result", None
                )
                st.session_state.pop("ai_result", None)

                with st.spinner("Cleaning dataset..."):

                    try:

                        files = {
                            "file": (
                                uploaded_file.name,
                                file_bytes,
                                "text/csv"
                            )
                        }

                        # Send file to FastAPI
                        response = requests.post(
                            f"{API_URL}/clean",
                            files=files,
                            timeout=60
                        )

                        if response.status_code == 200:

                            st.session_state[
                                "cleaning_result"
                            ] = response.json()

                        else:

                            st.error(
                                f"Cleaning failed: "
                                f"{response.text}"
                            )

                    except requests.exceptions.ConnectionError:

                        st.error(
                            "Unable to connect to FastAPI. "
                            "Make sure the backend is running."
                        )

                    except requests.exceptions.Timeout:

                        st.error("Request timed out.")

                    except requests.exceptions.RequestException:

                        st.error("Unable to process the request.")

            # Display cleaning results
            if "cleaning_result" in st.session_state:

                result = st.session_state["cleaning_result"]

                summary = result["cleaning_summary"]

                st.success("Dataset cleaned successfully!")

                st.subheader("Data Cleaning Results")

                c1, c2, c3, c4 = st.columns(4)

                c1.metric(
                    "Original Records",
                    summary["original_records"]
                )

                c2.metric(
                    "Cleaned Records",
                    summary["cleaned_records"]
                )

                c3.metric(
                    "Duplicates Removed",
                    summary["duplicates_removed"]
                )

                c4.metric(
                    "Needs Review",
                    summary["records_needing_review"]
                )

                st.subheader("Cleaning Summary")

                summary_df = pd.DataFrame(
                    summary.items(),
                    columns=["Metric", "Value"]
                )

                summary_df["Metric"] = (
                    summary_df["Metric"]
                    .str.replace("_", " ")
                    .str.title()
                )

                st.dataframe(
                    summary_df,
                    use_container_width=True,
                    hide_index=True
                )

    else:

        st.session_state.pop("file_id", None)
        st.session_state.pop("ai_result", None)
        st.session_state.pop("ai_file_id", None)
        st.session_state.pop("cleaning_result", None)

        st.info("Please upload a CSV file to continue.")


# Data quality analytics
if (
    uploaded_file is not None
    and uploaded_file.size <= 5 * 1024 * 1024
    and "cleaning_result" in st.session_state
):

    result = st.session_state["cleaning_result"]
    summary = result["cleaning_summary"]

    st.divider()

    st.header("📊 Data Quality Analytics")

    chart1, chart2 = st.columns(2)

    # Data quality issues chart
    with chart1:

        issues_df = pd.DataFrame({
            "Issue": [
                "Duplicate Records",
                "Invalid Ages",
                "Invalid Emails",
                "Invalid Salaries",
                "City Spelling Errors"
            ],
            "Count": [
                summary["duplicates_removed"],
                summary["invalid_ages_handled"],
                summary["invalid_emails_handled"],
                summary["invalid_salaries_handled"],
                summary["cities_corrected"]
            ]
        })

        fig1 = px.bar(
            issues_df,
            x="Count",
            y="Issue",
            orientation="h",
            color="Issue",
            text="Count",
            title="Data Quality Issues Handled",
            color_discrete_sequence=[
                "#99CDD8", "#87988C", "#F3C5B7", "#D5DDCE", "#D9A98B"
            ]
        )

        pastel_chart(
            fig1,
            showlegend=False,
            xaxis_title="Number of Issues",
            yaxis_title=None,
            xaxis=dict(dtick=1, gridcolor="#E2E7DF", automargin=True),
            yaxis=dict(automargin=True, autorange="reversed"),
            margin=dict(l=35, r=28, t=75, b=50)
        )
        fig1.update_traces(textposition="auto")

        st.plotly_chart(
            fig1,
            use_container_width=True,
            theme=None
        )

    # Customer review status chart
    with chart2:

        review_df = pd.DataFrame({
            "Status": [
                "Complete",
                "Needs Review"
            ],
            "Records": [
                summary["complete_records"],
                summary["records_needing_review"]
            ]
        })

        fig2 = px.pie(
            review_df,
            names="Status",
            values="Records",
            hole=0.55,
            title="Customer Review Status",
            color="Status",
            color_discrete_map={
                "Complete": "#87988C",
                "Needs Review": "#F3C5B7"
            }
        )

        pastel_chart(
            fig2,
            legend=dict(orientation="h", x=0.5, xanchor="center", y=-0.12),
            margin=dict(l=22, r=22, t=75, b=65)
        )
        fig2.update_traces(
            textinfo="percent",
            textposition="inside",
            insidetextfont=dict(color="#26332E"),
            marker=dict(line=dict(color="#FFFAF6", width=2))
        )

        st.plotly_chart(
            fig2,
            use_container_width=True,
            theme=None
        )



# Dynamic data quality scores
if (
    uploaded_file is not None
    and uploaded_file.size <= 5 * 1024 * 1024
    and "cleaning_result" in st.session_state
):

    # Required customer columns
    score_columns = [
        "customer_id", "name", "age",
        "email", "city", "salary"
    ]

    valid_cities = [
        "Bangalore", "Mumbai", "Mangalore",
        "Udupi", "Mysore", "Chennai", "Delhi"
    ]

    # Reusable quality scoring function
    def calculate_quality(data):

        data = data[score_columns].copy()

        data = data.replace(
            r"^\s*$", np.nan, regex=True
        )

        # Completeness score
        completeness = (
            data.notna().sum().sum() / data.size
        ) * 100

        # Uniqueness score
        uniqueness = (
            len(data.drop_duplicates()) / len(data)
        ) * 100

        # Validate ages
        ages = pd.to_numeric(
            data["age"], errors="coerce"
        )

        valid_ages = (
            ages.between(0, 120) &
            ages.mod(1).eq(0)
        ).sum()

        # Validate emails
        email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

        valid_emails = (
            data["email"].astype("string")
            .str.match(email_pattern, na=False)
        ).sum()

        # Validate salaries
        salaries = pd.to_numeric(
            data["salary"], errors="coerce"
        )

        valid_salaries = (
            (salaries >= 0) &
            np.isfinite(salaries)
        ).sum()

        # Validate city names
        valid_city_count = (
            data["city"].isin(valid_cities).sum()
        )

        # Count checked values
        checked_values = data[
            ["age", "email", "salary", "city"]
        ].notna().sum().sum()

        total_valid = (
            valid_ages +
            valid_emails +
            valid_salaries +
            valid_city_count
        )

        validity = (
            total_valid / checked_values * 100
            if checked_values > 0 else None
        )

        # Overall quality score
        overall = (
            (completeness + uniqueness + validity) / 3
            if validity is not None else None
        )

        return {
            "Completeness": completeness,
            "Uniqueness": uniqueness,
            "Validity": validity,
            "Overall Quality": overall
        }

    # Retrieve cleaned dataset
    cleaned_df = pd.DataFrame(
        st.session_state["cleaning_result"]["cleaned_data"]
    )

    # Calculate before and after scores
    before = calculate_quality(df)
    after = calculate_quality(cleaned_df)

    st.divider()

    st.header("📈 Data Quality Score Comparison")

    # Format percentage scores
    def format_score(value):
        return f"{value:.2f}%" if value is not None else "N/A"

    # Display overall metrics
    q1, q2, q3 = st.columns(3)

    q1.metric(
        "Before Cleaning",
        format_score(before["Overall Quality"])
    )

    q2.metric(
        "After Cleaning",
        format_score(after["Overall Quality"])
    )

    if (
        before["Overall Quality"] is not None
        and after["Overall Quality"] is not None
    ):
        improvement = (
            after["Overall Quality"] -
            before["Overall Quality"]
        )

        q3.metric(
            "Quality Improvement",
            f"{improvement:+.2f} pp"
        )
    else:
        q3.metric("Quality Improvement", "N/A")

    # Create comparison dataframe
    comparison_df = pd.DataFrame({
        "Metric": list(before.keys()),
        "Before Cleaning": list(before.values()),
        "After Cleaning": list(after.values())
    })

    # Create interactive comparison chart
    fig3 = px.bar(
        comparison_df,
        x="Metric",
        y=["Before Cleaning", "After Cleaning"],
        barmode="group",
        title="Before vs After Data Quality",
        color_discrete_sequence=["#99CDD8", "#87988C"]
    )

    pastel_chart(
        fig3,
        yaxis_title="Quality Score (%)",
        yaxis_range=[0, 105],
        xaxis_title="Quality Metrics",
        xaxis=dict(automargin=True),
        yaxis=dict(gridcolor="#E2E7DF", automargin=True),
        legend=dict(
            title_text="",
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ),
        margin=dict(l=48, r=24, t=100, b=65),
        height=450,
        bargap=0.25
    )

    fig3.update_traces(marker_line_width=0)

    st.plotly_chart(
        fig3,
        use_container_width=True,
        theme=None
    )

    # Display score comparison table
    st.dataframe(
        comparison_df.round(2),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Validity excludes missing values. "
        "Quality scores do not guarantee factual accuracy."
    )


# Original and cleaned dataset comparison
if (
    uploaded_file is not None
    and uploaded_file.size <= 5 * 1024 * 1024
    and "cleaning_result" in st.session_state
):

    result = st.session_state["cleaning_result"]

    cleaned_df = pd.DataFrame(
        result["cleaned_data"]
    )

    st.divider()

    st.header("📋 Dataset Comparison")

    st.caption(
        "Compare customer records before "
        "and after automatic data cleaning."
    )

    original_col, cleaned_col = st.columns(2)

    # Original dataset
    with original_col:

        st.subheader("Original Dataset")

        st.metric("Original Records", len(df))

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True,
            height=400
        )

    # Cleaned dataset
    with cleaned_col:

        st.subheader("Cleaned Dataset")

        st.metric("Cleaned Records", len(cleaned_df))

        st.dataframe(
            cleaned_df,
            use_container_width=True,
            hide_index=True,
            height=400
        )

    st.divider()

    # Records requiring human verification
    st.subheader("⚠️ Records Requiring Review")

    review_df = cleaned_df[
        cleaned_df["review_status"] == "Needs Review"
    ]

    if review_df.empty:

        st.success(
            "No customer records require review."
        )

    else:

        st.warning(
            f"{len(review_df)} customer records "
            "require human verification."
        )

        st.dataframe(
            review_df,
            use_container_width=True,
            hide_index=True
        )


# Gemini AI recommendations
if (
    uploaded_file is not None
    and uploaded_file.size <= 5 * 1024 * 1024
    and "cleaning_result" in st.session_state
):

    st.divider()

    st.header("🤖 Gemini AI Recommendations")

    st.write(
        "Generate intelligent insights and recommendations "
        "based on your data cleaning results."
    )

    # Reset AI results when a different file is uploaded
    if st.session_state.get("ai_file_id") != file_id:

        st.session_state["ai_file_id"] = file_id
        st.session_state.pop("ai_result", None)

    # AI analysis button
    if st.button(
        "🤖 Generate AI Analysis",
        type="primary"
    ):

        st.session_state.pop("ai_result", None)

        with st.spinner("Gemini AI is analysing your dataset..."):

            try:

                files = {
                    "file": (
                        uploaded_file.name,
                        file_bytes,
                        "text/csv"
                    )
                }

                # Send request to FastAPI
                response = requests.post(
                    f"{API_URL}/ai-analysis",
                    files=files,
                    timeout=120
                )

                if response.status_code == 200:

                    st.session_state["ai_result"] = (
                        response.json()["ai_analysis"]
                    )

                elif response.status_code == 503:

                    st.error(
                        "Gemini AI is currently unavailable. "
                        "Check your internet connection "
                        "and API quota."
                    )

                else:

                    st.error(
                        f"AI analysis failed: "
                        f"{response.status_code}"
                    )

            except requests.exceptions.ConnectionError:

                st.error(
                    "Unable to connect to FastAPI. "
                    "Make sure the backend is running."
                )

            except requests.exceptions.Timeout:

                st.error(
                    "AI analysis timed out. Please try again."
                )

            except requests.exceptions.RequestException:

                st.error("Unable to generate AI analysis.")

            except (ValueError, KeyError):

                st.error("Invalid response from the backend.")

    # Display AI-generated analysis
    if "ai_result" in st.session_state:

        st.success(
            "AI analysis generated successfully!"
        )

        with st.container(border=True):

            st.subheader("AI Data Quality Report")

            st.markdown(
                st.session_state["ai_result"]
            )

        st.caption(
            "AI-generated recommendations require "
            "human verification."
        )

    else:

        st.info(
            "Click Generate AI Analysis to receive "
            "personalised recommendations for your dataset."
        )


# Download functionality
if (
    uploaded_file is not None
    and uploaded_file.size <= 5 * 1024 * 1024
    and "cleaning_result" in st.session_state
):

    st.divider()

    st.header("📥 Download Results")

    st.write(
        "Download your processed dataset "
        "and AI-generated quality report."
    )

    result = st.session_state["cleaning_result"]

    cleaned_df = pd.DataFrame(
        result["cleaned_data"]
    )

    download_col1, download_col2 = st.columns(2)

    # Download cleaned CSV dataset
    with download_col1:

        with st.container(border=True):

            st.subheader("📁 Cleaned Dataset")

            st.write(
                "Download the processed customer "
                "records in CSV format."
            )

            csv_data = cleaned_df.to_csv(
                index=False
            ).encode("utf-8-sig")

            st.download_button(
                label="📥 Download Cleaned CSV",
                data=csv_data,
                file_name="cleaned_customers.csv",
                mime="text/csv",
                key="download_cleaned_csv"
            )

    # Download AI-generated report
    with download_col2:

        with st.container(border=True):

            st.subheader("🤖 AI Quality Report")

            st.write(
                "Download AI-generated analysis "
                "and recommendations."
            )

            if "ai_result" in st.session_state:

                report_content = (
                    "# AI-Enabled Data Quality Report\n\n"
                    + st.session_state["ai_result"]
                )

                st.download_button(
                    label="📥 Download AI Report",
                    data=report_content.encode("utf-8"),
                    file_name="ai_quality_report.md",
                    mime="text/markdown",
                    key="download_ai_report"
                )

            else:

                st.info(
                    "Generate AI Analysis first "
                    "to download the report."
                )


# PostgreSQL database records
st.divider()

st.header("🗄️ PostgreSQL Customer Database")

st.write(
    "Retrieve and view customer records stored "
    "in our PostgreSQL database."
)

# Load customer records button
if st.button(
    "🗄️ Load Customer Records",
    type="primary"
):

    st.session_state.pop("database_records", None)

    with st.spinner("Retrieving customer records..."):

        try:

            response = requests.get(
                f"{API_URL}/customers",
                timeout=30
            )

            if response.status_code == 200:

                st.session_state["database_records"] = (
                    response.json()["customers"]
                )

            else:

                st.error(
                    "Unable to retrieve customer records."
                )

        except requests.exceptions.ConnectionError:

            st.error(
                "Unable to connect to FastAPI. "
                "Make sure the backend is running."
            )

        except requests.exceptions.Timeout:

            st.error("Database request timed out.")

        except requests.exceptions.RequestException:

            st.error("Unable to process the request.")

        except (ValueError, KeyError):

            st.error("Invalid response from the backend.")


# Display database records
if "database_records" in st.session_state:

    database_df = pd.DataFrame(
        st.session_state["database_records"]
    )

    if database_df.empty:

        st.info("No customer records found.")

    else:

        st.success(
            "Customer records retrieved successfully!"
        )

        d1, d2, d3 = st.columns(3)

        d1.metric(
            "Total Customers",
            len(database_df)
        )

        d2.metric(
            "Complete Records",
            int(
                (database_df["review_status"]
                 == "Complete").sum()
            )
        )

        d3.metric(
            "Needs Review",
            int(
                (database_df["review_status"]
                 == "Needs Review").sum()
            )
        )

        st.subheader("Stored Customer Records")

        st.dataframe(
            database_df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Records retrieved directly from PostgreSQL."
        )


# Project information
with st.expander("About This Project"):

    st.write(
        "The AI-Enabled Data Quality Pipeline is a "
        "data engineering application designed to detect, "
        "handle and analyse data quality problems using "
        "Python, PostgreSQL, FastAPI and Gemini AI."
    )

st.divider()

st.caption(
    "Developed by Ranjan Naik | "
    "Artificial Intelligence & Machine Learning Project"
)
