#!/usr/bin/env python3
"""Zaplanowana publikacja wpisów bloga (workflow scheduled-publish.yml).

Cloudflare Pages buduje serwis tylko po pushu, a Hugo pomija strony z przyszłą datą. Wpis wypchnięty
wcześniej z datą w przyszłości nie pojawi się więc sam w swoim dniu. Skrypt szuka wpisów bloga (PL i EN),
których data już nadeszła, a strony nadal nie ma na produkcji. Gdy takie są, podaje workflowowi treść
pustego commita – ten uruchamia build. Decyduje wynik (strona na produkcji), nie sama próba, więc
nieudany build zostanie powtórzony przy następnym przebiegu.
"""
from __future__ import annotations

import os
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import fb_publish as fp

CONTENT_ROOT = Path("content")
LANG_PREFIX = {"pl": "/pl", "en": ""}
WINDOW_DAYS = 3          # dziś i dwa dni wstecz – pominięty dzień nadrabiamy następnego
MAX_ATTEMPTS = 6         # tyle pustych commitów w oknie oznacza, że build nie pomaga – trzeba spojrzeć ręcznie
COMMIT_PREFIX = "Zaplanowana publikacja"


def _as_date(value) -> date | None:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value[:10])
        except ValueError:
            return None
    return None


def due_posts(content_root: Path = CONTENT_ROOT, today: date | None = None) -> list[dict]:
    """Wpisy bloga bez `draft: true`, z datą z ostatnich WINDOW_DAYS dni (łącznie z dzisiejszą, UTC)."""
    today = today or datetime.now(timezone.utc).date()
    oldest = today - timedelta(days=WINDOW_DAYS - 1)
    found = []
    for lang, prefix in LANG_PREFIX.items():
        blog = content_root / lang / "blog"
        if not blog.is_dir():
            continue
        for path in sorted(p for p in blog.iterdir() if p.suffix in (".md", ".html")):
            if path.stem == "_index":
                continue
            try:
                fm, _ = fp.parse_page(path)
            except Exception as exc:
                print(f"[warn] {path}: {exc}", file=sys.stderr)
                continue
            if fm.get("draft"):
                continue
            d = _as_date(fm.get("date"))
            if d is None or not (oldest <= d <= today):
                continue
            slug = str(fm.get("slug") or path.stem)
            found.append({
                "path": path.as_posix(),
                "slug": slug,
                "date": d.isoformat(),
                "url": f"{fp.BASE_URL}{prefix}/blog/{slug}/",
            })
    return found


def recent_attempts() -> int:
    """Ile pustych commitów publikacyjnych zrobiono w oknie – zabezpieczenie przed zapętleniem."""
    out = subprocess.run(
        # z dwukropkiem: tylko puste commity tego skryptu, nie zwykłe commity o podobnym tytule
        ["git", "log", f"--since={WINDOW_DAYS} days ago", f"--grep=^{COMMIT_PREFIX}: ", "--oneline"],
        capture_output=True, text=True,
    )
    return len([line for line in out.stdout.splitlines() if line.strip()])


def main() -> int:
    force = os.environ.get("FORCE", "").lower() == "true"
    due = due_posts()
    waiting = [p for p in due if not fp.page_is_live(p["url"])]
    print(f"Wpisy z datą z ostatnich {WINDOW_DAYS} dni: {len(due)}, bez strony na produkcji: {len(waiting)}")
    for p in waiting:
        print(f"  czeka: {p['date']} {p['url']}")

    message = ""
    if waiting:
        attempts = recent_attempts()
        if attempts >= MAX_ATTEMPTS:
            print(f"[błąd] {attempts} prób w {WINDOW_DAYS} dni, a strony nadal nie ma – sprawdź build Cloudflare.", file=sys.stderr)
            return 1
        message = f"{COMMIT_PREFIX}: " + ", ".join(sorted({p["slug"] for p in waiting}))
    elif force:
        message = "Test zaplanowanego buildu (pusty commit)"

    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as fh:
            fh.write(f"message={message}\n")
    print(f"Commit: {message or 'brak – nic do zrobienia'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
