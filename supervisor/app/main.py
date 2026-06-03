import asyncio
import os
import logging
from pathlib import Path
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from api.routes import router as api_router
from api.websocket import router as ws_router, manager
from watcher import watch_for_changes
from progress import compute_all_progress, EXERCISE_COUNT

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
logger = logging.getLogger(__name__)

PROJECT_ROOT = os.getenv("PROJECT_ROOT", str(Path(__file__).parent.parent.parent))
TEMPLATES_DIR = Path(__file__).parent / "templates"

templates = Jinja2Templates(directory=str(TEMPLATES_DIR))


def make_workspace_change_handler(exercise_num: int):
    async def on_workspace_change() -> None:
        logger.info(f"Workspace {exercise_num} changed — recomputing all progress")
        all_exercises = compute_all_progress()
        await manager.broadcast({"type": "all_exercises", "data": all_exercises})
    return on_workspace_change


@asynccontextmanager
async def lifespan(app: FastAPI):
    tasks = []
    for n in range(1, EXERCISE_COUNT + 1):
        workspace_path = os.getenv(f"WORKSPACE_PATH_{n}", str(Path(PROJECT_ROOT) / f"workspace{n}"))
        handler = make_workspace_change_handler(n)
        task = asyncio.create_task(watch_for_changes(workspace_path, handler))
        tasks.append(task)
        logger.info(f"Supervisor watching workspace {n}: {workspace_path}")
    yield
    for task in tasks:
        task.cancel()
    for task in tasks:
        try:
            await task
        except asyncio.CancelledError:
            pass


app = FastAPI(title="Vibecoding Training Platform", lifespan=lifespan)
app.include_router(api_router, prefix="/api")
app.include_router(ws_router)


@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")
