"""Export user-facing Codex events and regenerate HTML and Markdown."""

import argparse
import json
import re
import shlex
from collections import defaultdict
from html import escape
from pathlib import Path
from urllib.parse import quote, unquote
from uuid import UUID

import mistune

ARCHIVE = Path(__file__).resolve().parent
PROJECT = ARCHIVE.parent
FOLDER_NAMES = {
    "01a26115-e9a5-7d00-b080-38e5f77d6cad": "Подготовка-данных-PUM2",
    "01a26143-bde3-7713-85a2-04ed937ac59e": "Выравнивание-и-поиск-мотивов-PUM2",
    "01a264a2-83ef-7c03-bebb-04a3ae3f85f7": "Архив-переписок-и-настройка-Codex",
}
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


def conversation_folder(thread_id, title):
    """Keep archived conversations at stable paths when their titles change."""
    for journal in ARCHIVE.glob("*/conversation.jsonl"):
        with journal.open(encoding="utf-8") as source:
            if json.loads(source.readline())["thread_id"] == thread_id:
                return journal.parent
    name = FOLDER_NAMES.get(thread_id) or re.sub(r"[^\w-]+", "-", title).strip("-")[:80]
    path = ARCHIVE / (name or thread_id)
    return ARCHIVE / f"{path.name}-{thread_id}" if path.exists() else path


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
        if kind == "McpToolCall" and item.get("server") == "codex_tui" and item.get("tool") == "read_thread":
            # Its diagnostic response can contain unfiltered reasoning from another thread.
            item = {key: value for key, value in item.items() if key != "result"}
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
    title = titles.get(thread_id) or first_prompt.splitlines()[0][:100]
    header = {
        "schema_version": 1, "type": "conversation", "thread_id": thread_id,
        "title": title, "created_at": first["timestamp"], "source": meta["source"],
        "cwd": meta["cwd"],
        "snapshot": "recorded_ui_events",
    }
    folder = conversation_folder(thread_id, title)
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


def render_markdown_event(event, markdown):
    item = event["item"]
    kind = item["type"]
    if kind == "UserMessage":
        return "### Пользователь\n\n" + content_text(item["content"])
    if kind == "AgentMessage" and item.get("phase") != "commentary":
        return "### Codex\n\n" + content_text(item["content"])
    if kind == "Plan":
        return "### План\n\n" + item["text"]
    return render_event(event, markdown)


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
            '<a href="conversation.md">Markdown</a> · <a href="conversation.jsonl">JSONL</a></nav>'
            f"<h1>{escape(title)}</h1><p class='meta'><time>{timestamp}</time></p>{note}"
        )
        markdown_sections = [
            f"# {title}",
            "[Оглавление](../index.html) · [HTML](index.html) · [JSONL](conversation.jsonl)",
        ]
        for number, turn in enumerate(turns.values(), 1):
            time = escape(turn[0]["timestamp"])
            markdown_sections.append(f"## {time[:10]} · {time[11:19]} UTC")
            markdown_sections.extend(render_markdown_event(event, markdown) for event in turn)
            body += (
                f'<section id="turn-{number}"><h2><time datetime="{time}">'
                f'{time[:10]} · {time[11:19]} UTC</time></h2>'
                + "".join(render_event(event, markdown) for event in turn) + "</section>"
            )
        journal.with_name("index.html").write_text(page(title, body), encoding="utf-8")
        journal.with_name("conversation.md").write_text(
            "\n\n".join(section.rstrip() for section in markdown_sections) + "\n", encoding="utf-8"
        )
        folder_url = quote(journal.parent.name)
        index.append((
            timestamp,
            f'<li><a href="{folder_url}/index.html">{escape(title)}</a>'
            f' · <a href="{folder_url}/conversation.md">Markdown</a>'
            f' · <a href="{folder_url}/conversation.jsonl">JSONL</a>'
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
