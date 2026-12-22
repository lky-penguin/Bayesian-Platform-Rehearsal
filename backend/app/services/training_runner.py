import os
import queue
import threading
import time
from datetime import datetime, timedelta, timezone
from sqlalchemy import select
from app.db import SessionLocal
from app.models.model_version import ModelVersion
from app.services.constants import MODEL_STATUS_TRAINING
from app.services.model_version_service import ModelVersionService
from app.utils.runtime import get_logger, running_under_test_runner
logger = get_logger("training_runner")
DEFAULT_WORKERS = 1
MAX_WORKERS = 4
DEFAULT_STALE_MINUTES = 60
POLL_SECONDS = 1.0
REAP_INTERVAL_SECONDS = 300.0
STOP_WAIT_SECONDS = 3.0
INTERRUPTED_ERROR = "训练任务中断，未能完成"
FAILED_ERROR = "训练执行异常，请查看后台日志"
_queue: queue.Queue[int] = queue.Queue()
_pending_ids: set[int] = set()
_stop = threading.Event()
_lock = threading.Lock()
_lifecycle_lock = threading.Lock()
_reap_lock = threading.Lock()
_threads: list[threading.Thread] = []
_started = False
def is_running() -> bool:
    with _lock:
        return _started
def submit(model_id: int) -> bool:
    model_id = int(model_id)
    with _lock:
        if not _started or _stop.is_set():
            return False
        if model_id not in _pending_ids:
            _pending_ids.add(model_id)
            _queue.put_nowait(model_id)
        return True
