import csv
import io
import asyncio
import json
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from sse_starlette.sse import EventSourceResponse

from data import get_contacts, get_next_hidden, remaining_count

app = FastAPI(title="Демо парсингу B2B контактів | Агрошини")
templates = Jinja2Templates(directory="templates")


def _stats(contacts: list[dict]) -> dict:
    total = len(contacts)
    avg_quality = round(sum(c["quality_score"] for c in contacts) / total) if total else 0
    sources = set()
    for c in contacts:
        for src in c["source"].split("+"):
            sources.add(src.strip())
    with_email = sum(1 for c in contacts if c.get("email"))
    return {
        "total": total,
        "avg_quality": avg_quality,
        "unique_sources": len(sources),
        "email_pct": round(with_email / total * 100) if total else 0,
    }


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    contacts = get_contacts()
    return templates.TemplateResponse(
        request,
        "index.html",
        {"contacts": contacts, "stats": _stats(contacts), "remaining": remaining_count()},
    )


@app.get("/api/parse-next")
async def parse_next():
    contact = get_next_hidden()
    if not contact:
        return JSONResponse({"done": True, "message": "Всі контакти зібрано"})

    steps = contact.pop("_parse_steps", [])

    async def stream():
        for s in steps:
            yield json.dumps({"type": "step", "text": s["step"]}) + "\n"
            await asyncio.sleep(s["delay"])
        clean = {k: v for k, v in contact.items() if not k.startswith("_")}
        clean["remaining"] = remaining_count()
        yield json.dumps({"type": "result", "contact": clean}) + "\n"

    return StreamingResponse(stream(), media_type="application/x-ndjson")


@app.get("/export.csv")
async def export_csv():
    contacts = get_contacts()
    buf = io.StringIO()
    writer = csv.DictWriter(
        buf,
        fieldnames=[
            "name", "contact_person", "position", "email", "phone",
            "website", "region", "employees_count", "source",
            "quality_score", "last_verified",
        ],
    )
    writer.writeheader()
    for c in contacts:
        writer.writerow(c)
    buf.seek(0)
    return StreamingResponse(
        iter([buf.getvalue()]),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": 'attachment; filename="agro-contacts.csv"'},
    )


@app.get("/api/contacts")
async def api_contacts():
    contacts = get_contacts()
    return JSONResponse({"count": len(contacts), "contacts": contacts})


@app.get("/health")
async def health():
    return {"status": "ok", "service": "agro-contacts-demo"}
