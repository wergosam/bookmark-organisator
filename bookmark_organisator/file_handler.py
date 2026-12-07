# bookmark_organisator/file_handler.py
"""Laden und Speichern von Lesezeichen-Dateien und Sitzungen."""

import csv
import json
import html
import secrets
import string
import time
import plistlib
import configparser
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any, Tuple

from .models import Bookmark, Folder
from .parsers import (
    parse_bookmark_html,
    flatten_chromium_json,
    parse_firefox_json,
    parse_opera_adr,
    parse_safari_plist,
    parse_ie_url
)
from .i18n import load_language, AVAILABLE_LANGUAGES


# ── Lesezeichen laden / speichern (bisher) ──────────────────────────────────

def load_bookmarks_from_file(path: Path) -> List[Bookmark]:
    """Lädt Lesezeichen aus einer Datei (JSON, HTML, CSV, Opera ADR, Safari plist, IE url)."""
    tr = load_language("de")

    suffix = path.suffix.lower()
    if suffix == ".json":
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict) and "children" in data and "type" in data:
            return parse_firefox_json(data)
        if isinstance(data, dict) and "roots" in data:
            return flatten_chromium_json(data)
        if isinstance(data, list):
            return [Bookmark.from_dict(item) for item in data]
        raise ValueError(tr.get("err_json", "Invalid JSON format"))
    elif suffix == ".html":
        return parse_bookmark_html(path)
    elif suffix == ".csv":
        with open(path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            return [Bookmark.from_dict(row) for row in reader]
    elif suffix == ".adr":
        return parse_opera_adr(path)
    elif suffix == ".plist":
        return parse_safari_plist(path)
    elif suffix == ".url":
        return parse_ie_url(path)
    else:
        raise ValueError(tr.get("err_format", "Unsupported format"))


# ── Firefox-Backup-Format (JSON) ────────────────────────────────────────────
# Firefox liest über „Lesezeichen verwalten → Importieren und Sichern →
# Wiederherstellen → Datei auswählen…“ nur sein eigenes Backup-Format
# (verschachtelte Container mit guid/typeCode/root). Eine flache Liste
# {title, url, path} wird dort nicht verarbeitet.

_FF_ROOTS = [
    # (guid, title, root-Attribut, Übersetzungsschlüssel, id)
    ("menu________", "menu",    "bookmarksMenuFolder",    ("ff_menu", "cr_menu"),       2),
    ("toolbar_____", "toolbar", "toolbarFolder",          ("ff_toolbar", "cr_toolbar"), 3),
    ("unfiled_____", "unfiled", "unfiledBookmarksFolder", ("ff_unsorted", "cr_other"),  5),
    ("mobile______", "mobile",  "mobileFolder",           ("ff_mobile", "cr_mobile"),   6),
]
_FF_UNFILED_IDX = 2
_GUID_CHARS = string.ascii_letters + string.digits + "-_"


def _ff_root_lookup() -> Dict[str, int]:
    """Ordnet Namen der obersten Ebene (DE/EN, Firefox/Chromium) einem Firefox-Wurzelordner zu."""
    lookup: Dict[str, int] = {}
    for idx, (_g, raw, _r, keys, _i) in enumerate(_FF_ROOTS):
        lookup[raw] = idx
        for code in AVAILABLE_LANGUAGES.values():
            lang = load_language(code)
            for key in keys:
                name = lang.get(key)
                if name:
                    lookup[name.strip().lower()] = idx
    return lookup


def _new_guid() -> str:
    return "".join(secrets.choice(_GUID_CHARS) for _ in range(12))


def _new_folder(title: str) -> Dict[str, Any]:
    return {"title": title, "children": [], "map": {}}


def _split_by_root(bookmarks: List[Bookmark]) -> List[Dict[str, Any]]:
    """Baut aus den Pfaden einen Ordnerbaum je Firefox-Wurzelordner
    (Reihenfolge: Menü, Symbolleiste, Nicht abgelegt, Mobil).
    Die Reihenfolge des ersten Auftretens bleibt erhalten."""
    lookup = _ff_root_lookup()
    roots = [_new_folder(r[1]) for r in _FF_ROOTS]
    for bm in bookmarks:
        if not bm.url:
            continue
        parts = [p.strip() for p in bm.path.split("/") if p.strip()]
        if parts and parts[0].lower() in lookup:
            node = roots[lookup[parts[0].lower()]]
            parts = parts[1:]
        else:
            node = roots[_FF_UNFILED_IDX]
        for part in parts:
            sub = node["map"].get(part)
            if sub is None:
                sub = _new_folder(part)
                node["map"][part] = sub
                node["children"].append(sub)
            node = sub
        node["children"].append(bm)
    return roots


def detect_file_source(path: Path) -> str:
    """Erkennt anhand der Struktur einer JSON-Datei, aus welchem Browser-Typ sie stammt.
    Gibt 'firefox', 'chromium' oder '' (unbekannt) zurück."""
    if path.suffix.lower() != ".json":
        return ""
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception:
        return ""
    if isinstance(data, dict):
        if "children" in data and "type" in data:
            return "firefox"
        if "roots" in data:
            return "chromium"
    return ""


def save_firefox_json(bookmarks: List[Bookmark], path: Path) -> None:
    """Speichert Lesezeichen im Firefox-Backup-Format (wiederherstellbar in Firefox)."""
    now = int(time.time() * 1_000_000)

    roots = _split_by_root(bookmarks)

    next_id = [7]

    def build(item, index: int) -> Dict[str, Any]:
        if isinstance(item, Bookmark):
            entry = {
                "guid": _new_guid(), "title": item.title or item.url, "index": index,
                "dateAdded": now, "lastModified": now, "id": next_id[0],
                "typeCode": 1, "type": "text/x-moz-place", "uri": item.url,
            }
            next_id[0] += 1
            return entry
        entry = {
            "guid": _new_guid(), "title": item["title"], "index": index,
            "dateAdded": now, "lastModified": now, "id": next_id[0],
            "typeCode": 2, "type": "text/x-moz-place-container", "children": [],
        }
        next_id[0] += 1
        entry["children"] = [build(c, i) for i, c in enumerate(item["children"])]
        return entry

    root_children = []
    for i, (guid, title, root_attr, _keys, rid) in enumerate(_FF_ROOTS):
        root_children.append({
            "guid": guid, "title": title, "index": i,
            "dateAdded": now, "lastModified": now, "id": rid,
            "typeCode": 2, "type": "text/x-moz-place-container",
            "root": root_attr,
            "children": [build(c, j) for j, c in enumerate(roots[i]["children"])],
        })

    data = {
        "guid": "root________", "title": "", "index": 0,
        "dateAdded": now, "lastModified": now, "id": 1,
        "typeCode": 2, "type": "text/x-moz-place-container",
        "root": "placesRoot", "children": root_children,
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def save_chromium_json(bookmarks: List[Bookmark], path: Path) -> None:
    """Speichert Lesezeichen im Chromium-Format (Datei 'Bookmarks' von Chrome, Brave, Edge, Vivaldi …).

    Chromium kennt kein Lesezeichen-Menü: dessen Inhalt kommt als Unterordner in
    'Weitere Lesezeichen'. Checksumme und GUIDs werden weggelassen; Chromium
    berechnet sie beim Laden selbst neu."""
    # Chromium-Zeit: Mikrosekunden seit 1601-01-01 als String
    now = str(int((time.time() + 11644473600) * 1_000_000))
    ff = _split_by_root(bookmarks)   # 0=Menü, 1=Symbolleiste, 2=Nicht abgelegt, 3=Mobil
    menu_name = load_language("de").get("ff_menu", "Bookmarks Menu")

    other_children = list(ff[2]["children"])
    if ff[0]["children"]:
        other_children.append({"title": menu_name, "children": ff[0]["children"], "map": {}})

    next_id = [5]

    def build(item) -> Dict[str, Any]:
        node_id = str(next_id[0])
        next_id[0] += 1
        if isinstance(item, Bookmark):
            return {"date_added": now, "id": node_id, "name": item.title or item.url,
                    "type": "url", "url": item.url}
        return {"children": [build(c) for c in item["children"]],
                "date_added": now, "date_modified": now, "id": node_id,
                "name": item["title"], "type": "folder"}

    def root(node_id: int, name: str, children) -> Dict[str, Any]:
        return {"children": [build(c) for c in children], "date_added": now,
                "date_modified": now, "id": str(node_id), "name": name, "type": "folder"}

    data = {
        "roots": {
            "bookmark_bar": root(1, "Bookmarks bar", ff[1]["children"]),
            "other":        root(2, "Other bookmarks", other_children),
            "synced":       root(3, "Mobile bookmarks", ff[3]["children"]),
        },
        "version": 1,
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=3)


def save_bookmarks_to_file(
    bookmarks: List[Bookmark],
    path: Path,
    selected_filter: str = "JSON (*.json)"
) -> None:
    """Speichert Lesezeichen im angegebenen Format (JSON, CSV, HTML, ADR, URL)."""
    suffix = path.suffix.lower()
    if suffix == ".json" and "firefox" in selected_filter.lower():
        save_firefox_json(bookmarks, path)
    elif suffix == ".json" and "chromium" in selected_filter.lower():
        save_chromium_json(bookmarks, path)
    elif suffix == ".json":
        with open(path, "w", encoding="utf-8") as f:
            json.dump([bm.to_dict() for bm in bookmarks], f, ensure_ascii=False, indent=2)
    elif suffix == ".csv":
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["path", "title", "url"])
            writer.writeheader()
            writer.writerows([bm.to_dict() for bm in bookmarks])
    elif suffix == ".html":
        root = Folder("")
        for bm in bookmarks:
            parts = [p.strip() for p in bm.path.split("/") if p.strip()]
            node = root
            for part in parts:
                node = node.find_or_create_subfolder(part)
            node.add_bookmark(bm)

        def render(node: Folder, indent: int = 0) -> str:
            pad = "    " * indent
            out = ""
            for bm in node.bookmarks:
                url = html.escape(bm.url, quote=True)
                title = html.escape(bm.title)
                out += f'{pad}<DT><A HREF="{url}">{title}</A>\n'
            for sub in node.subfolders:
                out += f'{pad}<DT><H3>{html.escape(sub.name)}</H3>\n{pad}<DL><p>\n'
                out += render(sub, indent + 1)
                out += f'{pad}</DL><p>\n'
            return out

        tr = load_language("de")
        html_content = (
            f'<!DOCTYPE NETSCAPE-Bookmark-file-1>\n'
            f'<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">\n'
            f'<TITLE>{html.escape(tr.get("html_title", "Bookmarks"))}</TITLE>\n'
            f'<H1>{html.escape(tr.get("html_h1", "Bookmarks"))}</H1>\n<DL><p>\n'
            f'{render(root)}</DL><p>\n'
        )
        path.write_text(html_content, encoding="utf-8")
    elif suffix == ".adr":
        with open(path, "w", encoding="utf-8") as f:
            for bm in bookmarks:
                f.write(f"#URL\n{bm.url}\n#TITLE\n{bm.title}\n\n")
    elif suffix == ".url":
        if bookmarks:
            with open(path, "w", encoding="utf-8") as f:
                f.write("[InternetShortcut]\n")
                f.write(f"URL={bookmarks[0].url}\n")
    else:
        with open(path.with_suffix(".json"), "w", encoding="utf-8") as f:
            json.dump([bm.to_dict() for bm in bookmarks], f, ensure_ascii=False, indent=2)


# ── Sitzungen (.bmo) speichern / laden ──────────────────────────────────────

def save_session_to_file(
    path: Path,
    left_items: List[Dict[str, str]],
    right_items: List[Dict[str, str]],
    left_label: str = "",
    right_label: str = ""
) -> None:
    """Speichert den aktuellen Zustand beider Seiten als .bmo-Datei."""
    data = {
        "version": 1,
        "left": {
            "items": left_items,
            "label": left_label
        },
        "right": {
            "items": right_items,
            "label": right_label
        }
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_session_from_file(path: Path) -> Tuple[List[Dict[str, str]], List[Dict[str, str]], str, str]:
    """Lädt eine .bmo-Sitzungsdatei und gibt (left_items, right_items, left_label, right_label) zurück."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    version = data.get("version", 1)
    left = data.get("left", {})
    right = data.get("right", {})
    left_items = left.get("items", [])
    right_items = right.get("items", [])
    left_label = left.get("label", "")
    right_label = right.get("label", "")
    return left_items, right_items, left_label, right_label