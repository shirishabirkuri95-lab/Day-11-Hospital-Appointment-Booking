# Day 11 - Hospital Appointment Booking System

## Task 1 - AsyncIO Concurrent Downloader (async_downloader.py)
- Uses asyncio + aiohttp to fetch API resources concurrently (non-blocking)
- Downloads multiple appointment/doctor data files at the same time with asyncio.gather()
- Security: No secrets in code, API_BASE from env variable, path-traversal check with basename, timeout 10s, error handling
- Timing measured to show concurrent speed benefit

## Task 2 - SQLAlchemy ORM Integration (orm_app.py)
- Flask + Flask-SQLAlchemy ORM with SQLite database
- Models: Doctor, Patient, Appointment with relationships (One-to-Many)
- Database migration via db.create_all()
- Endpoints: POST /doctors, POST /appointments, GET /appointments
- Validation: 400 for missing fields, 409 for duplicate slot booking
- Settings outside code via DATABASE_URL env variable

## How to Run
pip install -r requirements.txt
python async_downloader.py
python orm_app.py

## Tests
python -m pytest test_orm.py -v
