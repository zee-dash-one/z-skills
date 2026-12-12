#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Shared text loading for the pt-BR editorial scripts.

Reads Markdown or plain text (including `pdftotext` output of a typeset proof),
removes Markdown noise and proof page markers, joins words split by line-end
hyphenation and returns paragraphs with a stable location (page and line), so
every script reports the same positions.

Zero dependencies: standard library only.
"""

import re
import sys

# Page markers produced by our proof extraction ("=====PAGINA 4=====") or the
# form feed that pdftotext writes between pages.
PAGE_MARKER = re.compile(r"^=+\s*P[AÁ]GINA\s+(\d+)\s*=+\s*$", re.I)

# Hyphen-like characters a typesetter may leave at the end of a line.
# U+002D hyphen-minus, U+2010 hyphen, U+00AD soft hyphen.
LINE_END_HYPHEN = "-\u2010\u00ad"

LETTER = "A-Za-zÀ-ÖØ-öø-ÿ"
WORD_RE = re.compile(rf"[{LETTER}]+(?:[-\u2010][{LETTER}]+)*")


class Paragraph:
    """One paragraph of prose with where it starts in the source file."""

    __slots__ = ("text", "line", "page", "number")

    def __init__(self, text, line, page, number):
        self.text = text
        self.line = line
        self.page = page
        self.number = number

    def where(self):
        loc = f"linha {self.line}"
        if self.page:
            loc = f"p. {self.page}, " + loc
        return loc + f", §{self.number}"


def read_raw(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def raw_lines(raw):
    """Yield (line_number, page, text) for every source line.

    Pages come from "=====PAGINA N=====" markers or from form feeds (\\f),
    which pdftotext writes at the start of each new page.
    """
    page = "1" if "\f" in raw else None
    for n, line in enumerate(raw.replace("\r\n", "\n").split("\n"), 1):
        while line.startswith("\f"):
            page = str(int(page) + 1)
            line = line[1:]
        m = PAGE_MARKER.match(line.strip())
        if m:
            page = m.group(1)
            continue
        yield n, page, line


def clean_markdown_line(line):
    """Strip Markdown and HTML noise but keep the words."""
    line = re.sub(r"<sup>.*?</sup>", "", line)          # footnote markers
    line = re.sub(r"<(https?://[^>]+)>", r"\1", line)    # autolinks -> URL
    line = re.sub(r"<[^>]+>", "", line)                  # other HTML tags
    line = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", line)  # links -> text
    line = re.sub(r"^\s*>\s?", "", line)                 # blockquote marker
    line = re.sub(r"^\s*([-*+]|\d+\.)\s+", "", line)     # list markers
    line = re.sub(r"[*_`|]", "", line)                   # emphasis
    return line


def paragraphs(raw, keep_headings=False):
    """Split text into Paragraph objects.

    A new paragraph starts at a blank line, at an indented line (typeset
    proofs indent paragraphs instead of leaving blank lines) or after a
    heading. Folios (lines with only a page number) are skipped, and a
    paragraph that continues on the next page is kept whole. Words hyphenated
    at the end of a line are joined back together.
    """
    lines = [(n, page, line) for n, page, line in raw_lines(raw)
             if not re.fullmatch(r"\s*\d{1,4}\s*", line)]
    out = []
    buf, start_line, start_page = [], None, None
    pending_break = False

    def flush():
        nonlocal buf, start_line, start_page
        text = re.sub(r"\s+", " ", " ".join(buf)).strip()
        if text:
            out.append(Paragraph(text, start_line, start_page, len(out) + 1))
        buf, start_line, start_page = [], None, None

    def next_content(i):
        for j in range(i + 1, len(lines)):
            if lines[j][2].strip():
                return lines[j][2].strip()
        return ""

    for i, (n, page, line) in enumerate(lines):
        stripped = line.strip()
        if not stripped:
            pending_break = True
            continue
        text = clean_markdown_line(stripped)
        joined_hyphen = bool(buf) and buf[-1][-1:] in LINE_END_HYPHEN and text[:1].islower()
        continues = bool(buf) and (joined_hyphen or (
            text[:1].islower() and buf[-1][-1:] not in ".!?:…”\""))
        if pending_break and not continues:
            flush()
        pending_break = False
        if re.match(r"\s*#", line):
            flush()
            if keep_headings:
                buf, start_line, start_page = [re.sub(r"^#+\s*", "", stripped)], n, page
                flush()
            continue
        if re.match(r"\s*(-{3,}|\*{3,}|_{3,})\s*$", line):
            flush()
            continue
        if re.match(r"^\s{2,}\S", line) and buf and not continues:
            flush()
        # Proof headings: a short line without final punctuation, standing
        # alone, followed by a capitalised line.
        if (not buf and len(text) <= 60 and text[-1:] not in ".!?:;,…\u2010-"
                and next_content(i)[:1].isupper()):
            if keep_headings:
                out.append(Paragraph(text, n, page, len(out) + 1))
            continue
        if joined_hyphen:
            # "estatísti-" + "ca" -> "estatística".
            buf[-1] = buf[-1][:-1] + text
            continue
        if not buf:
            start_line, start_page = n, page
        buf.append(text)
    flush()
    return out


def words(text):
    return WORD_RE.findall(text)


# Abbreviations that end with a full stop but do not end a sentence.
ABBREVIATIONS = {
    "sr", "sra", "srta", "dr", "dra", "prof", "profa", "n", "nº", "p", "pp",
    "ex", "etc", "cap", "caps", "fig", "tab", "vol", "ed", "org", "orgs",
    "art", "inc", "av", "r", "jan", "fev", "mar", "abr", "mai", "jun", "jul",
    "ago", "set", "out", "nov", "dez", "séc", "aprox", "obs", "cf", "op", "cit",
}


def sentences(text):
    """Split a paragraph into sentences (pt-BR heuristics)."""
    flat = re.sub(r"\s+", " ", text).strip()
    # Footnote calls glued to the full stop in proofs: "vendas.2 Quem".
    flat = re.sub(r"(?<=[.!?…])\d{1,2}(?=\s)", "", flat)
    if not flat:
        return []
    parts = re.split(
        r"(?:(?<=[.!?…])|(?<=[.!?…][\"”’)]))\s+(?=[\"“‘(—–\-]?\s?[A-ZÀ-Ú0-9])", flat)
    merged = []
    for part in parts:
        if merged:
            prev_word = re.findall(r"(\S+)\.$", merged[-1])
            if prev_word and prev_word[0].lower().strip("(") in ABBREVIATIONS:
                merged[-1] += " " + part
                continue
        merged.append(part)
    return [s.strip() for s in merged if s.strip()]


def page_filter(spec):
    """Return a predicate for a page range like "4-9" or "4,6,8"; None = all."""
    if not spec:
        return lambda page: True
    wanted = set()
    for part in spec.split(","):
        if "-" in part:
            lo, hi = part.split("-", 1)
            wanted.update(str(p) for p in range(int(lo), int(hi) + 1))
        else:
            wanted.add(part.strip())
    return lambda page: page in wanted


def common_args(parser):
    parser.add_argument("files", nargs="+", help="Markdown or .txt files ('-' = stdin)")
    parser.add_argument("--paginas", help="only these proof pages, e.g. 4-9")
    return parser


def is_reference(paragraph):
    """True for bibliography entries, which the prose checks should skip."""
    t = paragraph.text
    return bool(re.search(r"https?://|Disponível em|Acesso em|consultadas? em", t))
