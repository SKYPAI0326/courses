#!/usr/bin/env python3
"""
build-search-index.py — 弄一下工作室課程站內搜尋索引產生器（支援跨倉模式）
-------------------------------------------------------------------------
支援兩種模式：
  1. --cross-repo：透過 GitHub Public API 自動掃描帳號下所有現役公開 course-* 倉庫，
     產出涵蓋全 34+ 門獨立課程的 search-index.json 與 courses-directory.json。
  2. --local-only：僅掃描本機 courses/**/*.html（舊單體倉相容模式）。

未指定旗標時（例如 build-all.py 呼叫），優先嘗試 --cross-repo；
若處於離線環境且既有 search-index.json 已有 >10 筆跨倉資料，則保留現有索引避免覆寫歸零。
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import subprocess
import sys
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
from html import unescape
from pathlib import Path

from course_paths import is_public_html, is_redirect_stub, iter_public_html

ROOT = Path(__file__).resolve().parent.parent
COURSES_DIR = ROOT / "courses"
OUT = ROOT / "search-index.json"
DIR_OUT = ROOT / "courses-directory.json"

EXCLUDED_REPOS = {
    "courses",
    "course-shared-assets",
    "course-decks-portal",
    "course-catalog-2026",
    "gemini-ai-course",
}

SKIP_PREFIXES = (
    "_backup/",
    "_repair/",
    "_review/",
    "_validation/",
    "_tools/",
    "_source/",
    "_lessons/",
    "_outlines/",
    "_local/",
    "_workshop/backups/",
)

# 課程 slug → 顯示名稱（未知新課自動從 repo description 萃取或使用 slug）
COURSE_LABEL = {
    "ab730": "AB730 課程",
    "acp-ae": "ACP After Effects 認證課程",
    "acp-pr": "ACP Premiere Pro 認證課程",
    "admin-ai-assistant": "行政 AI 虛擬助理實戰（2h）",
    "ai-beginner-practical": "AI 入門即戰力（12h）",
    "ai-workshop": "AI 實務全攻略",
    "canva-video-teaching": "Canva 影片快速上手",
    "career-guidance": "8 小時職涯定位實戰",
    "career-pivot-mid": "8 小時轉職實戰",
    "ccs-foundations": "CCS 基礎",
    "codex-basic": "Codex 基礎使用（3h）",
    "digital-content-growth-126h": "數位內容與成長行銷（126h）",
    "digital-marketing-70h": "數位行銷 70h",
    "ga4-gtm-case": "GA4 & GTM 專題實作",
    "gemini-ai": "Gemini AI",
    "gemini-notebooklm-workshop": "Gemini × NotebookLM 跨部門 AI 工作坊",
    "gemini-skills-workshop": "Gemini Skills 實戰工作坊",
    "gen-ai-140h": "生成式 AI 140h",
    "gen-ai-36h": "生成式 AI 36h",
    "gen-image": "AI 生成圖片工作坊",
    "gtm": "Google Tag Manager",
    "ipas-ai-beginner": "iPAS AI 應用規劃師初級",
    "line-stickers": "AI 自製 LINE 貼圖（12h）",
    "make-6hrs": "Make 6 小時實戰班",
    "make-ai-workflow": "Make 工作流實戰（6h）",
    "n8n": "n8n 自動化",
    "ntub-gtm-adtech": "北商大 GTM 與廣告科技",
    "ntub-seo-ga4": "SEO × GA4",
    "office-ai": "Office AI",
    "office-ai-cases": "辦公室 AI 工具案例應用",
    "personal-automation": "個人自動化工作流：Make × n8n",
    "prompt-basic": "AI 交辦方法（6h）",
    "simple-ai": "創業 AI 入門（3h）",
    "sql-server-instructor-training": "SQL Server 講師培訓",
    "uiux-designer": "UI/UX 設計師",
}

TITLE_RE = re.compile(r"<title>(.*?)</title>", re.IGNORECASE | re.DOTALL)
DESC_RE = re.compile(
    r'<meta\b'
    r'(?=[^<>]*?\s+name\s*=\s*(["\'])description\1)'
    r'(?=[^<>]*?\s+content\s*=\s*(["\'])(.*?)\2)'
    r'[^<>]*',
    re.IGNORECASE | re.DOTALL,
)
REDIRECT_META_RE = re.compile(r'http-equiv\s*=\s*["\']?refresh["\']?', re.IGNORECASE)


def classify_name(rel_path: str) -> str:
    """依檔名判斷頁型。"""
    name = rel_path.rsplit("/", 1)[-1].lower()
    if name == "index.html":
        return "index"
    if name.startswith("module"):
        return "module"
    if name.startswith("prac"):
        return "prac"
    if name.startswith("ch") or re.match(r"^m\d", name):
        return "lesson"
    return "page"


def extract_title_desc(html: str) -> tuple[str, str]:
    title = ""
    desc = ""
    m = TITLE_RE.search(html)
    if m:
        title = re.sub(r"\s+", " ", unescape(m.group(1))).strip()
    m = DESC_RE.search(html)
    if m:
        desc = unescape(re.sub(r"\s+", " ", m.group(3))).strip()
    return title, desc


def should_ignore(path: Path) -> bool:
    return not is_public_html(path, ROOT)


def extract(path: Path) -> tuple[str, str]:
    return extract_title_desc(path.read_text(encoding="utf-8", errors="ignore"))


def root_entry() -> list[dict]:
    root_index = ROOT / "index.html"
    if not root_index.exists():
        return []
    html = root_index.read_text(encoding="utf-8", errors="ignore")
    t, d = extract_title_desc(html)
    return [{
        "url": "index.html",
        "title": t or "弄一下工作室",
        "desc": d,
        "course": "",
        "course_label": "站內首頁",
        "type": "root",
    }]


def run_local() -> list[dict]:
    entries = root_entry()
    if not COURSES_DIR.exists():
        return entries
    for course_dir in sorted(COURSES_DIR.iterdir()):
        if not course_dir.is_dir():
            continue
        slug = course_dir.name
        label = COURSE_LABEL.get(slug, slug)
        for html_path in sorted(iter_public_html(course_dir, ROOT)):
            if not is_public_html(html_path, ROOT) or is_redirect_stub(html_path):
                continue
            rel = html_path.relative_to(ROOT).as_posix()
            text = html_path.read_text(encoding="utf-8", errors="ignore")
            t, d = extract_title_desc(text)
            entries.append({
                "url": rel,
                "title": t,
                "desc": d,
                "course": slug,
                "course_label": label,
                "type": classify_name(rel),
            })
    return entries


def encode_path(path: str) -> str:
    return urllib.parse.quote(path.lstrip("/"), safe="/-._~")


def fetch_public_repos(owner: str) -> list[dict]:
    out = subprocess.check_output(
        ["gh", "api", "--paginate", f"users/{owner}/repos?per_page=100"],
        text=True,
    )
    dec = json.JSONDecoder()
    repos: list[dict] = []
    pos = 0
    while pos < len(out):
        s = out[pos:].lstrip()
        if not s:
            break
        chunk, off = dec.raw_decode(s)
        repos.extend(chunk if isinstance(chunk, list) else [chunk])
        pos = len(out) - len(s) + off
    return repos


def derive_label(repo_name: str, desc: str | None) -> str:
    slug = repo_name.removeprefix("course-")
    if slug in COURSE_LABEL:
        return COURSE_LABEL[slug]
    if desc:
        head = re.split(r"[：｜—:]", desc, maxsplit=1)[0].strip()
        if head:
            return head
    return slug


def fetch_pages_source(owner: str, repo: str, default_branch: str) -> tuple[str, str]:
    try:
        out = subprocess.check_output(
            ["gh", "api", f"repos/{owner}/{repo}/pages"],
            text=True, stderr=subprocess.DEVNULL,
        )
        src = json.loads(out).get("source") or {}
        return src.get("branch") or default_branch, (src.get("path") or "/").strip("/")
    except Exception:
        return default_branch, ""


def should_index_html(rel_path: str) -> bool:
    low = rel_path.lower()
    if not low.endswith((".html", ".htm")):
        return False
    if any(low.startswith(pref) for pref in SKIP_PREFIXES):
        return False
    fname = low.rsplit("/", 1)[-1]
    if fname in ("_unlock.html", "404.html") or fname.startswith("google"):
        return False
    return True


def fetch_html_head(owner: str, repo: str, branch: str, raw_rel_path: str) -> str:
    url = f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{encode_path(raw_rel_path)}"
    res = subprocess.run(
        ["curl", "-sS", "-f", "-L", "-r", "0-8191", "--max-time", "12", url],
        capture_output=True,
    )
    text = res.stdout.decode("utf-8", errors="ignore") if res.returncode == 0 else ""
    if "</head>" not in text.lower() and "<title" not in text.lower():
        res2 = subprocess.run(
            ["curl", "-sS", "-f", "-L", "--max-time", "15", url],
            capture_output=True,
        )
        if res2.returncode == 0:
            text = res2.stdout.decode("utf-8", errors="ignore")
    return text


def run_cross_repo(owner: str, workers: int) -> tuple[list[dict], list[dict]]:
    all_repos = fetch_public_repos(owner)
    course_repos = sorted(
        [
            r for r in all_repos
            if r.get("has_pages")
            and not r.get("archived")
            and not r.get("private")
            and "status-redirect" not in (r.get("topics") or [])
            and r["name"] not in EXCLUDED_REPOS
            and (
                r["name"].startswith("course-")
                or "type-course" in (r.get("topics") or [])
                or "type-workshop" in (r.get("topics") or [])
            )
        ],
        key=lambda x: x["name"],
    )

    def collect_repo_files(r: dict) -> tuple[dict, str, list[tuple[str, str]]]:
        name = r["name"]
        br, sub = fetch_pages_source(owner, name, r["default_branch"])
        tree_out = subprocess.check_output(
            ["gh", "api", f"repos/{owner}/{name}/git/trees/{br}?recursive=1"],
            text=True,
        )
        prefix = f"{sub}/" if sub else ""
        html_pairs: list[tuple[str, str]] = []
        for item in json.loads(tree_out).get("tree", []):
            if item.get("type") != "blob":
                continue
            raw_p = item["path"]
            pub_p = raw_p
            if prefix:
                if not raw_p.startswith(prefix):
                    continue
                pub_p = raw_p[len(prefix):]
            if should_index_html(pub_p):
                html_pairs.append((raw_p, pub_p))
        html_pairs.sort(key=lambda x: x[1])
        return r, br, html_pairs

    with ThreadPoolExecutor(max_workers=8) as ex:
        repo_plans = list(ex.map(collect_repo_files, course_repos))

    fetch_tasks: list[tuple[dict, str, str, str]] = []
    for r, br, pairs in repo_plans:
        for raw_p, pub_p in pairs:
            fetch_tasks.append((r, br, raw_p, pub_p))

    def process_html(task: tuple[dict, str, str, str]) -> dict | None:
        r, br, raw_p, pub_p = task
        name = r["name"]
        slug = name.removeprefix("course-")
        label = derive_label(name, r.get("description"))
        html_head = fetch_html_head(owner, name, br, raw_p)
        if not html_head:
            return None
        if REDIRECT_META_RE.search(html_head) and "window.location.replace" in html_head:
            return None
        t, d = extract_title_desc(html_head)
        if not t:
            t = pub_p.rsplit("/", 1)[-1]
        return {
            "url": f"https://{owner.lower()}.github.io/{name}/{encode_path(pub_p)}",
            "title": t,
            "desc": d,
            "course": slug,
            "course_label": label,
            "type": classify_name(pub_p),
        }

    with ThreadPoolExecutor(max_workers=workers) as ex:
        fetched = list(ex.map(process_html, fetch_tasks))

    entries = root_entry() + [item for item in fetched if item is not None]

    # Build directory manifest
    counts_by_slug: dict[str, int] = {}
    for item in entries:
        if item["course"]:
            counts_by_slug[item["course"]] = counts_by_slug.get(item["course"], 0) + 1

    directory = []
    for r in course_repos:
        name = r["name"]
        slug = name.removeprefix("course-")
        directory.append({
            "repo": name,
            "slug": slug,
            "label": derive_label(name, r.get("description")),
            "url": f"https://{owner.lower()}.github.io/{name}/",
            "topics": r.get("topics") or [],
            "pages_count": counts_by_slug.get(slug, 0),
            "pushed_at": r.get("pushed_at"),
        })

    return entries, directory


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build search-index.json (local or cross-repo).")
    parser.add_argument("--cross-repo", action="store_true", help="Scan all public course-* repos via GitHub API")
    parser.add_argument("--local-only", action="store_true", help="Scan local courses/ directory only")
    parser.add_argument("--owner", default="SKYPAI0326", help="GitHub owner for --cross-repo")
    parser.add_argument("--workers", type=int, default=16, help="Concurrent HTTP workers")
    args = parser.parse_args(["--local-only"] if argv is None else argv)

    if args.cross_repo and args.local_only:
        print("✖ --cross-repo 與 --local-only 互斥", file=sys.stderr)
        return 2

    if args.local_only:
        entries = run_local()
        OUT.write_text(json.dumps(entries, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"✓ 已寫入 {OUT.relative_to(ROOT)}（本機模式 {len(entries)} 筆）")
        return 0

    try:
        entries, directory = run_cross_repo(args.owner, args.workers)
    except Exception as exc:
        if args.cross_repo:
            print(f"✖ 跨倉索引掃描失敗：{exc}", file=sys.stderr)
            return 1
        if OUT.exists():
            try:
                existing = json.loads(OUT.read_text(encoding="utf-8"))
                if isinstance(existing, list) and len(existing) > 10:
                    print(f"⚠ 無法連線跨倉 API（{exc}），保留既有 {len(existing)} 筆跨倉 search-index.json")
                    return 0
            except Exception:
                pass
        entries = run_local()
        OUT.write_text(json.dumps(entries, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"✓ 已寫入 {OUT.relative_to(ROOT)}（離線 fallback {len(entries)} 筆）")
        return 0

    OUT.write_text(json.dumps(entries, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    DIR_OUT.write_text(
        json.dumps(
            {
                "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
                "total_courses": len(directory),
                "total_pages": len(entries),
                "courses": directory,
            },
            ensure_ascii=False,
            indent=2,
        ) + "\n",
        encoding="utf-8",
    )
    print(f"✓ 已寫入 {OUT.relative_to(ROOT)}（跨倉模式 {len(entries)} 筆 / {len(directory)} 門課程）")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
