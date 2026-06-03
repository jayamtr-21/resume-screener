from fastapi import FastAPI, UploadFile, File, Form
from parsing import extract_text_from_pdf
from embeddings import get_embedding
from similarity import get_similarityscore

app = FastAPI()


@app.get("/")
def home():
    return {"message": "API is running"}
@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...), job_description: str = Form(...)):
        contents = await file.read()

        temp_file = "temp_resume.pdf"

        with open(temp_file, "wb") as f:
            f.write(contents)
        
        resume_text = extract_text_from_pdf(temp_file)
        job_vector = get_embedding(job_description)
        resume_vector = get_embedding(resume_text)
        similarity_score = get_similarityscore(job_vector, resume_vector)
        return {
                "filename": file.filename,
                "similarity_score": similarity_score
            }




