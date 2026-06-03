import asyncio
import threading
import logging
from pathlib import Path

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

logger = logging.getLogger(__name__)


async def watch_for_changes(workspace_path: str, callback) -> None:
    """Watch workspace_path for file changes and call callback on change."""
    path = Path(workspace_path)
    path.mkdir(parents=True, exist_ok=True)

    changed = threading.Event()

    class WorkspaceHandler(FileSystemEventHandler):
        def on_any_event(self, event):
            if not event.is_directory:
                changed.set()

    handler = WorkspaceHandler()
    observer = Observer()
    observer.schedule(handler, str(path), recursive=True)
    observer.daemon = True
    observer.start()
    logger.info(f"Watchdog started on: {path}")

    try:
        while True:
            await asyncio.sleep(0.5)
            if changed.is_set():
                changed.clear()
                # Debounce: wait briefly for additional rapid saves
                await asyncio.sleep(0.4)
                if not changed.is_set():
                    try:
                        await callback()
                    except Exception as exc:
                        logger.error(f"Error in workspace change callback: {exc}")
    except asyncio.CancelledError:
        observer.stop()
        observer.join()
        raise
