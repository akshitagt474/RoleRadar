RoleRadar
RoleRadar is an end-to-end, asynchronous AI agent designed to transform the chaotic process of job searching into a structured data pipeline. It leverages Large Language Models (LLMs) and semantic web scraping to extract intelligence from any career portal without the need for brittle, site-specific code.

The Problem
Traditional web scrapers rely on CSS selectors and XPath, which break the moment a company updates its website UI. RoleRadar solves this by using a "Layout-Agnostic" approach—converting raw HTML into Markdown and using LLM-based semantic analysis to extract data points.

Technical Stack
Backend: FastAPI (Python)

Database: PostgreSQL + SQLAlchemy (ORM)

Extraction: Firecrawl (Semantic Scraper)

Intelligence: Llama-3.3-70B via Groq (Inference Engine)

Validation: Pydantic

Architecture
The system follows a classic ETL (Extract, Transform, Load) pattern:

Extract: A URL is received via a REST API. Firecrawl bypasses bot-detection and normalizes the page into clean Markdown.

Transform: The Markdown is sent to Llama-3.3-70B with a strict system prompt. The model extracts the job title, company, location, and a concise summary.

Load: The structured JSON is validated by Pydantic and persisted into a PostgreSQL database for long-term storage and analysis.

Setup & Installation
1. Clone the repository
Bash

git clone https://github.com/yourusername/role-radar.git
cd role-radar
2. Configure Environment Variables
Create a .env file in the root directory:

Code snippet

FIRECRAWL_API_KEY=your_key_here
GROQ_API_KEY=your_key_here
DATABASE_URL=postgresql://user:password@localhost:5432/roleradar
3. Run with Uvicorn
Bash

uvicorn app.main:app --reload
Access the interactive documentation at http://127.0.0.1:8000/docs.
