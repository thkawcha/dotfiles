#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Advisory concision lint for Markdown written for engineers.

Reports length, structure, and filler signals against a per-artifact budget.
It never rewrites text. Exit status: 0 = report produced (warnings are
advisory), 1 = warnings with --strict, 2 = usage or input error.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

LONG_SENTENCE_WORDS = 30


@dataclass(frozen=True)
class Budget:
    max_words: int | None = None
    max_lines: int | None = None
    max_title_chars: int | None = None
    forbidden_sections: tuple[str, ...] = ()
    required_sections: tuple[str, ...] = ()
    tldr_max_words: int | None = None


BUDGETS: dict[str, Budget] = {
    "pr": Budget(
        max_words=200,
        max_title_chars=72,
        forbidden_sections=("validation", "testing", "tests", "test plan"),
    ),
    "issue": Budget(max_words=150, max_title_chars=80),
    "review-summary": Budget(max_lines=3),
    "review-comment": Budget(max_words=60),
    "doc": Budget(),
    "design-doc": Budget(required_sections=("tl;dr",), tldr_max_words=150),
    "generic": Budget(),
}

FILLER = (
    "in order to",
    "it is important to note",
    "it's important to note",
    "it is worth noting",
    "it's worth noting",
    "please note",
    "note that",
    "as mentioned",
    "as noted above",
    "in summary",
    "to summarize",
    "in conclusion",
    "basically",
    "essentially",
    "actually",
    "simply",
    "really",
    "very",
    "comprehensive",
    "robust",
    "seamless",
    "seamlessly",
    "leverage",
    "utilize",
    "delve",
    "it seems that",
    "could potentially",
    "might potentially",
    "i hope this helps",
    "let me know if",
    "great question",
)

FENCE_RE = re.compile(r"^\s*(```|~~~)")
HEADING_RE = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
BULLET_RE = re.compile(r"^\s*([-*+]|\d+[.)])\s+")
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`]*`")
LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")
URL_RE = re.compile(r"https?://\S+")
SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+")
WORD_RE = re.compile(r"[A-Za-z0-9][\w'/-]*")
TLDR_HEADINGS = ("tl;dr", "tldr", "summary")


@dataclass
class Section:
    heading: str
    level: int
    lines: list[str] = field(default_factory=list)


def _normalize(line: str) -> str:
    line = INLINE_CODE_RE.sub("CODE", line)
    line = LINK_RE.sub(r"\1", line)
    return URL_RE.sub("URL", line)


def _words(text: str) -> int:
    return len(WORD_RE.findall(text))


def parse_sections(text: str) -> list[Section]:
    """Split text into heading-delimited sections; drop HTML comments and fenced code."""
    text = HTML_COMMENT_RE.sub("", text)
    sections = [Section(heading="", level=0)]
    in_fence = False
    for raw in text.splitlines():
        if FENCE_RE.match(raw):
            if not in_fence:
                sections[-1].lines.append("")
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = HEADING_RE.match(raw)
        if match:
            sections.append(Section(heading=match.group(2), level=len(match.group(1))))
            continue
        sections[-1].lines.append(raw)
    return sections


def _matches(heading: str, names: tuple[str, ...]) -> bool:
    key = re.sub(r"[^a-z;/ ]", "", heading.lower()).strip()
    return any(key == name or key.startswith(name + " ") for name in names)


def _has_content(sections: list[Section], index: int) -> bool:
    """A heading has content when it or any nested subsection has non-blank lines."""
    level = sections[index].level
    for section in sections[index:]:
        if section is not sections[index] and section.level <= level:
            break
        if any(line.strip() for line in section.lines):
            return True
    return False


def analyze(text: str, kind: str, title: str | None = None) -> dict:
    budget = BUDGETS[kind]
    sections = parse_sections(text)

    counted = [_normalize(line) for section in sections for line in section.lines]
    prose_lines = [line for line in counted if line.strip()]
    words = sum(_words(line) for line in prose_lines)
    bullets = sum(1 for line in prose_lines if BULLET_RE.match(line))

    long_sentences = []
    for line in prose_lines:
        body = BULLET_RE.sub("", line).strip()
        for sentence in SENTENCE_SPLIT_RE.split(body):
            count = _words(sentence)
            if count > LONG_SENTENCE_WORDS:
                long_sentences.append({"words": count, "text": sentence[:120]})

    filler_hits: dict[str, int] = {}
    lowered = " ".join(prose_lines).lower()
    for phrase in FILLER:
        hits = len(re.findall(r"(?<![\w-])" + re.escape(phrase) + r"(?![\w-])", lowered))
        if hits:
            filler_hits[phrase] = hits

    empty_sections = [
        section.heading
        for index, section in enumerate(sections)
        if section.level and not _has_content(sections, index)
    ]

    warnings: list[str] = []
    if budget.max_words is not None and words > budget.max_words:
        warnings.append(f"words {words} > budget {budget.max_words}")
    if budget.max_lines is not None and len(prose_lines) > budget.max_lines:
        warnings.append(f"lines {len(prose_lines)} > budget {budget.max_lines}")
    if title is not None and budget.max_title_chars is not None:
        if len(title) > budget.max_title_chars:
            warnings.append(f"title {len(title)} chars > budget {budget.max_title_chars}")
    for section in sections:
        if section.level and _matches(section.heading, budget.forbidden_sections):
            warnings.append(f"remove section: {section.heading}")
    for name in budget.required_sections:
        aliases = TLDR_HEADINGS if name == "tl;dr" else (name,)
        if not any(s.level and _matches(s.heading, aliases) for s in sections):
            warnings.append(f"missing section: {name}")
    if budget.tldr_max_words is not None:
        for section in sections:
            if section.level and _matches(section.heading, TLDR_HEADINGS):
                tldr_words = sum(_words(_normalize(line)) for line in section.lines)
                if tldr_words > budget.tldr_max_words:
                    warnings.append(
                        f"TL;DR words {tldr_words} > budget {budget.tldr_max_words}"
                    )
                break
    if long_sentences:
        warnings.append(f"{len(long_sentences)} sentence(s) over {LONG_SENTENCE_WORDS} words")
    if filler_hits:
        warnings.append("filler: " + ", ".join(sorted(filler_hits)))
    if empty_sections:
        warnings.append("empty sections: " + ", ".join(empty_sections))

    return {
        "kind": kind,
        "words": words,
        "lines": len(prose_lines),
        "bullets": bullets,
        "title_chars": len(title) if title is not None else None,
        "long_sentences": long_sentences,
        "filler": filler_hits,
        "empty_sections": empty_sections,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("path", nargs="?", default="-", help="Markdown file, or - for stdin")
    parser.add_argument("--kind", choices=sorted(BUDGETS), default="generic")
    parser.add_argument("--title", help="Title to check against the kind's title budget")
    parser.add_argument("--strict", action="store_true", help="Exit 1 when warnings exist")
    args = parser.parse_args(argv)

    try:
        text = sys.stdin.read() if args.path == "-" else Path(args.path).read_text()
    except OSError as error:
        print(f"error: cannot read {args.path}: {error}", file=sys.stderr)
        return 2

    report = analyze(text, args.kind, args.title)
    print(json.dumps(report, indent=2))
    return 1 if args.strict and report["warnings"] else 0


if __name__ == "__main__":
    sys.exit(main())
