from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from deep_translator import GoogleTranslator
import logging

# Load environment variables
load_dotenv()

# Logging Configuration
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

app = FastAPI(
    title="AI Utility API",
    description="Summarization, Translation and Email Generation APIs",
    version="1.0"
)

# =========================
# Home API
# =========================

@app.get("/")
def home():
    return {"message": "API Working Successfully"}


# =========================
# Request Models
# =========================

class SummarizeRequest(BaseModel):
    text: str


class TranslateRequest(BaseModel):
    text: str
    target_language: str


class EmailRequest(BaseModel):
    recipient: str
    purpose: str


# =========================
# Summarize API
# =========================

@app.post("/summarize")
def summarize(request: SummarizeRequest):

    try:
        logging.info("Summarize API Called")

        words = request.text.split()

        if len(words) <= 20:
            summary = request.text
        else:
            summary = " ".join(words[:20]) + "..."

        return {
            "summary": summary
        }

    except Exception as e:
        logging.error(str(e))

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# =========================
# Translate API
# =========================

# @app.post("/translate")
# def translate(request: TranslateRequest):

#     try:
#         logging.info("Translate API Called")

#         translated_text = GoogleTranslator(
#             source="auto",
#             target=request.target_language
#         ).translate(request.text)

#         return {
#             "translated_text": translated_text
#         }

#     except Exception as e:
#         logging.error(str(e))

#         raise HTTPException(
#             status_code=500,
#             detail=str(e)
#         )




@app.post("/translate")
def translate(request: TranslateRequest):

    try:
        logging.info("Translate API Called")

        translated_text = GoogleTranslator(
            source="auto",
            target=request.target_language.lower()
        ).translate(request.text)

        return {
            "original_text": request.text,
            "translated_text": translated_text,
            "language": request.target_language
        }

    except Exception as e:
        logging.error(str(e))

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )











# =========================
# Generate Email API
# =========================

@app.post("/generate-email")
def generate_email(request: EmailRequest):

    try:
        logging.info("Generate Email API Called")

        email_text = f"""
Subject: {request.purpose}

Dear {request.recipient},

I hope you are doing well.

I am writing regarding {request.purpose}. Kindly consider my request and let me know if any additional information is required.

Thank you for your time and consideration.

Best Regards,
Your Name
"""

        return {
            "generated_email": email_text
        }

    except Exception as e:
        logging.error(str(e))

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )