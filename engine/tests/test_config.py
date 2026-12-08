import sys
import types

from mimvox_engine import config, worker_kit

AMD = {"device": {"backend": "cuda", "vendor": "amd"}}
NVIDIA = {"device": {"backend": "cuda", "vendor": "nvidia"}}
AMD_ON_CPU = {"device": {"backend": "cpu", "vendor": "amd"}}


def test_an_amd_gpu_skips_miopen_timing():
    environ = {}
    config.skip_miopen_timing(AMD, environ)
    assert environ == {"MIOPEN_FIND_MODE": "FAST"}


def test_a_find_mode_already_set_is_kept():
    environ = {"MIOPEN_FIND_MODE": "NORMAL"}
    config.skip_miopen_timing(AMD, environ)
    assert environ == {"MIOPEN_FIND_MODE": "NORMAL"}


def test_other_devices_leave_the_environment_alone():
    for runtime in (NVIDIA, AMD_ON_CPU, {}):
        environ = {}
        config.skip_miopen_timing(runtime, environ)
        assert environ == {}


def _fake_torch(hip: str | None, enabled: bool = True) -> types.SimpleNamespace:
    return types.SimpleNamespace(
        version=types.SimpleNamespace(hip=hip),
        backends=types.SimpleNamespace(cudnn=types.SimpleNamespace(enabled=enabled)),
    )


def test_windows_rocm_disables_miopen(monkeypatch):
    fake_torch = _fake_torch(hip="7.15", enabled=True)
    monkeypatch.setattr(sys, "platform", "win32")
    monkeypatch.setitem(sys.modules, "torch", fake_torch)
    worker_kit.disable_windows_miopen()
    assert fake_torch.backends.cudnn.enabled is False


def test_linux_rocm_keeps_miopen(monkeypatch):
    fake_torch = _fake_torch(hip="7.15", enabled=True)
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.setitem(sys.modules, "torch", fake_torch)
    worker_kit.disable_windows_miopen()
    assert fake_torch.backends.cudnn.enabled is True


def test_windows_nvidia_keeps_miopen(monkeypatch):
    fake_torch = _fake_torch(hip=None, enabled=True)
    monkeypatch.setattr(sys, "platform", "win32")
    monkeypatch.setitem(sys.modules, "torch", fake_torch)
    worker_kit.disable_windows_miopen()
    assert fake_torch.backends.cudnn.enabled is True
