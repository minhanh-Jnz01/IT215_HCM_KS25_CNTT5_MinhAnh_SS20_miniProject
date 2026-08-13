from fastapi import FastAPI, status, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text

from database import engine, Base, get_db
from routers.student_routers import router as student_router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(student_router)


@app.get("/health")
def home():
    return {
        "message": "Ok",
        "status": "successfull"
    }


@app.get(
    "/database/health",
    status_code=status.HTTP_200_OK
)
def get_db_health(
    db: Session = Depends(get_db)
):
    try:
        db.execute(text("SELECT 1"))
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Ket noi database that bai"
        )
    else:
        return {
            "message": "Ket noi thanh cong!"
        }