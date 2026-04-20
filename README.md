# Job Scraper

A web app that finds job postings by company name and links you directly to the company's application page.

## Setup

```bash
pip install -r requirements.txt
playwright install chromium
cp .env.example .env
# Edit .env with your Google Custom Search API key (optional — ATS scrapers work without it)
```

## Run

```bash
cd job-scraper
uvicorn app.main:app --reload --port 8000
```

Open http://localhost:8000

## How It Works

1. Enter a company name
2. The app discovers the company's career page and ATS provider
3. Scrapes jobs from Greenhouse, Lever, Ashby, Workday, and Google search in parallel
4. Falls back to generic page scraping if few results found
5. Click "Apply" to open the job on the company's site
6. Click "Mark Applied" to hide it from future searches
