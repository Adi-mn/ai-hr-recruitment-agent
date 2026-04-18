import io
import re
from typing import Dict, List, Tuple

import PyPDF2
from docx import Document


class ATSScoringService:
    def __init__(self) -> None:
        self.name = "ATSScoringAgent"

    async def extract_text_from_file(self, file_content: bytes, filename: str) -> str:
        """Extract text from uploaded file (PDF, DOCX, or TXT)."""
        if filename.lower().endswith('.pdf'):
            return self._extract_pdf_text(file_content)
        elif filename.lower().endswith('.docx'):
            return self._extract_docx_text(file_content)
        elif filename.lower().endswith('.txt'):
            return self._extract_txt_text(file_content)
        else:
            raise ValueError("Unsupported file format. Only PDF, DOCX, and TXT files are supported.")

    def _extract_pdf_text(self, file_content: bytes) -> str:
        """Extract text from PDF file."""
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(file_content))
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text.strip()

    def _extract_docx_text(self, file_content: bytes) -> str:
        """Extract text from DOCX file."""
        doc = Document(io.BytesIO(file_content))
        text = ""
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        return text.strip()

    def _extract_txt_text(self, file_content: bytes) -> str:
        """Extract text from TXT file."""
        # Handle UTF-16 with BOM
        if file_content.startswith(b'\xff\xfe') or file_content.startswith(b'\xfe\xff'):
            return file_content.decode('utf-16', errors='ignore').strip()
        # Handle UTF-8
        try:
            return file_content.decode('utf-8', errors='ignore').strip()
        except:
            return file_content.decode('latin-1', errors='ignore').strip()

    async def calculate_ats_score(self, resume_text: str, job_description: str) -> Tuple[float, str, Dict[str, List[str]]]:
        """Calculate ATS score by comparing keywords between resume and job description."""
        # Extract keywords from both texts
        resume_keywords = self._extract_keywords(resume_text)
        jd_keywords = self._extract_keywords(job_description)

        # Find matches
        matched_keywords = resume_keywords.intersection(jd_keywords)
        missing_keywords = jd_keywords - resume_keywords

        # Calculate score (0-100)
        if not jd_keywords:
            score = 100.0
        else:
            score = (len(matched_keywords) / len(jd_keywords)) * 100

        # Determine decision
        decision = "PASS" if score >= 80 else "REJECT"

        # Prepare match details
        match_details = {
            "matched_keywords": sorted(list(matched_keywords)),
            "missing_keywords": sorted(list(missing_keywords)),
            "total_resume_keywords": len(resume_keywords),
            "total_jd_keywords": len(jd_keywords)
        }

        return round(score, 2), decision, match_details

    def _extract_keywords(self, text: str) -> set[str]:
        """Extract keywords from text using simple NLP techniques."""
        # Convert to lowercase
        text = text.lower()

        # Remove punctuation and split into words
        words = re.findall(r'\b\w+\b', text)

        # Filter out common stop words and short words
        stop_words = {
            'a', 'an', 'and', 'are', 'as', 'at', 'be', 'by', 'for', 'from',
            'has', 'he', 'in', 'is', 'it', 'its', 'of', 'on', 'that', 'the',
            'to', 'was', 'will', 'with'
        }

        keywords = set()
        for word in words:
            if len(word) > 1 and word not in stop_words:
                keywords.add(word)

        return keywords