# bookmark_organisator/browser.py
"""Browser-Erkennung und -Laden von Lesezeichen."""

import os
import configparser
import sqlite3
import shutil
import tempfile
from datetime import datetime
import json
from pathlib import Path
from typing import List, Tuple, Optional

from .models import Bookmark
from .parsers import flatten_chromium_json


def _places_activity(places: Path) -> float:
    """Zeitpunkt der letzten Änderung von places.sqlite bzw. der WAL-Datei.

    Firefox schreibt laufend in places.sqlite-wal; das aktive Profil hat daher
    den neuesten Zeitstempel, alte Profile bleiben unverändert."""
    ts = 0.0
    for f in (places, places.with_name(places.name + "-wal")):
        try:
            ts = max(ts, f.stat().st_mtime)
        except OSError:
            pass
    return ts


def _firefox_profiles(base: Path) -> List[Tuple[str, Path, bool]]:
    """Liefert (Profilname, Pfad zu places.sqlite, aktiv?) für ein Firefox-Basisverzeichnis.

    Die Profile werden aus profiles.ini gelesen. Das aktive Profil (Abschnitt
    [Install...] bzw. Default=1) steht an erster Stelle, die übrigen folgen nach
    Änderungsdatum (neueste zuerst). Fehlt profiles.ini, wird als Fallback die
    zuletzt geänderte places.sqlite verwendet (Ordner "Profile Backups" wird ignoriert).
    """
    found: List[Tuple[str, Path, bool]] = []
    for ini in sorted(base.rglob("profiles.ini")):
        parser = configparser.RawConfigParser()
        parser.optionxform = str  # Gross-/Kleinschreibung der Schlüssel beibehalten
        try:
            parser.read(ini, encoding="utf-8")
        except (configparser.Error, OSError, UnicodeDecodeError):
            continue

        install_defaults = set()
        profiles = []
        for sec in parser.sections():
            if sec.startswith("Install"):
                d = parser.get(sec, "Default", fallback="").strip()
                if d:
                    install_defaults.add((ini.parent / d).resolve())
            elif sec.startswith("Profile"):
                path_s = parser.get(sec, "Path", fallback="").strip()
                if not path_s:
                    continue
                is_rel = parser.get(sec, "IsRelative", fallback="1").strip() != "0"
                prof = (ini.parent / path_s) if is_rel else Path(path_s)
                name = parser.get(sec, "Name", fallback=prof.name)
                flagged = parser.get(sec, "Default", fallback="0").strip() == "1"
                profiles.append((name, prof, flagged))

        # Aktives Profil: Install-Default hat Vorrang vor Default=1
        active = {p.resolve() for _, p, _ in profiles if p.resolve() in install_defaults}
        if not active:
            active = {p.resolve() for _, p, f in profiles if f}

        for name, prof, _ in profiles:
            places = prof / "places.sqlite"
            if places.is_file():
                found.append((name, places, prof.resolve() in active))

    if not found:
        candidates = [c for c in base.rglob("places.sqlite")
                      if c.is_file() and "Profile Backups" not in c.parts]
        if candidates:
            newest = max(candidates, key=lambda p: p.stat().st_mtime)
            found.append((newest.parent.name, newest, True))

    found.sort(key=lambda t: (not t[2], -_places_activity(t[1])))
    return found


def _unique_names(entries: List[Tuple[str, str, Path, bool]]) -> List[Tuple[str, Path, bool]]:
    """Macht doppelte Anzeigenamen eindeutig (Ordnername anhängen)."""
    counts: dict = {}
    for name, _dirname, _p, _a in entries:
        counts[name] = counts.get(name, 0) + 1
    out = []
    for name, dirname, path, active in entries:
        out.append((f"{name} [{dirname}]" if counts[name] > 1 else name, path, active))
    return out


def _chromium_profiles(base: Path) -> List[Tuple[str, Path, bool]]:
    """Liefert (Profilname, Pfad zur Bookmarks-Datei, aktiv?) für ein Chromium-Basisverzeichnis.

    Die Profile stammen aus "Local State" (profile.info_cache); als aktiv gilt
    profile.last_used. Ohne "Local State" werden alle */Bookmarks-Dateien gelistet und
    die zuletzt geänderte gilt als aktiv. Opera legt "Bookmarks" direkt im Basisordner ab.
    """
    entries: List[Tuple[str, str, Path, bool]] = []
    info_cache: dict = {}
    last_used = ""
    try:
        with open(base / "Local State", "r", encoding="utf-8") as f:
            profile_info = json.load(f).get("profile", {})
        info_cache = profile_info.get("info_cache", {}) or {}
        last_used = profile_info.get("last_used", "") or ""
    except (OSError, ValueError, AttributeError):
        pass

    for dirname, info in info_cache.items():
        bm = base / dirname / "Bookmarks"
        if bm.is_file():
            name = (info.get("name") if isinstance(info, dict) else "") or dirname
            entries.append((name, dirname, bm, dirname == last_used))

    direct = base / "Bookmarks"
    if direct.is_file():
        entries.append((base.name, base.name, direct, not entries))

    if not entries:
        skip = {"System Profile", "Guest Profile"}
        for bm in base.glob("*/Bookmarks"):
            if bm.is_file() and bm.parent.name not in skip:
                entries.append((bm.parent.name, bm.parent.name, bm, False))
        if entries:
            newest = max(entries, key=lambda e: e[2].stat().st_mtime)
            entries = [(n, d, p, p == newest[2]) for n, d, p, _ in entries]

    result = _unique_names(entries)
    result.sort(key=lambda t: (not t[2], -t[1].stat().st_mtime))
    return result


def _falkon_profiles(base: Path) -> List[Tuple[str, Path, bool]]:
    """Liefert (Profilname, Pfad zu bookmarks.json, aktiv?) für Falkon.

    Aktiv ist das Profil aus profiles/profiles.ini (startProfile), sonst das
    zuletzt geänderte.
    """
    start = ""
    parser = configparser.RawConfigParser()
    try:
        parser.read(base / "profiles" / "profiles.ini", encoding="utf-8")
        start = parser.get("Profiles", "startProfile", fallback="").strip()
    except (configparser.Error, OSError, UnicodeDecodeError):
        pass

    entries: List[Tuple[str, str, Path, bool]] = []
    for bm in base.glob("profiles/*/bookmarks.json"):
        if bm.is_file():
            entries.append((bm.parent.name, bm.parent.name, bm, bm.parent.name == start))
    if entries and not any(e[3] for e in entries):
        newest = max(entries, key=lambda e: e[2].stat().st_mtime)
        entries = [(n, d, p, p == newest[2]) for n, d, p, _ in entries]

    result = _unique_names(entries)
    result.sort(key=lambda t: (not t[2], -t[1].stat().st_mtime))
    return result


def detect_browsers() -> List[Tuple[str, str, Path]]:
    """Erkennt installierte Browser und gibt eine Liste zurück:
    (Anzeigename, Typ, Pfad zur Lesezeichen-Datei)."""
    home = Path.home()
    found: List[Tuple[str, str, Path]] = []

    # Firefox-basierte Browser.
    # Ab Firefox 147 liegt das Profil unter ~/.config/mozilla/firefox (XDG);
    # ~/.mozilla/firefox kann dann noch ein altes, veraltetes Profil enthalten.
    xdg_config = Path(os.environ.get("XDG_CONFIG_HOME") or (home / ".config"))
    firefox_bases = [
        ("Firefox",               xdg_config / "mozilla/firefox"),
        ("Firefox",               home / ".mozilla/firefox"),
        ("Firefox (Flatpak)",     home / ".var/app/org.mozilla.firefox/config/mozilla/firefox"),
        ("Firefox (Flatpak)",     home / ".var/app/org.mozilla.firefox/.mozilla/firefox"),
        ("Firefox (Snap)",        home / "snap/firefox/common/.config/mozilla/firefox"),
        ("Firefox (Snap)",        home / "snap/firefox/common/.mozilla/firefox"),
        ("LibreWolf",             home / ".librewolf"),
        ("LibreWolf (Flatpak)",   home / ".var/app/io.gitlab.librewolf-community/.librewolf"),
        ("Zen Browser",           home / ".zen"),
        ("Zen Browser (Flatpak)", home / ".var/app/app.zen_browser.zen/.zen"),
        ("Tor Browser",           home / ".local/share/torbrowser"),
        ("Tor Browser",           home / "tor-browser"),
        ("Tor Browser",           home / ".tor-browser"),
        ("Tor Browser (Flatpak)", home / ".var/app/com.github.micahflee.torbrowser_launcher/data/torbrowser"),
    ]
    # Alle Profile aller Basisverzeichnisse pro Anzeigename sammeln. Es wird NICHT
    # geraten, welcher Pfad "der richtige" ist: sortiert wird nach tatsächlicher
    # Aktivität (letzte Änderung von places.sqlite/-wal), das neueste Profil steht oben.
    groups: dict = {}
    for label, base in firefox_bases:
        if not base.exists():
            continue
        for name, places, active in _firefox_profiles(base):
            groups.setdefault(label, []).append((name, places, active, base))

    for label, items in groups.items():
        seen_paths, uniq = set(), []
        for it in items:
            key = it[1].resolve()
            if key not in seen_paths:
                seen_paths.add(key)
                uniq.append(it)
        uniq.sort(key=lambda it: (-_places_activity(it[1]), not it[2]))
        for name, places, _active, base in uniq:
            if len(uniq) == 1:
                shown = label
            else:
                when = datetime.fromtimestamp(_places_activity(places)).strftime("%d.%m.%Y %H:%M")
                where = str(base).replace(str(home), "~", 1)
                shown = f"{label} – {name} [{where}, {when}]"
            found.append((shown, "firefox", places))

    # Chromium-basierte Browser
    chromium_bases = [
        ("Google Chrome",            home / ".config/google-chrome"),
        ("Chromium",                 home / ".config/chromium"),
        ("Brave",                    home / ".config/BraveSoftware/Brave-Browser"),
        ("Microsoft Edge",           home / ".config/microsoft-edge"),
        ("Vivaldi",                  home / ".config/vivaldi"),
        ("Opera",                    home / ".config/opera"),
        ("Opera GX",                 home / ".config/opera-gx"),
        ("Google Chrome (Flatpak)",  home / ".var/app/com.google.Chrome/config/google-chrome"),
        ("Chromium (Flatpak)",       home / ".var/app/org.chromium.Chromium/config/chromium"),
        ("Brave (Flatpak)",          home / ".var/app/com.brave.Browser/config/BraveSoftware/Brave-Browser"),
        ("Microsoft Edge (Flatpak)", home / ".var/app/com.microsoft.Edge/config/microsoft-edge"),
        ("Vivaldi (Flatpak)",        home / ".var/app/com.vivaldi.Vivaldi/config/vivaldi"),
    ]
    for label, base in chromium_bases:
        if not base.exists():
            continue
        profiles = _chromium_profiles(base)
        for name, bm, _active in profiles:
            shown = label if len(profiles) == 1 else f"{label} – {name}"
            found.append((shown, "chromium", bm))

    # Falkon
    falkon_bases = [
        ("Falkon",           home / ".config/falkon"),
        ("Falkon (Flatpak)", home / ".var/app/org.kde.falkon/config/falkon"),
    ]
    for label, base in falkon_bases:
        if not base.exists():
            continue
        profiles = _falkon_profiles(base)
        for name, bm, _active in profiles:
            shown = label if len(profiles) == 1 else f"{label} – {name}"
            found.append((shown, "chromium", bm))

    # Duplikate entfernen
    seen, unique = set(), []
    for label, kind, src in found:
        key = str(src.resolve())
        if key not in seen:
            seen.add(key)
            unique.append((label, kind, src))
    return unique


def load_firefox_bookmarks(places_path: Path) -> List[Bookmark]:
    """Lädt Firefox-Lesezeichen aus einer places.sqlite-Datei."""
    from .i18n import load_language
    tr = load_language("de")  # Fallback; wird später durch GUI-Übersetzung ersetzt

    # places.sqlite und die zugehörige WAL-Datei in ein Temp-Verzeichnis kopieren:
    # Firefox schreibt Änderungen zuerst in places.sqlite-wal; ohne diese Datei
    # fehlen die neuesten Lesezeichen.
    tmpdir = Path(tempfile.mkdtemp(prefix="places_cmp_"))
    tmp = tmpdir / "places.sqlite"
    shutil.copy2(places_path, tmp)
    wal = places_path.with_name(places_path.name + "-wal")
    if wal.is_file():
        shutil.copy2(wal, tmpdir / "places.sqlite-wal")

    conn = sqlite3.connect(tmp)
    cur = conn.cursor()

    roots = {
        2: tr.get("ff_menu", "Bookmarks Menu"),
        3: tr.get("ff_toolbar", "Bookmarks Toolbar"),
        5: tr.get("ff_unsorted", "Unsorted Bookmarks"),
        6: tr.get("ff_mobile", "Mobile Bookmarks"),
    }
    result: List[Bookmark] = []

    def walk(parent_id: int, parts: List[str]) -> None:
        # Links und Ordner in EINER Abfrage nach Position lesen, damit die
        # gespeicherte Reihenfolge (gemischt) erhalten bleibt.
        cur.execute(
            "SELECT b.id, b.type, b.title, p.url FROM moz_bookmarks b "
            "LEFT JOIN moz_places p ON b.fk = p.id "
            "WHERE b.type IN (1, 2) AND b.parent=? ORDER BY b.position",
            (parent_id,))
        for bid, btype, title, url in cur.fetchall():
            if btype == 2:
                walk(bid, parts + [title or tr.get("ff_no_name", "(no name)")])
            elif url and not url.startswith("place:"):
                result.append(Bookmark(
                    title=title or url,
                    url=url,
                    path=" / ".join(p for p in parts if p),
                ))

    try:
        for rid, rname in roots.items():
            walk(rid, [rname])
    finally:
        conn.close()
        shutil.rmtree(tmpdir, ignore_errors=True)
    return result


def load_chromium_bookmarks(bookmarks_path: Path) -> List[Bookmark]:
    """Lädt Chromium-basierte Lesezeichen aus einer JSON-Datei."""
    with open(bookmarks_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return flatten_chromium_json(data)


def load_browser_bookmarks(kind: str, src: Path) -> List[Bookmark]:
    """Lädt Lesezeichen aus einem Browser (Firefox oder Chromium)."""
    if kind == "firefox":
        return load_firefox_bookmarks(src)
    return load_chromium_bookmarks(src)