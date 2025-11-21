from fastapi import FastAPI
from app.core.database import Base, engine
from app.routers.user_routers import router as user_router
from app.routers.auth import router as auth_router
from app.routers.health import router as health_router
from app.routers.product_routes import router as product_router

app = FastAPI(title="FoodTime API")

Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "FoodTime API rodando"}


app.include_router(user_router)
app.include_router(auth_router)
app.include_router(health_router)
app.include_router(product_router)
