from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import text


from app.core.config import settings
from app.core.database import get_db, engine
from app.api.v1.router import api_router
app = FastAPI(
    title = settings.APP_ENV,
    version = '1.0.0',
    description = 'Personal Life Management Platform'
)


app.include_router(api_router, prefix="/api/v1")
@app.get('/')
def root():
    return {'message' : 'Hello World', 'status' : 'running'}

@app.get('/health')
def health():
    return {'application' : settings.APP_NAME,
            'status' : 'health status'}

@app.get('/health/db')
def database_health(db : Session = Depends(get_db)):
    try:
        db.execute(text('Select 1'))

        return {
            'database' : 'PostgreSQL',
            'status' : 'Healthy'
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail = 'Database Connection Failed'
        )
