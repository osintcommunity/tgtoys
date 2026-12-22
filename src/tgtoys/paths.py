"""Filesystem locations (XDG compliant)."""
import os
import shutil
from pathlib import Path

APP = "tgtoys"


def _xdg(var: str, default: Path) -> Path:
    value = os.environ.get(var)
    return Path(value) if value else default


LEGACY = "tgsherlock"  # earlier name of this project; its settings are imported once


def _import_legacy(path: Path, legacy: Path) -> None:
    """First run of TG Toys: copy a TGSherlock folder so sessions, rules and data carry over."""
    if path.exists() or not legacy.is_dir():
        return
    try:
        shutil.copytree(legacy, path, symlinks=True)
        for old in path.glob("accounts/*/tgsherlock.db*"):
            old.rename(old.with_name(old.name.replace("tgsherlock.db", "tgtoys.db", 1)))
    except OSError:
        shutil.rmtree(path, ignore_errors=True)


def config_dir() -> Path:
    override = os.environ.get("TGTOYS_CONFIG_DIR")
    if override:
        path = Path(override)
    else:
        base = _xdg("XDG_CONFIG_HOME", Path.home() / ".config")
        path = base / APP
        _import_legacy(path, base / LEGACY)
    path.mkdir(parents=True, exist_ok=True)
    return path


def data_dir() -> Path:
    override = os.environ.get("TGTOYS_DATA_DIR")
    if override:
        path = Path(override)
    else:
        base = _xdg("XDG_DATA_HOME", Path.home() / ".local" / "share")
        path = base / APP
        _import_legacy(path, base / LEGACY)
    path.mkdir(parents=True, exist_ok=True)
    return path


def sessions_dir() -> Path:
    path = config_dir() / "sessions"
    path.mkdir(parents=True, exist_ok=True)
    try:
        path.chmod(0o700)
    except OSError:
        pass
    return path


def account_dir(account_id) -> Path:
    path = data_dir() / "accounts" / str(account_id)
    (path / "media").mkdir(parents=True, exist_ok=True)
    return path
