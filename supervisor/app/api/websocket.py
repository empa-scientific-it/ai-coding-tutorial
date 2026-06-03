import json
import logging
from typing import Any, Dict, List

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from progress import compute_all_progress

logger = logging.getLogger(__name__)

router = APIRouter(tags=["websocket"])


class ConnectionManager:
    def __init__(self):
        self._active: List[WebSocket] = []

    async def connect(self, ws: WebSocket) -> None:
        await ws.accept()
        self._active.append(ws)
        logger.info(f"WebSocket client connected. Total: {len(self._active)}")

    def disconnect(self, ws: WebSocket) -> None:
        if ws in self._active:
            self._active.remove(ws)
        logger.info(f"WebSocket client disconnected. Total: {len(self._active)}")

    async def broadcast(self, data: Dict[str, Any]) -> None:
        message = json.dumps(data)
        stale = []
        for ws in list(self._active):
            try:
                await ws.send_text(message)
            except Exception:
                stale.append(ws)
        for ws in stale:
            self.disconnect(ws)


manager = ConnectionManager()


@router.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await manager.connect(ws)
    try:
        # Send full exercise list immediately on connect
        all_exercises = compute_all_progress()
        await ws.send_text(json.dumps({"type": "all_exercises", "data": all_exercises}))

        # Keep the connection alive; client may send pings
        while True:
            await ws.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(ws)
    except Exception as exc:
        logger.error(f"WebSocket error: {exc}")
        manager.disconnect(ws)
