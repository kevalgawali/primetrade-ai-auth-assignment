from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from contextlib import asynccontextmanager
from app.core.config import CORS_ORIGINS
from app.db.session import init_pool, close_pool
from app.db.schema import init_schema
from app.routes.auth import router as auth_router
from app.routes.tasks import router as tasks_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_pool()
    init_schema()
    print("DB pool ready & schema initialised")
    yield
    close_pool()
    print("DB pool closed")


app = FastAPI(
    title="PrimeTrade AI API",
    description="Production-ready REST API with JWT auth, role-based access, and task management.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(auth_router, prefix="/api/v1")
app.include_router(tasks_router, prefix="/api/v1")


@app.get("/", tags=["Pages"])
def home():
    return FileResponse("static/home.html")


@app.get("/login", tags=["Pages"])
def login_page():
    return FileResponse("static/login.html")


@app.get("/register", tags=["Pages"])
def register_page():
    return FileResponse("static/register.html")


@app.get("/dashboard", tags=["Pages"])
def dashboard_page():
    return FileResponse("static/dashboard.html")
