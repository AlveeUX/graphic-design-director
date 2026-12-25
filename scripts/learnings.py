"""Shared parsing for the learnings folder. Standard library only."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG_DIR = ROOT / "learnings" / "log"
LESSONS_FILE = ROOT / "learnings" / "LESSONS.md"
TEMPLATE = ROOT / "templates" / "run-log.md"

DELIVERABLES = (
    "social-post", "ad", "poster-flyer", "print", "packaging", "brand-identity",
    "web-graphic", "presentation", "3d-asset", "other",
)
TRACKS = ("quick", "standard", "deep")
LESSON_FIELDS = ("Rule", "Why", "Applies to", "Evidence", "Added")
SECTIONS = (
    "Brief", "Strong idea", "What worked", "What the skill missed or got wrong",
    "Supports existing lessons", "Contradicts lessons", "Proposed lessons",
)
ID = r"L-[a-z0-9]+(?:-[a-z0-9]+)*"


def parse_log(path):
    """Return {'meta', 'sections', 'supports', 'contradicts', 'proposed'}."""
    text = path.read_text(encoding="utf-8")
    meta = {}
    match = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if match:
        for line in match.group(1).splitlines():
            key, sep, value = line.partition(":")
            if sep:
                meta[key.strip()] = value.strip()
        text = text[match.end():]
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)

    parts = re.split(r"^## +(.+?)\s*$", text, flags=re.M)
    sections = {parts[i]: parts[i + 1].strip() for i in range(1, len(parts), 2)}

    def refs(name):
        return re.findall(rf"^- ({ID}):", sections.get(name, ""), flags=re.M)

    proposed = []
    for block in re.split(r"^- (?=id:)", sections.get("Proposed lessons", ""), flags=re.M)[1:]:
        item = {}
        for line in block.splitlines():
            key, sep, value = line.strip().partition(":")
            if sep:
                item[key.strip()] = value.strip()
        proposed.append(item)

    return {
        "meta": meta,
        "sections": sections,
        "supports": refs("Supports existing lessons"),
        "contradicts": refs("Contradicts lessons"),
        "proposed": proposed,
    }


def parse_lessons():
    """Return a list of (id, {field: value}) in file order."""
    text = LESSONS_FILE.read_text(encoding="utf-8")
    parts = re.split(r"^### +(\S+)\s*$", text, flags=re.M)
    lessons = []
    for i in range(1, len(parts), 2):
        fields = dict(re.findall(r"^- ([A-Z][A-Za-z ]*): *(.+)$", parts[i + 1], flags=re.M))
        lessons.append((parts[i], fields))
    return lessons


def log_files():
    return sorted(LOG_DIR.glob("*.md"))
