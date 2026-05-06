# B2B Contact Parser — Agro Sector

Automated B2B lead scraping tool. Collects contacts from LinkedIn, YouControl, official websites with quality scoring.

## Live Demo
🔗 **https://agro-contacts.demo.autopilot-smm.info**

Click **"Спарсити ще контакт"** to see the parser work in real time.

## Features
- 12 pre-loaded contacts with full details (name, position, email, phone, company size)
- **Live parsing** — click button to scrape a new contact with step-by-step log
- Quality scoring (email verification, phone verification, data freshness)
- Interactive charts: quality distribution (donut), contacts by region (bar)
- CSV export
- JSON API

## Tech Stack
- Python, FastAPI, Jinja2
- Tailwind CSS + DaisyUI
- ApexCharts, Anime.js (counter animations)
- Tabler Icons, AOS scroll animations

## Run locally
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload --port 8000
```

Built by **DevRoy** — AI Dev Team
