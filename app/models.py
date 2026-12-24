from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Dict, Any
from datetime import datetime


class LossRecord(BaseModel):
    """Контракт для записи одного шага обучения."""
    experiment_id: str = Field(..., description="ID эксперимента")
    step: int = Field(..., ge=0, description="Номер шага")
    loss: float = Field(..., ge=0, description="Значение loss")

class Experiment(BaseModel):
    """Конфигурация эксперимента (для ArangoDB).
    
    Гибкая схема: hyperparameters — вложенный JSON, структура зависит от типа эксперимента.
    """
    name: str = Field(..., examples=["Llama-2 Zero-shot v1"])
    researcher: str = Field(..., examples=["ivanov@uni.ru"])
    model: str = Field(..., examples=["meta-llama/Llama-2-7b"])
    hyperparameters: Optional[Dict[str, Any]] = Field(
        None,
        description="Гиперпараметры эксперимента (структура зависит от типа)",
        examples=[{"learning_rate": 0.0001, "epochs": 3, "batch_size": 16}],
    )

#Задание 3
class GpuEnergyRecord(BaseModel):
    experiment_id: str
    gpu_id: str
    hour: datetime
    energy: float

#Задание 5
class GPU(BaseModel):
    gpu_id: str
    manufacturer: str
    model: str
    memory_gb: int