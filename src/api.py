import json
import pandas as pd
from io import BytesIO
from pathlib import Path
from fastapi import FastAPI, HTTPException, UploadFile, File
from psycopg2.extras import RealDictCursor
from src.database import get_connection
from src.cleaning_engine import clean_dataset
from src.ai_engine import generate_ai_analysis

# Locate project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Create FastAPI application
app = FastAPI(
    title="AI-Enabled Data Quality Pipeline",
    description="AI-powered data cleaning and quality monitoring system",
    version="1.0.0"
)


# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to AI-Enabled Data Quality Pipeline",
        "status": "Running",
        "version": "1.0.0"
    }


# Customer data API
@app.get("/customers")
def get_customers():

    connection = None

    try:
        connection = get_connection()

        with connection.cursor(
            cursor_factory=RealDictCursor
        ) as cursor:

            cursor.execute("""
                SELECT * FROM customers
                ORDER BY customer_id;
            """)

            customers = cursor.fetchall()

        return {
            "status": "success",
            "total_records": len(customers),
            "customers": customers
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve customer data"
        )

    finally:
        if connection is not None:
            connection.close()


# Data quality score API
@app.get("/quality-score")
def get_quality_score():

    report_path = BASE_DIR / "reports/quality_report.csv"

    if not report_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Quality report not found"
        )

    try:
        report = pd.read_csv(report_path)

        return {
            "status": "success",
            "quality_scores": report.to_dict(
                orient="records"
            )
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to read quality report"
        )


# Reusable CSV reading function
def read_uploaded_csv(file):

    if not (file.filename or "").lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are allowed"
        )

    max_size = 5 * 1024 * 1024
    content = file.file.read(max_size + 1)

    if len(content) > max_size:
        raise HTTPException(
            status_code=413,
            detail="File size exceeds 5 MB"
        )

    try:
        df = pd.read_csv(BytesIO(content))

    except (pd.errors.ParserError,
            pd.errors.EmptyDataError,
            UnicodeDecodeError):

        raise HTTPException(
            status_code=400,
            detail="Invalid or empty CSV file"
        )

    return df


# Dataset upload API
@app.post("/upload")
def upload_dataset(file: UploadFile = File(...)):

    df = read_uploaded_csv(file)

    return {
        "status": "success",
        "message": "Dataset uploaded successfully",
        "filename": file.filename,
        "total_records": len(df),
        "total_columns": len(df.columns),
        "columns": df.columns.tolist(),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_records": int(df.duplicated().sum())
    }


# Automatic data cleaning API
@app.post("/clean")
def clean_uploaded_dataset(
    file: UploadFile = File(...)
):

    df = read_uploaded_csv(file)

    if df.empty:
        raise HTTPException(
            status_code=400,
            detail="Dataset contains no records"
        )

    try:
        cleaned_df, summary = clean_dataset(df)

        cleaned_data = json.loads(
            cleaned_df.to_json(orient="records")
        )

        return {
            "status": "success",
            "message": "Dataset cleaned successfully",
            "filename": file.filename,
            "cleaning_summary": summary,
            "cleaned_data": cleaned_data
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to clean dataset"
        )


# AI-powered data analysis API
@app.post("/ai-analysis")
def analyse_uploaded_dataset(
    file: UploadFile = File(...)
):

    # Read uploaded dataset
    df = read_uploaded_csv(file)

    if df.empty:
        raise HTTPException(
            status_code=400,
            detail="Dataset contains no records"
        )

    # Execute cleaning engine
    try:
        cleaned_df, summary = clean_dataset(df)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to clean dataset"
        )

    # Generate Gemini AI analysis
    try:
        analysis = generate_ai_analysis(summary)

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="AI analysis unavailable. Check API configuration, internet connection and quota."
        )

    # Return cleaning results and AI recommendations
    return {
        "status": "success",
        "message": "AI analysis generated successfully",
        "filename": file.filename,
        "cleaning_summary": summary,
        "ai_analysis": analysis
    }
