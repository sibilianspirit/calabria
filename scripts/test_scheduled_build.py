"""Testy zaplanowanej publikacji – bez sieci i bez gita."""
from __future__ import annotations

from datetime import date

import scheduled_build as sb


def _post(root, lang, name, fm_lines):
    d = root / lang / "blog"
    d.mkdir(parents=True, exist_ok=True)
    (d / name).write_text("---\n" + "\n".join(fm_lines) + "\n---\n\nTreść.\n", encoding="utf-8")


def _tree(tmp_path):
    _post(tmp_path, "pl", "dzis.md", ['title: "A"', 'slug: "wpis-dzis"', "date: 2026-12-17"])
    _post(tmp_path, "en", "today.md", ['title: "A"', 'slug: "post-today"', "date: 2026-12-17"])
    _post(tmp_path, "pl", "przedwczoraj.md", ['title: "B"', "date: 2026-12-15"])
    _post(tmp_path, "pl", "stary.md", ['title: "C"', "date: 2026-12-14"])
    _post(tmp_path, "pl", "jutro.md", ['title: "D"', "date: 2026-12-18"])
    _post(tmp_path, "pl", "szkic.md", ['title: "E"', "date: 2026-12-17", "draft: true"])
    _post(tmp_path, "pl", "_index.html", ['title: "Blog"', "date: 2026-12-17"])


def test_due_posts_window_and_urls(tmp_path):
    _tree(tmp_path)
    due = sb.due_posts(tmp_path, today=date(2026, 12, 17))
    assert sorted(p["url"] for p in due) == [
        "https://bestofcalabria.com/blog/post-today/",
        "https://bestofcalabria.com/pl/blog/przedwczoraj/",
        "https://bestofcalabria.com/pl/blog/wpis-dzis/",
    ]


def test_due_posts_empty_before_date(tmp_path):
    _tree(tmp_path)
    assert sb.due_posts(tmp_path, today=date(2026, 12, 10)) == []


def _run_main(monkeypatch, tmp_path, live, attempts=0, force="false"):
    out = tmp_path / "out.txt"
    monkeypatch.setattr(sb, "due_posts", lambda: [
        {"path": "content/pl/blog/a.md", "slug": "a", "date": "2026-12-17", "url": "https://bestofcalabria.com/pl/blog/a/"},
        {"path": "content/en/blog/b.md", "slug": "b", "date": "2026-12-17", "url": "https://bestofcalabria.com/blog/b/"},
    ])
    monkeypatch.setattr(sb.fp, "page_is_live", lambda u: live)
    monkeypatch.setattr(sb, "recent_attempts", lambda: attempts)
    monkeypatch.setenv("GITHUB_OUTPUT", str(out))
    monkeypatch.setenv("FORCE", force)
    code = sb.main()
    return code, (out.read_text(encoding="utf-8") if out.exists() else "")


def test_main_requests_build_when_page_missing(monkeypatch, tmp_path):
    code, out = _run_main(monkeypatch, tmp_path, live=False)
    assert code == 0
    assert out == "message=Zaplanowana publikacja: a, b\n"


def test_main_does_nothing_when_pages_are_live(monkeypatch, tmp_path):
    code, out = _run_main(monkeypatch, tmp_path, live=True)
    assert code == 0
    assert out == "message=\n"


def test_main_force_makes_test_commit(monkeypatch, tmp_path):
    code, out = _run_main(monkeypatch, tmp_path, live=True, force="true")
    assert code == 0
    assert out.startswith("message=Test zaplanowanego buildu")


def test_main_fails_after_too_many_attempts(monkeypatch, tmp_path):
    code, out = _run_main(monkeypatch, tmp_path, live=False, attempts=sb.MAX_ATTEMPTS)
    assert code == 1
    assert out == ""
