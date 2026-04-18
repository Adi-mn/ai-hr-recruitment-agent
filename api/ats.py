from fastapi import APIRouter, File, Form, HTTPException, UploadFile, status

from services.ats_service import ATSScoringService

router = APIRouter(tags=["ats"])


@router.post("/score", status_code=status.HTTP_200_OK)
async def ats_score(
    resume_file: UploadFile = File(...),
    job_description: str = Form(...),
) -> dict:
    """
    Calculate ATS score by comparing resume file with job description.

    - **resume_file**: PDF or DOCX file containing the candidate's resume
    - **job_description**: Text description of the job requirements
    """
    if not resume_file.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Resume file is required"
        )

    # Validate file type
    allowed_extensions = ['.pdf', '.docx', '.txt']
    if not any(resume_file.filename.lower().endswith(ext) for ext in allowed_extensions):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF, DOCX, and TXT files are supported"
        )

    if not job_description.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Job description cannot be empty"
        )

    try:
        # Read file content
        file_content = await resume_file.read()

        # Initialize service
        ats_service = ATSScoringService()

        # Extract text from resume
        resume_text = await ats_service.extract_text_from_file(file_content, resume_file.filename)

        if not resume_text.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Could not extract text from resume file"
            )

        # Calculate ATS score
        score, decision, match_details = await ats_service.calculate_ats_score(resume_text, job_description)

        return {
            "score": score,
            "decision": decision,
            "match_details": match_details,
            "resume_text_length": len(resume_text),
            "job_description_length": len(job_description)
        }

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing request: {str(e)}"
        )