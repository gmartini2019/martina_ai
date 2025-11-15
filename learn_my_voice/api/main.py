from fastapi import FastAPI
from api.routers import chat_router

app = FastAPI(title="Learn My Voice API")
app.include_router(chat_router.router)

@app.get("/")
def root():
    return {"message": "Welcome to Learn My Voice API 🚀"}
