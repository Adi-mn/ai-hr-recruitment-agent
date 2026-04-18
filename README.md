# AI HR Recruitment System

A production-ready FastAPI-based AI HR recruitment platform with ATS (Applicant Tracking System) scoring capabilities.

## Features

- **RESTful API**: Complete CRUD operations for candidates and jobs
- **ATS Scoring**: Intelligent resume-job matching using keyword analysis
- **Async Database**: SQLAlchemy with aiosqlite for high performance
- **File Processing**: Support for PDF, DOCX, and TXT resume files
- **Web Frontend**: Interactive HTML interface for all operations
- **Modular Architecture**: Clean separation of concerns with service layer pattern

## Tech Stack

- **Backend**: FastAPI (async Python web framework)
- **Database**: SQLite with SQLAlchemy 2.0 (async support)
- **File Processing**: PyPDF2, python-docx
- **Frontend**: HTML, CSS, JavaScript (vanilla)
- **Testing**: httpx for API testing

## Project Structure

```
├── main.py                 # FastAPI application entry point
├── requirements.txt        # Python dependencies
├── index.html             # Web frontend
├── populate_data.py       # Database population script
├── check_db.py           # Database inspection utility
├── api/                   # API endpoints
│   ├── routes.py         # API router configuration
│   ├── health.py         # Health check endpoint
│   ├── candidates.py     # Candidate CRUD endpoints
│   ├── jobs.py           # Job CRUD endpoints
│   ├── ats.py            # ATS scoring endpoint
│   └── __init__.py
├── models/                # Data models and schemas
│   ├── candidate.py      # Candidate SQLAlchemy model
│   ├── job.py            # Job SQLAlchemy model
│   ├── schemas.py        # Pydantic schemas
│   └── __init__.py
├── services/              # Business logic layer
│   ├── candidate_service.py    # Candidate operations
│   ├── job_service.py          # Job operations
│   ├── ats_service.py          # ATS scoring logic
│   └── __init__.py
├── database/              # Database layer
│   ├── base.py           # SQLAlchemy base
│   ├── session.py        # Async session management
│   ├── repositories.py   # Data access layer
│   └── __init__.py
└── agents/                # AI agents (future use)
    └── recommendation_agent.py
```

## Installation

1. **Clone or download the project**
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Start the Server

```bash
python -m uvicorn main:app --host 127.0.0.1 --port 8001
```

The API will be available at `http://127.0.0.1:8001`

### API Endpoints

- `GET /api/health/status` - Health check
- `GET /api/candidates/` - List all candidates
- `POST /api/candidates/` - Create new candidate
- `GET /api/jobs/` - List all jobs
- `POST /api/jobs/` - Create new job
- `POST /api/ats/score` - Score resume against job description

### Web Interface

Open `index.html` in your browser to access the interactive web interface.

### Populate Sample Data

```bash
python populate_data.py
```

### Check Database Contents

```bash
python check_db.py
```

## ATS Scoring

The ATS scoring feature analyzes resumes against job descriptions by:

1. Extracting text from PDF, DOCX, or TXT files
2. Identifying keywords in both resume and job description
3. Calculating match percentage (0-100%)
4. Providing PASS/REJECT decision (threshold: 80%)
5. Showing matched and missing keywords

### Example Usage

```python
# Score a resume against a job
score_result = await ats_service.calculate_ats_score(
    resume_text="Python developer with ML experience...",
    job_description="Looking for Python developer with ML skills..."
)
# Returns: {"score": 85.0, "decision": "PASS", "match_details": {...}}
```

## API Documentation

Visit `http://127.0.0.1:8001/docs` for interactive API documentation (Swagger UI).

## Development

### Adding New Features

1. **Models**: Add SQLAlchemy models in `models/`
2. **Schemas**: Add Pydantic schemas in `models/schemas.py`
3. **Services**: Implement business logic in `services/`
4. **API**: Add endpoints in `api/`
5. **Routes**: Register new routers in `api/routes.py`

### Testing

```bash
# Test health endpoint
curl -X GET "http://127.0.0.1:8001/api/health/status"

# Test candidates
curl -X GET "http://127.0.0.1:8001/api/candidates/"

# Test ATS scoring
curl -X POST "http://127.0.0.1:8001/api/ats/score" \
  -F "resume_file=@resume.txt" \
  -F "job_description=Python developer needed"
```

## Configuration

- **Database**: Configured for SQLite (`recruitment.db`)
- **Port**: Default 8001 (configurable)
- **File Types**: Supports PDF, DOCX, TXT for resumes
- **Scoring Threshold**: 80% for PASS decision

## License

This project is open source and available under the MIT License.