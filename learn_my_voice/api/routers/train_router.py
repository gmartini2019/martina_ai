from fastapi import APIRouter, BackgroundTasks
from api.services.train_service import TrainService

router = APIRouter(prefix="/train", tags=["training"])
trainer = TrainService()

@router.post("/")
def start_training(background_tasks: BackgroundTasks):
    background_tasks.add_task(trainer.run_training)
    return {"status": "Training started in background 🚀"}

@router.get("/status")
def get_status():
    return trainer.get_status()
