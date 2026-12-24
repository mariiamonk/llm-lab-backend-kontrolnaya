from fastapi import APIRouter
from app.models import LossRecord
from app.database import get_clickhouse_client

from app.models import GpuEnergyRecord

router = APIRouter(prefix="/training", tags=["Журнал функций потерь (ClickHouse)"])

@router.post("/loss", summary="Сохранить значение функции потерь")
async def log_loss(record: LossRecord):
    """Запись одного шага обучения."""
    client = get_clickhouse_client()
    client.insert(
        "training_loss",
        [[record.experiment_id, record.step, record.loss]],
        column_names=["experiment_id", "step", "loss"],
    )
    return {"status": "logged"}


@router.get("/experiments/{experiment_id}/loss", summary="Получить результаты эксперимента")
async def get_loss_curve(experiment_id):
    """Loss-кривая для эксперимента."""
    client = get_clickhouse_client()
    result = client.query(
        "SELECT step, loss FROM training_loss "
        "WHERE experiment_id = %(id)s ORDER BY step",
        parameters={"id": experiment_id},
    )
    return [{"step": row[0], "loss": row[1]} for row in result.result_rows]

@router.get("/experiments", summary="Получить идентификаторы экспериментов")
async def get_experiment_ids():
    """Различные идентификаторы экспериментов."""
    client = get_clickhouse_client()
    result = client.query(
        "SELECT DISTINCT experiment_id FROM training_loss",
    )
    return [{"experiment_id": row[0]} for row in result.result_rows]

#Задание 1
@router.get("/experiments/{experiment_id}/average-loss", summary="Получить среднее значение функции потерь эксперемента")
async def get_average_loss(experiment_id: str):
    """Среднее значение функции потерь."""
    client = get_clickhouse_client()
    result = client.query(
        "SELECT avgOrNull(loss) FROM training_loss WHERE experiment_id = %(id)s",
        parameters={"id": experiment_id},
    )
    return {"average_loss": result.result_rows[0][0]}

#Задание 3
@router.post("/gpu-energy", summary="Сохранить потребление энергии GPU")
async def log_gpu_energy(record: GpuEnergyRecord):
    """Запись потребления энергии GPU за час."""
    client = get_clickhouse_client()
    client.insert("gpu_avenergy_perhour",[[record.experiment_id, record.gpu_id, record.hour, record.energy]], column_names=["experiment_id", "gpu_id", "hour", "energy"])
    return {"status": "logged"}

@router.get("/gpu-energy", summary="Получить потребление энергии GPU")
async def get_gpu_energy():
    """Получение всех записей потребления энергии."""
    client = get_clickhouse_client()
    result = client.query( "SELECT experiment_id, gpu_id, hour, energy FROM gpu_avenergy_perhour")
    return [{"experiment_id": row[0],"gpu_id": row[1],"hour": row[2],"energy": row[3]}for row in result.result_rows]