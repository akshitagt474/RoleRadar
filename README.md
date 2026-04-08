# RoleRadar | AI-Powered Job Intelligence Agent

**RoleRadar** is an end-to-end, asynchronous ETL (Extract, Transform, Load) pipeline that automates the transition from unstructured web data to structured job intelligence. By leveraging Large Language Models (LLMs) and semantic web scraping, it eliminates the fragility of traditional CSS-based scrapers.



## Key Features
* **Layout-Agnostic Extraction**: Uses **Firecrawl** to normalize complex career portals into high-signal Markdown, bypassing the need for brittle CSS selectors or XPath.
* **Semantic Intelligence**: Integrated **Llama-3.3-70B** via **Groq** for near-instant entity extraction, summarization, and data structuring.
* **Production-Ready Backend**: Built with **FastAPI** utilizing asynchronous Python for non-blocking I/O operations.
* **Persistent Storage**: Relational data persistence using **PostgreSQL** with **SQLAlchemy ORM** for efficient data management.
* **Data Integrity**: Implemented strict schema validation via **Pydantic** and idempotency logic to prevent duplicate entries.

## Tech Stack
* **Language**: Python 3.10+
* **Framework**: FastAPI
* **Database**: PostgreSQL
* **AI/Inference**: Groq (Llama-3.3-70B-Versatile)
* **Scraping**: Firecrawl SDK
* **Validation**: Pydantic v2

## Architecture
1.  **Ingestion**: Receives a job posting URL via a RESTful `POST` endpoint.
2.  **Normalization**: **Firecrawl** extracts core page content, stripping away navigation bars, footers, and tracking scripts.
3.  **Inference**: The **Llama-3.3-70B** model parses the Markdown, identifying the **Title**, **Company**, **Location**, and a semantic **Summary**.
4.  **Persistence**: The validated JSON object is committed to a **PostgreSQL** instance via SQLAlchemy.

## Setup & Installation

### 1. Configure Environment
Create a `.env` file in the root directory:
```env
FIRECRAWL_API_KEY=your_firecrawl_key
GROQ_API_KEY=your_groq_key
DATABASE_URL=postgresql://user:password@localhost:5432/roleradar
```
### 2. Install Dependencies
```bash
pip install -r requirements.txt
```
### 3. Launch the agent
```bash
uvicorn app.main:app --reload
```

View the interactive API docs at `http://127.0.0.1:8000/docs`.

