from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from .database import engine, get_db
from .models import job_db
from .services.firecrawl_svc import ScraperService
from .services.llm_analyzer import analyze_job_content

# Create the table in Postgres on startup
job_db.Base.metadata.create_all(bind=engine)

app = FastAPI(title="RoleRadar")
scraper = ScraperService()

@app.post("/scan")
async def scan_job(url: str, db: Session = Depends(get_db)):
    try:
        # 1. Extraction
        markdown = await scraper.get_page_markdown(url)
        
        # 2. Transformation (AI)
        structured_job = await analyze_job_content(markdown)
        
        # 3. Loading (Postgres)
        db_job = job_db.JobTable(
            title=structured_job.title,
            company=structured_job.company,
            location=structured_job.location,
            summary=structured_job.summary
        )
        db.add(db_job)
        db.commit()
        db.refresh(db_job)
        
        return {"message": "Job Radar Scan Complete", "job_id": db_job.id, "details": structured_job}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))