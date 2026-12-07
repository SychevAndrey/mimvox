from __future__ import annotations

import math
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import resample_poly

OUT_SR = 44100
AI_TAG = "AI-generated with Mimvox"


def resample(x: np.ndarray, sr_from: int, sr_to: int = OUT_SR) -> np.ndarray:
    if sr_from == sr_to:
        return x
    g = math.gcd(int(sr_from), int(sr_to))
    return resample_poly(x, sr_to // g, sr_from // g).astype(np.float32, copy=False)


def int16_to_float(x: np.ndarray) -> np.ndarray:
    return (np.asarray(x, dtype=np.float32).reshape(-1)) / 32768.0


def read_mono(path: str | Path) -> tuple[np.ndarray, int]:
    data, sr = sf.read(path, dtype="float32", always_2d=True)
    return data.mean(axis=1) if data.shape[1] > 1 else data[:, 0], sr


def silence(ms: float, sr: int = OUT_SR) -> np.ndarray:
    return np.zeros(int(sr * ms / 1000.0), dtype=np.float32)


def concat(parts: list[np.ndarray], gap_ms: float = 0.0, sr: int = OUT_SR) -> np.ndarray:
    if not parts:
        return np.zeros(0, dtype=np.float32)
    if gap_ms <= 0:
        return np.concatenate(parts)
    gap = silence(gap_ms, sr)
    out: list[np.ndarray] = []
    for i, p in enumerate(parts):
        if i:
            out.append(gap)
        out.append(p)
    return np.concatenate(out)


def write_wav(path: str | Path, data: np.ndarray, sr: int = OUT_SR, ai_generated: bool = False) -> None:
    """``ai_generated``: the file carries ``AI_TAG`` as its comment."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    frames = data.T if data.ndim == 2 else data
    channels = 1 if frames.ndim == 1 else frames.shape[1]
    with sf.SoundFile(path, "w", sr, channels, "PCM_16", format="WAV") as out:
        if ai_generated:
            out.comment = AI_TAG
        out.write(np.clip(frames, -1.0, 1.0))


def duration_s(data: np.ndarray, sr: int = OUT_SR) -> float:
    return round(data.shape[-1] / float(sr), 3)
