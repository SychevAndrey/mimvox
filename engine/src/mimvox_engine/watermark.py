"""Client of the watermark worker: Resemble AI's inaudible Perth mark and the ``AI_TAG`` comment on generated speech."""

from __future__ import annotations

import contextlib
import sys
from pathlib import Path

import numpy as np

from . import aio
from . import audio_util as au
from .i18n import t
from .registry import EngineError
from .workerproc import WorkerCancelled, WorkerClient, WorkerDied, WorkerError, child_env, isolated

WORKER = Path(__file__).absolute().parent / "watermark_worker.py"
MARK_TIMEOUT_S = 300.0

_CLIENT: list[WorkerClient] = []


def _client() -> WorkerClient:
    if not _CLIENT:
        # on the processor: the mark never takes room from the speech models on the graphics card
        env = child_env(CUDA_VISIBLE_DEVICES="")
        _CLIENT.append(WorkerClient("watermark", [sys.executable, *isolated(), WORKER], env, 120.0))
    return _CLIENT[0]


def needed(backend: str, converted: bool) -> bool:
    """Chatterbox marks its own speech with Perth; a voice converter's output is new audio."""
    return converted or backend != "chatterbox"


def warm() -> None:
    """Loads the marker in the background, so that the first mark of a job does not wait for it."""

    async def load() -> None:
        with contextlib.suppress(WorkerError, WorkerDied, WorkerCancelled):
            await _client().call("load", timeout=MARK_TIMEOUT_S)

    aio.spawn(load(), name="watermark-warm")


async def mark(path: str | Path) -> None:
    """Marks and tags the WAV ``path`` in place."""
    try:
        await _client().call("mark", {"path": str(path), "comment": au.AI_TAG}, timeout=MARK_TIMEOUT_S)
    except WorkerError as exc:
        if exc.reason == "watermark_missing":
            raise EngineError("not_ready", exc.message, exc.english) from exc
        raise exc.engine_error(t("watermark.failed")) from exc
    except (WorkerDied, WorkerCancelled) as exc:
        raise EngineError("internal", t("watermark.failed"), str(exc)) from exc


async def mark_clip(x: np.ndarray, sr: int, path: Path) -> np.ndarray:
    """``x`` marked, through the WAV ``path`` (removed after)."""
    await aio.run_io(au.write_wav, path, x, sr)
    try:
        await mark(path)
        return (await aio.run_io(au.read_mono, path))[0]
    finally:
        await aio.run_io(path.unlink, missing_ok=True)


async def shutdown() -> None:
    if _CLIENT:
        await _CLIENT[0].stop()
