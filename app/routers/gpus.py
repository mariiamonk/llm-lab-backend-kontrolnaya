"""
Характеристики GPU
"""

from fastapi import APIRouter, HTTPException

from app.models import GPU
from app.database import get_arango_db

router = APIRouter(prefix="/gpus", tags=["Описание GPU (ArangoDB"])


@router.post("", summary="Добавить описание GPU")
def create_gpu(record: GPU):
    db = get_arango_db()
    db.collection("gpus").insert({
        "_key": record.gpu_id,
        "manufacturer": record.manufacturer,
        "model": record.model,
        "memory_gb": record.memory_gb
    })
    return {"status": "created"}


@router.get("/", summary="Получить список GPU")
def get_gpus():
    """Получение всех видеокарт."""
    db = get_arango_db()
    result = db.aql.execute("FOR gpu IN gpus RETURN gpu")
    return list(result)
