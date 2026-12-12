#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Approach (Word tracked changes and comments written straight into the
# OOXML) follows the technical reference of the book-editor skill in
# https://github.com/lfurze/claude-skills, Copyright (c) 2025 Leon Furze.
# Code written for zee-dash-one/z-skills. See ../ATRIBUICOES.md.
"""Gera um .docx de revisão com controle de alterações e comentários do Word.

Entrada:
  - o texto (Markdown ou .txt extraído da prova);
  - um JSON de edições, uma por item do log de revisão:

    {
      "autor": "Revisão editorial",
      "edicoes": [
        {"id": "43", "original": "fecham o portão", "sugestao": "fecha o portão",
         "comentario": "Concordância: o sujeito é 'o portão'.", "gravidade": "alta"},
        {"id": "50", "original": "O vizinho que lhe mandou a foto",
         "comentario": "Vizinho e foto não aparecem antes. Preparar ou cortar."}
      ]
    }

  "sugestao" ausente ou null = só comentário; "" = exclusão; "ocorrencia"
  escolhe a N-ésima ocorrência do trecho no texto (padrão 1).

Saída: .docx que abre no Word, LibreOffice e Google Docs com cada troca como
alteração controlada (aceitar/rejeitar) e o motivo como comentário. O
controle de alterações fica ligado para as próximas edições do autor.

Uso:
    python3 build_review_docx.py --texto cap01.md --edicoes log.json --saida cap01-revisao.docx
Sem dependências: só biblioteca padrão.
"""

import argparse
import datetime as dt
import json
import re
import sys
import zipfile
from xml.sax.saxutils import escape

import textutil as tu

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def load_blocks(path):
    """Return a list of (kind, text) with kind in {"h1", "h2", "p"}."""
    raw = tu.read_raw(path)
    if not path.endswith(".md"):
        return [("p", p.text) for p in tu.paragraphs(raw, keep_headings=True)]
    blocks, buf = [], []

    def flush():
        if buf:
            text = re.sub(r"\s+", " ", " ".join(buf)).strip()
            if text:
                blocks.append(("p", text))
            buf.clear()

    for line in raw.splitlines():
        if not line.strip() or re.match(r"\s*(-{3,}|\*{3,})\s*$", line):
            flush()
            continue
        m = re.match(r"^(#{1,6})\s+(.*)", line)
        if m:
            flush()
            blocks.append(("h1" if len(m.group(1)) == 1 else "h2", tu.clean_markdown_line(m.group(2))))
            continue
        buf.append(tu.clean_markdown_line(line.strip()))
    flush()
    return blocks


def locate(blocks, edits):
    """Map each edit to (block index, start, end). Returns spans and misses."""
    spans = {i: [] for i in range(len(blocks))}
    misses = []
    for e in edits:
        target = re.sub(r"\s+", " ", e["original"]).strip()
        want = int(e.get("ocorrencia", 1))
        seen = 0
        hit = None
        for i, (_, text) in enumerate(blocks):
            start = 0
            while True:
                k = text.find(target, start)
                if k < 0:
                    break
                seen += 1
                if seen == want:
                    hit = (i, k, k + len(target))
                    break
                start = k + 1
            if hit:
                break
        if not hit:
            misses.append(e)
            continue
        i, a, b = hit
        if any(not (b <= s[0] or a >= s[1]) for s in spans[i]):
            print(f"aviso: edição {e.get('id')} sobrepõe outra; foi para o fim como nota",
                  file=sys.stderr)
            misses.append(e)
            continue
        spans[i].append((a, b, e))
    for i in spans:
        spans[i].sort(key=lambda s: s[0])
    return spans, misses


def run(text, rpr=""):
    return (f'<w:r>{rpr}<w:t xml:space="preserve">{escape(text)}</w:t></w:r>') if text else ""


class Ids:
    def __init__(self):
        self.n = 0

    def next(self):
        self.n += 1
        return self.n


def comment_text(e):
    parts = []
    if e.get("id"):
        parts.append(f"#{e['id']}")
    if e.get("gravidade"):
        parts.append(f"[{e['gravidade']}]")
    if e.get("categoria"):
        parts.append(f"{e['categoria']}:")
    parts.append(e.get("comentario") or "")
    return " ".join(p for p in parts if p).strip()


def build(blocks, spans, misses, author, date):
    ids = Ids()
    body, comments = [], []
    attrs = f'w:author="{escape(author)}" w:date="{date}"'

    def add_comment(e):
        cid = ids.next()
        comments.append(
            f'<w:comment w:id="{cid}" {attrs} w:initials="RE"><w:p><w:pPr><w:pStyle w:val="CommentText"/></w:pPr>'
            f'{run(comment_text(e))}</w:p></w:comment>')
        return cid

    for i, (kind, text) in enumerate(blocks):
        ppr = {"h1": '<w:pPr><w:pStyle w:val="Heading1"/></w:pPr>',
               "h2": '<w:pPr><w:pStyle w:val="Heading2"/></w:pPr>'}.get(kind, "")
        out, pos = [], 0
        for a, b, e in spans[i]:
            out.append(run(text[pos:a]))
            has_comment = bool(e.get("comentario"))
            cid = add_comment(e) if has_comment else None
            if cid:
                out.append(f'<w:commentRangeStart w:id="{cid}"/>')
            original = text[a:b]
            suggestion = e.get("sugestao")
            if suggestion is None:
                out.append(run(original))
            else:
                out.append(f'<w:del w:id="{ids.next()}" {attrs}><w:r><w:delText xml:space="preserve">'
                           f'{escape(original)}</w:delText></w:r></w:del>')
                if suggestion:
                    out.append(f'<w:ins w:id="{ids.next()}" {attrs}>{run(suggestion)}</w:ins>')
            if cid:
                out.append(f'<w:commentRangeEnd w:id="{cid}"/>'
                           f'<w:r><w:rPr><w:rStyle w:val="CommentReference"/></w:rPr>'
                           f'<w:commentReference w:id="{cid}"/></w:r>')
            pos = b
        out.append(run(text[pos:]))
        body.append(f"<w:p>{ppr}{''.join(out)}</w:p>")

    if misses:
        body.append('<w:p><w:pPr><w:pStyle w:val="Heading2"/></w:pPr>'
                    f'{run("Notas do revisor sem âncora no texto")}</w:p>')
        for e in misses:
            line = f"{comment_text(e)} (trecho: “{e['original']}”"
            if e.get("sugestao") is not None:
                line += f"; sugestão: “{e['sugestao']}”"
            body.append(f"<w:p>{run(line + ')')}</w:p>")

    document = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                f'<w:document xmlns:w="{W_NS}"><w:body>{"".join(body)}'
                '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
                '<w:pgMar w:top="1418" w:right="1418" w:bottom="1418" w:left="1418" '
                'w:header="709" w:footer="709" w:gutter="0"/></w:sectPr></w:body></w:document>')
    comments_xml = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                    f'<w:comments xmlns:w="{W_NS}">{"".join(comments)}</w:comments>')
    return document, comments_xml


CONTENT_TYPES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
<Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>
<Override PartName="/word/comments.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.comments+xml"/>
<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
</Types>"""

ROOT_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
</Relationships>"""

DOC_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>
<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/comments" Target="comments.xml"/>
</Relationships>"""

STYLES = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="{W_NS}">
<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Georgia" w:hAnsi="Georgia" w:cs="Georgia"/>
<w:sz w:val="24"/><w:lang w:val="pt-BR"/></w:rPr></w:rPrDefault>
<w:pPrDefault><w:pPr><w:spacing w:after="160" w:line="360" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>
<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style>
<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/>
<w:pPr><w:keepNext/><w:spacing w:before="360" w:after="240"/><w:outlineLvl w:val="0"/></w:pPr><w:rPr><w:b/><w:sz w:val="36"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/>
<w:pPr><w:keepNext/><w:spacing w:before="240" w:after="120"/><w:outlineLvl w:val="1"/></w:pPr><w:rPr><w:b/><w:sz w:val="28"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="CommentText"><w:name w:val="annotation text"/><w:basedOn w:val="Normal"/><w:rPr><w:sz w:val="20"/></w:rPr></w:style>
<w:style w:type="character" w:styleId="CommentReference"><w:name w:val="annotation reference"/><w:rPr><w:sz w:val="16"/></w:rPr></w:style>
</w:styles>"""

SETTINGS = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:settings xmlns:w="{W_NS}"><w:trackRevisions/><w:defaultTabStop w:val="709"/></w:settings>"""


def core_xml(title, date):
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
            'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
            f'<dc:title>{escape(title)}</dc:title><dc:language>pt-BR</dc:language>'
            f'<dcterms:created xsi:type="dcterms:W3CDTF">{date}</dcterms:created></cp:coreProperties>')


def write_docx(out_path, document, comments_xml, title, date):
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CONTENT_TYPES)
        z.writestr("_rels/.rels", ROOT_RELS)
        z.writestr("docProps/core.xml", core_xml(title, date))
        z.writestr("word/document.xml", document)
        z.writestr("word/_rels/document.xml.rels", DOC_RELS)
        z.writestr("word/styles.xml", STYLES)
        z.writestr("word/settings.xml", SETTINGS)
        z.writestr("word/comments.xml", comments_xml)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--texto", required=True)
    ap.add_argument("--edicoes", required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--titulo", default="Revisão editorial")
    args = ap.parse_args()
    with open(args.edicoes, encoding="utf-8") as f:
        data = json.load(f)
    edits = data["edicoes"] if isinstance(data, dict) else data
    author = data.get("autor", "Revisão editorial") if isinstance(data, dict) else "Revisão editorial"
    date = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    blocks = load_blocks(args.texto)
    spans, misses = locate(blocks, edits)
    document, comments_xml = build(blocks, spans, misses, author, date)
    write_docx(args.saida, document, comments_xml, args.titulo, date)
    placed = len(edits) - len(misses)
    print(f"{args.saida}: {placed} edições ancoradas, {len(misses)} sem âncora (listadas no fim).")
    for e in misses:
        print(f"  sem âncora: #{e.get('id', '?')} “{e['original'][:60]}”", file=sys.stderr)


if __name__ == "__main__":
    main()
