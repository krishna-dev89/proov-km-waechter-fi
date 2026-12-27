# config_loader.py
# Reads settings.cfg (simple "key = value" lines).

SETTINGS_FILE = "settings.cfg"

KNOWN_KEYS = [
    "service_interval_km",
    "warn_at_percent",
    "report_title",
    "history_file",
    "log_file",
    "mileage_unit",
]


def load_settings(path: str | None = None) -> dict[str, str]:
    """Read the settings file into a dict of strings. Unknown keys raise ValueError."""
    if path is None:
        path = SETTINGS_FILE
    settings = {}
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            if key not in KNOWN_KEYS:
                raise ValueError(f"Unknown setting '{key}' in {path}")
            settings[key] = value.strip()
    return settings


def get_int(settings: dict[str, str], key: str, fallback: int) -> int:
    """Return a setting as an int, or the fallback if missing or not a number."""
    try:
        return int(settings[key])
    except (KeyError, ValueError):
        return fallback
