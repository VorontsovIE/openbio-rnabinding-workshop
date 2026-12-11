"""Export user-facing Codex events and regenerate the offline HTML archive."""

import argparse
import json
import re
import shlex
from collections import defaultdict
from html import escape
from pathlib import Path
from urllib.parse import unquote
from uuid import UUID

import mistune

ARCHIVE = Path(__file__).resolve().parent
PROJECT = ARCHIVE.parent
STYLESHEET = """<style>
:root{color-scheme:light dark;font:16px/1.6 system-ui,sans-serif}
body{max-width:54rem;margin:2.5rem auto;padding:0 1.15rem;overflow-wrap:anywhere}
h1{line-height:1.2} h2{font-size:1.1rem} nav{font-size:.92rem}
article,details{margin:.65rem 0;padding:.6rem 1rem;border:1px solid GrayText;border-radius:.65rem}
.user{border-inline-start:4px solid #6a86bc}
details{border-color:color-mix(in srgb, GrayText 55%, transparent)}
summary{cursor:pointer} pre{padding:.75rem;overflow:auto;background:color-mix(in srgb, CanvasText 6%, Canvas)}
img{max-width:100%;height:auto} time,.meta{color:GrayText} a{color:LinkText}
table{border-collapse:collapse;display:block;overflow:auto} th,td{border:1px solid GrayText;padding:.3rem}
</style>"""

LABELS = {
    "CommandExecution": "Команда и вывод",
    "FileChange": "Изменения файлов",
    "ImageView": "Просмотр изображения",
    "Extension": "Действие инструмента",
    "McpToolCall": "Вызов инструмента",
    "SubAgentActivity": "Активность подагента",
    "CollabAgentToolCall": "Вызов подагента",
    "ReasoningSummary": "Сводка работы",
}
SECRET = re.compile(
    r"sk-(?:proj-)?[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|"
    r"github_pat_[A-Za-z0-9_]{20,}"
)


def redact(value):
    """Mask known credential formats in exported fields."""
    if isinstance(value, str):
        return SECRET.sub("[REDACTED]", value)
    if isinstance(value, dict):
        return {key: redact(entry) for key, entry in value.items()}
    if isinstance(value, list):
        return [redact(entry) for entry in value]
    return value


def content_text(blocks):
    return "\n\n".join(
        block.get("text", "") for block in blocks
        if isinstance(block, dict) and block.get("type", "").lower() == "text"
    )


def export_record(path, titles):
    """Project the rollout onto completed UI items in their recorded order."""
    rows = []
    with path.open(encoding="utf-8") as source:
        for line in source:
            if line.endswith("\n") and line.strip():
                rows.append(json.loads(line))
    if not rows or rows[0]["type"] != "session_meta":
        return
    first = rows[0]
    meta = first["payload"]
    thread_id = str(UUID(meta["id"]))
    if Path(meta["cwd"]).resolve() != PROJECT or isinstance(meta.get("source"), dict):
        return

    finished = {
        row["payload"]["turn_id"]: row["payload"].get("last_agent_message")
        for row in rows
        if row["type"] == "event_msg" and row["payload"]["type"] == "task_complete"
    }
    events = []
    seen = set()
    turn_id = None
    for line_number, row in enumerate(rows, 1):
        payload = row["payload"]
        row_kind = (row["type"], payload.get("type"))
        if row_kind == ("event_msg", "task_started"):
            turn_id = payload["turn_id"]
            continue
        if row_kind == ("retained_context", "verified_answer"):
            turn_id = payload["turn_id"]
            item = {"type": "UserChoice", "id": payload["call_id"], "questions": payload["questions"]}
        elif row_kind == ("response_item", "function_call") and payload["name"] == "request_user_input":
            item = {"type": "Question", "id": payload["call_id"], **json.loads(payload["arguments"])}
        elif row_kind == ("event_msg", "item_completed"):
            turn_id = payload["turn_id"]
            item = payload["item"]
        else:
            continue
        kind = item["type"]
        key = (turn_id, kind, item["id"])
        if key in seen:
            continue
        seen.add(key)
        if kind == "Reasoning":
            if not item.get("summary_text"):
                continue
            item = {"type": "ReasoningSummary", "id": item["id"], "summary": item["summary_text"]}
        elif kind == "AgentMessage" and not item.get("phase"):
            phase = "final_answer" if content_text(item["content"]).strip() == (
                finished.get(turn_id) or ""
            ).strip() else "commentary"
            item = {**item, "phase": phase}
        events.append({
            "timestamp": row["timestamp"], "turn_id": turn_id,
            "source_line": line_number, "item": redact(item),
        })

    user_events = [e for e in events if e["item"]["type"] == "UserMessage"]
    if not user_events:
        return
    first_prompt = content_text(user_events[0]["item"]["content"])
    if len(user_events) == 1 and first_prompt.strip().lower() in {"ping", "pong", "пинг", "понг"}:
        return
    snapshot = first_prompt.startswith("Собери логи всех наших разговоров по проекту")
    if snapshot:
        events = user_events[:1]
    title = titles.get(thread_id) or first_prompt.splitlines()[0][:100]
    header = {
        "schema_version": 1, "type": "conversation", "thread_id": thread_id,
        "title": title, "created_at": first["timestamp"], "source": meta["source"],
        "cwd": meta["cwd"],
        "snapshot": "request_only" if snapshot else "recorded_ui_events",
    }
    folder = ARCHIVE / thread_id
    folder.mkdir(exist_ok=True)
    records = [header, *({"type": "event", **event} for event in events)]
    (folder / "conversation.jsonl").write_text(
        "".join(json.dumps(record, ensure_ascii=False) + "\n" for record in records),
        encoding="utf-8",
    )


def page(title, body):
    return (
        '<!doctype html><html lang="ru"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; '
        'style-src \'unsafe-inline\'; img-src \'self\' file:">'
        f"<title>{escape(title)}</title>{STYLESHEET}<body><main>{body}</main></body></html>\n"
    )


class TranscriptRenderer(mistune.HTMLRenderer):
    def __init__(self, cwd):
        super().__init__(escape=True)
        self.project_prefix = cwd.rstrip("/") + "/"

    def link(self, text, url, title=None):
        local = unquote(url.removeprefix("sandbox:").removeprefix("file://"))
        if local.startswith(self.project_prefix):
            url = "../../" + local.removeprefix(self.project_prefix)
        return super().link(text, url, title)

    def image(self, text, url, title=None):
        # The rollout records paths, which can later point to overwritten files.
        return self.link(f"Файл изображения · {text or 'открыть'}", url, title)


def render_event(event, markdown):
    item = event["item"]
    kind = item["type"]
    if kind == "Question":
        body = ""
        for question in item["questions"]:
            options = "".join(
                f"<li><strong>{escape(option['label'])}</strong> · {escape(option['description'])}</li>"
                for option in question["options"]
            )
            body += markdown(question["question"]) + f"<ul>{options}</ul>"
        return f"<article><strong>Вопрос Codex</strong>{body}</article>"
    if kind == "UserChoice":
        body = "".join(f"<p>{escape(question['answer'])}</p>" for question in item["questions"])
        return f'<article class="user"><strong>Выбор пользователя</strong>{body}</article>'
    if kind in {"UserMessage", "AgentMessage", "Plan"}:
        user = kind == "UserMessage"
        label = "Пользователь" if user else "План" if kind == "Plan" else "Codex"
        message = item["text"] if kind == "Plan" else content_text(item["content"])
        body = markdown(message)
        if not user and item.get("phase") == "commentary":
            return f"<details><summary>Ход работы</summary>{body}</details>"
        return f'<article class="{"user" if user else "assistant"}"><strong>{label}</strong>{body}</article>'
    label = LABELS.get(kind, kind)
    if kind == "CommandExecution":
        label += f" · код выхода {item['exit_code']}" if item.get("exit_code") is not None else ""
        command = item.get("command") or ""
        if isinstance(command, list):
            command = shlex.join(command)
        body = f"<pre>{escape(command)}</pre>"
        if item.get("aggregated_output"):
            body += f"<pre>{escape(item['aggregated_output'])}</pre>"
    else:
        body = f"<pre>{escape(json.dumps(item, ensure_ascii=False, indent=2))}</pre>"
    return f"<details><summary>{escape(label)}</summary>{body}</details>"


def render_archive():
    index = []
    for journal in sorted(ARCHIVE.glob("*/conversation.jsonl")):
        header, *events = [json.loads(line) for line in journal.read_text(encoding="utf-8").splitlines()]
        markdown = mistune.create_markdown(
            renderer=TranscriptRenderer(header["cwd"]), plugins=["table", "strikethrough"]
        )
        turns = defaultdict(list)
        for event in events:
            turns[event["turn_id"]].append(event)
        title = header["title"]
        timestamp = escape(header["created_at"])
        note = "<p>Снимок текущего разговора на момент запроса.</p>" if header["snapshot"] == "request_only" else ""
        body = (
            '<nav><a href="../index.html">Все разговоры</a> · '
            '<a href="conversation.jsonl">JSONL</a></nav>'
            f"<h1>{escape(title)}</h1><p class='meta'><time>{timestamp}</time></p>{note}"
        )
        for number, turn in enumerate(turns.values(), 1):
            time = escape(turn[0]["timestamp"])
            body += (
                f'<section id="turn-{number}"><h2><time datetime="{time}">'
                f'{time[:10]} · {time[11:19]} UTC</time></h2>'
                + "".join(render_event(event, markdown) for event in turn) + "</section>"
            )
        journal.with_name("index.html").write_text(page(title, body), encoding="utf-8")
        index.append((
            timestamp,
            f'<li><a href="{escape(journal.parent.name)}/index.html">{escape(title)}</a>'
            f' <span class="meta"> · {timestamp[:10]}</span></li>',
        ))
    body = (
        "<h1>Разговоры по проекту PUM2</h1>"
        "<p>Сообщения, планы и итоговые ответы видны сразу. Ход работы, команды и результаты инструментов раскрываются по нажатию.</p>"
        "<ul>" + "".join(entry for _, entry in sorted(index)) + "</ul>"
    )
    (ARCHIVE / "index.html").write_text(page("Разговоры по проекту PUM2", body), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--codex-home", type=Path, help="Re-export from this Codex home before rendering")
    args = parser.parse_args()
    if args.codex_home:
        index = args.codex_home / "session_index.jsonl"
        titles = {}
        if index.is_file():
            for line in index.read_text(encoding="utf-8").splitlines():
                entry = json.loads(line)
                titles[entry["id"]] = entry["thread_name"]
        for directory in ("sessions", "archived_sessions"):
            for path in sorted((args.codex_home / directory).rglob("*.jsonl")):
                export_record(path, titles)
    render_archive()


if __name__ == "__main__":
    main()
