from fastapi import APIRouter, UploadFile, HTTPException
from app.database import users_collection
from app.resume_parser import parse_resume
import tempfile
import shutil

router = APIRouter()


@router.post("/upload_resume")
async def upload_resume(file: UploadFile):
    """
    Accept a PDF resume, extract a basic user profile, and store it in MongoDB.
    """
    if file.content_type not in ("application/pdf", "application/octet-stream"):
        raise HTTPException(status_code=400, detail="Only PDF resumes are supported.")

    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            shutil.copyfileobj(file.file, tmp)
            tmp_path = tmp.name

        profile = parse_resume(tmp_path)

        user_doc = {
            "filename": file.filename,
            "batch": profile.get("batch"),
            "skills": profile.get("skills", []),
        }

        result = users_collection.insert_one(user_doc)

        return {
            "message": "Resume processed",
            "user_id": str(result.inserted_id),
            "profile": profile,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process resume: {e}")
