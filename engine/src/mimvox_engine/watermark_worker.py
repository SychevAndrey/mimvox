"""Watermark worker: Resemble AI's inaudible Perth mark. Standalone: imports nothing from ``mimvox_engine``.

    python -I watermark_worker.py

Ops (wire format: ``worker_kit.py``):
  load     {}                   -> {}
  mark     {"path","comment"?}  -> {"seconds"}  the WAV marked in place: same rate, length, channels and sample format
  release  {}                   -> {}
  status   {}                   -> {"loaded"}
"""

import gc
import importlib.util
import os
import sys
from pathlib import Path

HERE = Path(__file__).absolute().parent

_spec = importlib.util.spec_from_file_location("mimvox_worker_kit", HERE / "worker_kit.py")
kit = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(kit)
INP, OUT = kit.open_channels()

import numpy as np  # noqa: E402
import soundfile as sf  # noqa: E402

MIN_S = 0.1  # Perth fails on clips under about 0.03 s: a clip this short has no speech to mark
_state = {"marker": None}


def _marker():
    if _state["marker"] is None:
        try:
            import perth
        except ImportError:
            perth = None
        # perth's __init__ swallows the ImportError of its model (pkg_resources missing with setuptools 82)
        if getattr(perth, "PerthImplicitWatermarker", None) is None:
            raise kit.OpError(
                "not_ready", "the watermark package is not installed: run setup again", reason="watermark_missing"
            )
        _state["marker"] = perth.PerthImplicitWatermarker(device="cpu")
    return _state["marker"]


def _fit(y, n):
    y = np.asarray(y, dtype=np.float32).reshape(-1)
    return y[:n] if len(y) >= n else np.concatenate([y, np.zeros(n - len(y), dtype=np.float32)])


def op_mark(req):
    path = req.get("path")
    if not path or not Path(path).is_file():
        raise kit.OpError("bad_request", "mark needs the 'path' of a WAV file")
    path = Path(path)
    info = sf.info(path)
    x, sr = sf.read(path, dtype="float32", always_2d=True)
    marker = _marker()
    if len(x) >= MIN_S * sr:
        x = np.stack([_fit(marker.apply_watermark(x[:, c], sample_rate=sr), len(x)) for c in range(x.shape[1])], 1)
    part = path.with_name(f"{path.name}.wm-{os.getpid()}")
    with sf.SoundFile(part, "w", sr, x.shape[1], info.subtype, format=info.format) as out:
        if req.get("comment"):
            out.comment = str(req["comment"])
        out.write(np.clip(x, -1.0, 1.0))
    part.replace(path)
    return {"seconds": round(len(x) / sr, 3)}


def op_load(_req=None):
    _marker()
    return {}


def op_release(_req=None):
    _state["marker"] = None
    gc.collect()
    return {}


WORKER = kit.Worker(
    "watermark",
    INP,
    OUT,
    {
        "load": op_load,
        "mark": op_mark,
        "release": op_release,
        "status": lambda _r: {"loaded": _state["marker"] is not None},
    },
    idle=[(kit.IDLE_EXIT_S, "exit")] if kit.IDLE_EXIT_S > 0 else [],
)
try:
    WORKER.run()
except BaseException as exc:
    WORKER.send({"event": "fatal", "error": f"{type(exc).__name__}: {exc}"})
    sys.stderr.flush()
    os._exit(1)
sys.stderr.flush()
os._exit(0)
