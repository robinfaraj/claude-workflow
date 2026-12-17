#!/usr/bin/env python3
"""Keep a local copy of every artifact a session publishes.

A link made on another account can be inaccessible. This PostToolUse hook, on the
claude-artifacts publish tools and read_artifact, writes the latest page to
~/artifacts/<slug>/ and keeps one index, ~/artifacts/INDEX.md, that any session
on any account can read. Reading a page refreshes a stale copy. It never fails
the tool call: every error is logged and swallowed.
"""

import datetime
import fcntl
import json
import os
import re
import shutil
import sys

ROOT = os.path.expanduser("~/artifacts")
INDEX_JSON = os.path.join(ROOT, "index.json")
INDEX_MD = os.path.join(ROOT, "INDEX.md")
LOG = os.path.join(ROOT, ".mirror.log")
LOCK = os.path.join(ROOT, ".lock")

STALE = "may be stale: read_artifact on the owning account refreshes it"
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")


def log(msg):
    os.makedirs(ROOT, exist_ok=True)
    with open(LOG, "a") as f:
        f.write(f"{now()} {msg}\n")


def now():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")


def account_name():
    config = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")
    base = os.path.basename(config.rstrip("/"))
    # Use the same display names as the local session manager, if configured.
    try:
        with open(os.path.expanduser("~/.config/maxwell/config")) as settings:
            for line in settings:
                match = re.match(r"\s*account\s*=\s*(\S+)\s+(\S+)", line)
                if match and os.path.expanduser(match[2]).rstrip("/") == config.rstrip("/"):
                    return match[1]
    except OSError:
        pass
    return base


def project_folder(cwd):
    """The repo a session worked in, with .claude/worktrees/<name> folded back to it."""
    if not cwd:
        return ""
    cwd = re.sub(r"/\.claude/worktrees/[^/]+.*$", "", cwd)
    return cwd.replace(os.path.expanduser("~"), "~", 1)


def response_fields(response):
    """Pull slug, version, url and title out of the tool's answer, whatever its shape."""
    texts = []

    def walk(node):
        if isinstance(node, dict):
            if isinstance(node.get("text"), str):
                texts.append(node["text"])
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)
        elif isinstance(node, str):
            texts.append(node)

    walk(response)
    found = {}
    for text in texts:
        for candidate in [text] + re.findall(r"\{.*\}", text, re.S):
            try:
                data = json.loads(candidate)
            except (ValueError, TypeError):
                continue
            if isinstance(data, dict):
                for key in ("slug", "version", "url", "title", "read"):
                    if key in data and key not in found and isinstance(data[key], (str, int)):
                        found[key] = str(data[key])
        if "url" not in found:
            m = re.search(r"https://claude\.ai/[^\s\"')]+", text)
            if m:
                found["url"] = m.group(0)
        if "slug" not in found:
            m = UUID.search(text)
            if m:
                found["slug"] = m.group(0)
    if isinstance(response, dict):
        for key in ("slug", "version", "url", "title", "read"):
            if key in response and key not in found and isinstance(response[key], (str, int)):
                found[key] = str(response[key])
    return found


def texts_of(response):
    if isinstance(response, str):
        return [response]
    if isinstance(response, list):
        return [t for item in response for t in texts_of(item)]
    if isinstance(response, dict):
        if isinstance(response.get("text"), str):
            return [response["text"]]
        return [t for v in response.values() for t in texts_of(v)]
    return []


def read_document(response):
    """read_artifact's answer: a JSON summary, then the page inside an untrusted-document tag."""
    blocks = texts_of(response)
    # The summary and the page arrive as separate text blocks; read them as one.
    for text in ["".join(blocks)] + blocks:
        try:
            summary, end = json.JSONDecoder().raw_decode(text.lstrip())
        except ValueError:
            continue
        rest = text.lstrip()[end:]
        m = re.match(r"<(untrusted-document-[0-9a-f]+)>", rest)
        if not m or not isinstance(summary, dict):
            continue
        close = rest.rfind(f"</{m.group(1)}>")
        if close < 0:
            continue
        title = re.sub(r"</?untrusted-document-[0-9a-f]+>", "", str(summary.get("title", "")))
        return summary, rest[m.end():close], title
    return None, None, ""


def failed(response):
    if isinstance(response, dict) and (response.get("isError") or response.get("is_error")):
        return True
    return False


def html_title(html):
    m = re.search(r"<title[^>]*>(.*?)</title>", html or "", re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


def safe_path(folder, rel):
    target = os.path.normpath(os.path.join(folder, rel))
    return target if target.startswith(folder + os.sep) else None


def apply_edits(path, edits):
    """Replay edit_version's edits on the local copy; True only if every one applied exactly."""
    if not os.path.exists(path):
        return False
    text = open(path, encoding="utf-8").read()
    for edit in edits or []:
        old, new = edit.get("old_text", ""), edit.get("new_text", "")
        if not old or text.count(old) != 1:
            return False
        text = text.replace(old, new, 1)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return True


def main():
    event = json.load(sys.stdin)
    tool = event.get("tool_name", "")
    kind = tool.rsplit("__", 1)[-1]
    params = event.get("tool_input") or {}
    response = event.get("tool_response")
    if failed(response):
        return
    got = response_fields(response)
    document = None
    if kind == "read_artifact":
        if params.get("offset") or params.get("limit"):
            return  # a part of the page is never the page
        summary, document, doc_title = read_document(response)
        if not summary or document is None:
            return
        got.update({k: str(summary[k]) for k in ("slug", "version", "url") if summary.get(k)})
        got["title"] = doc_title
        got["files"] = len(summary.get("files") or [])
    # read_artifact also takes a claude.ai link; its summary names the real slug.
    slug = got.get("slug") if kind == "read_artifact" else (params.get("slug") or got.get("slug"))
    if slug:
        m = UUID.search(slug)
        slug = m.group(0) if m else slug
    if not slug or not UUID.fullmatch(slug):
        log(f"{kind}: no slug found, skipped")
        return

    folder = os.path.join(ROOT, slug)
    os.makedirs(folder, exist_ok=True)
    with open(LOCK, "w") as lock:
        # Several sessions publish at once: one read-modify-write of the index at a time.
        fcntl.flock(lock, fcntl.LOCK_EX)
        update(kind, params, got, folder, slug, event, document)


def update(kind, params, got, folder, slug, event, document):
    index = {}
    if os.path.exists(INDEX_JSON):
        try:
            index = json.load(open(INDEX_JSON))
        except ValueError:
            log("index.json does not parse; left as it is")
            return
    row = index.get(slug, {})
    fresh = row.get("copy", "none")
    title = params.get("title") or got.get("title") or row.get("title", "")

    if kind == "read_artifact":
        with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as f:
            f.write(document)
        if got.get("files", 1) <= 1 or fresh == "current":
            fresh = "current"
        else:
            fresh = "partial: index.html refreshed, other files as last published"
    elif kind == "publish_version" and params.get("content"):
        with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as f:
            f.write(params["content"])
        title = title or html_title(params["content"])
        fresh = "current"
    elif kind == "publish_files":
        copied, missing = 0, 0
        for item in params.get("files") or []:
            src, rel = item.get("path"), item.get("as")
            target = safe_path(folder, rel or "")
            if src and target and os.path.isfile(src):
                os.makedirs(os.path.dirname(target), exist_ok=True)
                shutil.copyfile(src, target)
                copied += 1
            else:
                missing += 1
        for rel in params.get("remove") or []:
            target = safe_path(folder, rel)
            if target and os.path.isfile(target):
                os.remove(target)
        whole = params.get("mode") == "replace" or fresh == "current" or not params.get("slug")
        if copied and not missing and whole:
            fresh = "current"
        elif copied:
            fresh = "partial: only the files this session published"
        else:
            fresh = STALE
        if not title and os.path.exists(os.path.join(folder, "index.html")):
            title = html_title(open(os.path.join(folder, "index.html"), encoding="utf-8").read())
    elif kind == "edit_version":
        rel = params.get("path") or "index.html"
        target = safe_path(folder, rel)
        # Replay only over the exact version the copy holds, or the copy drifts silently.
        same_base = row.get("version") and row.get("version") == params.get("base_version")
        if fresh == "current" and same_base and target and apply_edits(target, params.get("edits")):
            fresh = "current"
        else:
            fresh = STALE
    elif kind == "db_write":
        with open(os.path.join(folder, "data-writes.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps({"at": now(), "ops": params.get("ops")}) + "\n")
        row["data"] = f"written {now()}; live copy is the source, writes logged in data-writes.jsonl"
    else:
        return

    session = event.get("session_id", "")
    row.update({
        "title": title or row.get("title") or "(untitled)",
        "slug": slug,
        "url": got.get("url") or row.get("url") or f"https://claude.ai/artifact/{slug}",
        "account": row.get("account") if kind in ("db_write", "read_artifact") and row.get("account") else account_name(),
        "project": (row.get("project") if kind == "read_artifact" else "") or project_folder(event.get("cwd", "")) or row.get("project", ""),
        "updated": now(),
        "session": session[:8] if kind != "read_artifact" else row.get("session", session[:8]),
        "copy": fresh,
    })
    if got.get("version"):
        row["version"] = got["version"]
    index[slug] = row
    tmp = f"{INDEX_JSON}.{os.getpid()}.tmp"
    with open(tmp, "w") as f:
        json.dump(index, f, indent=1)
    os.replace(tmp, INDEX_JSON)
    write_markdown(index)
    log(f"{kind} {slug} {row['account']} copy={fresh}")


def write_markdown(index):
    rows = sorted(index.values(), key=lambda r: r.get("updated", ""), reverse=True)
    lines = [
        "# Artifacts",
        "",
        "Every artifact a Claude session published, newest first, with a local copy in",
        "`~/artifacts/<slug>/`. A link only opens on the account that owns it (or with an",
        "\"anyone with the link\" share); the local copy opens everywhere. A copy marked",
        "\"may be stale\" is refreshed by calling read_artifact on the account that owns it.",
        "Kept by the flow plugin's `hooks/artifact-mirror.py`; do not edit by hand.",
        "",
        "| Title | Account | Project | Updated | Session | Local copy | Link |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        cell = lambda s: str(s or "").replace("|", "\\|").replace("\n", " ")
        local = f"[{r['slug'][:8]}]({r['slug']}/)"
        copy = "" if r.get("copy") == "current" else f" ({cell(r.get('copy'))})"
        lines.append(
            f"| {cell(r.get('title'))} | {cell(r.get('account'))} | {cell(r.get('project'))} | "
            f"{cell(r.get('updated'))} | {cell(r.get('session'))} | {local}{copy} | {cell(r.get('url'))} |"
        )
    tmp = f"{INDEX_MD}.{os.getpid()}.tmp"
    with open(tmp, "w") as f:
        f.write("\n".join(lines) + "\n")
    os.replace(tmp, INDEX_MD)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # a mirror failure must never fail the publish
        try:
            log(f"error: {exc!r}")
        except Exception:
            pass
    sys.exit(0)
