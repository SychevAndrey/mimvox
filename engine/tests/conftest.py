import types
from pathlib import Path

import pytest
from mimvox_engine import textimport, watermark


@pytest.fixture(autouse=True)
def marked(monkeypatch):
    """No test starts the watermark worker; the paths it would have marked."""
    paths = []

    async def mark(path):
        paths.append(Path(path))

    monkeypatch.setattr(watermark, "mark", mark)
    monkeypatch.setattr(watermark, "warm", lambda: None)
    return paths


@pytest.fixture
def ctx(tmp_path):
    return types.SimpleNamespace(data_dir=str(tmp_path / "data"), runtime={})


@pytest.fixture
def import_book(ctx):
    def run(path, **params):
        return textimport.text_import(ctx, {"path": str(path), **params})

    return run
