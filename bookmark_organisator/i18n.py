# bookmark_organisator/i18n.py
"""Internationalisierung – Laden von Sprachmodulen."""

from pathlib import Path

AVAILABLE_LANGUAGES = {
    "Deutsch": "de",
    "English": "en",
    "Français": "fr",
    "Italiano": "it",
    "Español": "es",
    "Português (Brasil)": "pt_BR",
}
DEFAULT_LANGUAGE = "de"


def _read_language(code: str) -> dict:
    base = Path(__file__).parent / "locales" / f"{code}.py"
    ns = {}
    exec(compile(base.read_text(encoding="utf-8"), str(base), "exec"), ns)
    return ns["LANG"]


def load_language(code: str) -> dict:
    """Lädt das Sprachmodul aus locales/<code>.py und gibt das LANG-Dict zurück.
    Fehlende Schlüssel werden aus der Standardsprache (Deutsch) ergänzt; bei einem
    Ladefehler wird komplett auf Deutsch zurückgefallen."""
    try:
        lang = _read_language(code)
    except Exception:
        if code != DEFAULT_LANGUAGE:
            return load_language(DEFAULT_LANGUAGE)
        raise
    if code != DEFAULT_LANGUAGE:
        merged = dict(_read_language(DEFAULT_LANGUAGE))
        merged.update(lang)
        return merged
    return lang
