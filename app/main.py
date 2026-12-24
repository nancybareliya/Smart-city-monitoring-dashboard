from fastapi.responses import FileResponse
from app.places import router as places_router


from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()
from app.database import init_db
from app.routers import reports, cities, live_data, analytics,ai,alerts

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(
    title="Smart City Monitoring API",
    description="Backend for city reports, live environment data, traffic and analytics.",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(reports.router)
app.include_router(cities.router)
app.include_router(live_data.router)
app.include_router(analytics.router)
app.include_router(places_router)
app.include_router(ai.router)
app.include_router(alerts.router)


BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

@app.get("/", include_in_schema=False)
def root():
    return FileResponse(FRONTEND_DIR / "index.html")

@app.get("/health", tags=["General"])
def health():
    return {"status": "ok"}

app.mount(
    "/static",
    StaticFiles(directory=FRONTEND_DIR),
    name="static"
)