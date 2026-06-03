
from parsing import extract_text_from_pdf

from fastapi import FastAPI, UploadFile, File

app = FastAPI()

@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
        resume_text = extract_text_from_pdf(
        f"resumes/{file.filename}"
    )
