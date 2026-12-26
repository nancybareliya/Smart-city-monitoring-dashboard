# Smart City Monitoring and Analytics Dashboard

A full-stack academic project with a FastAPI backend, SQLite database, and responsive HTML/CSS/JavaScript dashboard.

## Features
- Citizen issue reporting with create, read, update, delete and status management.
- City list and city registration APIs.
- Analytics summary with report counts by status and category.
- Live weather and air-quality data using Open-Meteo.
- Live traffic data using TomTom (requires a free/developer API key).
- Interactive dashboard served by FastAPI.
- Swagger API documentation at `/docs`.

## Requirements
- Python 3.10+
- Internet connection for live external data

## Run on Windows (PowerShell)
Open this project folder in VS Code, then run:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python -m uvicorn app.main:app --reload
```

Open:
- Dashboard: http://127.0.0.1:8000
- Swagger: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/health

If PowerShell blocks activation, you can run `venv\Scripts\activate.bat` in Command Prompt, or continue using `python -m pip` and `venv\Scripts\python.exe`.

## Enable traffic API
1. Create a TomTom developer account and obtain an API key.
2. Open `.env` and set `TOMTOM_API_KEY=your_actual_key`.
3. Restart Uvicorn.
Do not commit `.env` or share your API key publicly.

## Default live-data location
The dashboard currently uses Gwalior coordinates (26.2183, 78.1828). Update `DEFAULT` in `frontend/app.js` to change the displayed location.

## API endpoints
- `GET /`, `GET /health`
- `POST /api/reports`, `GET /api/reports`, `GET /api/reports/{id}`
- `PUT /api/reports/{id}`, `PATCH /api/reports/{id}`, `DELETE /api/reports/{id}`
- `GET /api/cities`, `POST /api/cities`
- `GET /api/analytics/summary`
- `GET /api/live/weather`, `GET /api/live/air-quality`, `GET /api/live/traffic`

## Notes
- Weather and air-quality endpoints call Open-Meteo at request time.
- Traffic endpoint returns HTTP 503 until a TomTom API key is configured.
- Live data requires internet access and can be temporarily unavailable if the provider is down.
- This is an educational starter project. Before public deployment, add authentication, authorization, rate limiting, stricter CORS, logging, and production hosting configuration.
## 🌐 Live Demo

- **Dashboard:** https://smart-city-monitoring-dashboard.onrender.com
- **API Documentation (Swagger):** https://smart-city-monitoring-dashboard.onrender.com/docs
- **Health Check:** https://smart-city-monitoring-dashboard.onrender.com/health
