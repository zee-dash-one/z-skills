#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Derived from check_tells.py in https://github.com/nuwrldnf8r/book_editor_skill
# Copyright (c) 2026 Gavin. Localized for Brazilian Portuguese by zee-dash-one:
# the pattern catalog now follows our humanizacao-textual skill.
# See ../ATRIBUICOES.md for the full MIT notice.
"""Varredura de marcas de escrita de IA em pt-BR (catálogo da humanizacao-textual).

Níveis, do mais forte para o mais fraco, na ordem do catálogo:

  RESÍDUO (falha, exit 1): sobra de chat ou de modelo que nunca vai para o
    leitor ("Espero que ajude", "[inserir", "lorem ipsum", "--" como travessão).
  FORTE  (um basta para agir): contraste "não é X, é Y"; "não apenas X, mas
    também Y"; rodeio antes do ponto; exagero promocional; conclusão ou
    abertura em molde; fecho de uma linha repetido.
  MÉDIO: travessão como conector na narração; markdown ou emoji decorativo;
    vocabulário genérico de IA; oficialês e gerundismo; autoridade vaga e
    ressalva empilhada; tríade (só contagem).
  FRACO (só pesa com companhia): passiva sem agente, anúncio em vez de
    mostrar, verbos de percepção (filtro).

Diferenças de propósito em relação ao original em inglês: aspas curvas “ ” são
a norma tipográfica brasileira e não contam como marca; o travessão que abre
fala de personagem é correto e só o travessão no meio da narração é marcado.
Trechos entre aspas e citações em bloco são ignorados (não se mexe em citação).

Uso:
    python3 check_tells.py ARQUIVO [...] [--paginas 4-9] [--falhar-forte]
Exit 0 = sem resíduo. 1 = resíduo (ou marca forte, com --falhar-forte).
"""

import argparse
import re
import sys

import textutil as tu

I = re.I

RESIDUE_SPEECH = {
    # Checked outside quotes only: a character may say "espero que ajude".
    "resíduo de chat": re.compile(
        r"(espero que (isso )?(ajude|tenha ajudado)|claro[!,]? aqui (está|estão)|"
        r"como (um )?modelo de linguagem|como uma (ia|inteligência artificial)|"
        r"posso ajudar em mais alguma|fico à disposição para)", I),
}

RESIDUE_RAW = {
    "marcador de modelo": re.compile(
        r"(\[(?i:inserir|insira|adicionar|nome|exemplo|todo|xx+)[^\]]*\]|(?i:\blorem ipsum\b)|"
        r"\bTODO\b|\bXX/XX\b|\{\{[^}]*\}\})"),  # TODO is case-sensitive: "todo" is Portuguese
    "hífen duplo como travessão": re.compile(r"(?<=\s)--(?=\s)|\w--\w"),
}

STRONG = {
    "1 contraste não-X-é-Y": re.compile(
        r"(\bnão (é|são|era|eram|foi|se trata de) [^.!?;]{1,60}[,;:] ?(é|são|era|eram|foi|mas)\b|"
        r"\bnão (é|são|era|foi) [^.!?]{1,50}\. (É|São|Era|Foi)\b)", I),
    "1 não apenas X, mas também Y": re.compile(
        r"\bnão (apenas|só|somente)\b[^.!?]{1,90}\bmas (também|sim)\b", I),
    "3 rodeio antes do ponto": re.compile(
        r"\b(a verdade é que|e aqui está o ponto|o ponto é:|a questão é que|"
        r"vamos combinar|sejamos honestos|deixa eu te contar|"
        r"o que (pouca gente|ninguém) (sabe|percebe|conta)|"
        r"e sabe o que mais|spoiler:)", I),
    "4 exagero / significância inflada": re.compile(
        r"\b(revolucionári[oa]s?|divisor(es)? de águas|crucia(l|is)|game.?changer|"
        r"disruptiv[oa]s?|sem precedentes|transformador(a|es|as)?|mudar o jogo|"
        r"virada de chave|um verdadeiro marco|desempenha um papel (fundamental|crucial|essencial))\b", I),
    "5 conclusão ou abertura em molde": re.compile(
        r"(\bem (resumo|suma)\b|\bdiante do exposto\b|\bconclui-se que\b|"
        r"\bdessa forma, fica claro\b|\bneste (post|artigo|capítulo|livro|texto),? "
        r"(vamos|você vai|veremos|exploraremos)|\bao final deste (capítulo|livro|texto)\b)", I),
}

MEDIUM = {
    # Em dash mid-line, or a spaced en dash used as a dash. An unspaced en
    # dash between numbers (p. 4–9, 2019–2020) is a correct range.
    "7 travessão como conector": re.compile(r"(?<=\S)\s*—\s*(?=\S)|(?<=\S)\s+–\s+(?=\S)"),
    "8 markdown/emoji decorativo": re.compile(
        r"(\*\*[^*]+\*\*|[\U0001F300-\U0001FAFF\u2600-\u27BF])"),
    "9 vocabulário genérico de IA": re.compile(
        r"\b(cenário atual|jornada|potencializa\w*|alavanca\w*|ecossistema|"
        r"robust[oa]s?|insights?|sinergia|empodera\w*|ressignifica\w*|"
        r"mergulh\w+ (fundo|profundo)|desbloque\w+|navegar (por|n[oa]s?) (desafios|complexidade)|"
        r"tapeçaria|paradigma|catalisador\w*|multifacetad\w+|holístic\w+|"
        r"intrínsec\w+|no mundo de hoje|nos dias de hoje|cada vez mais)\b", I),
    "9 oficialês": re.compile(
        r"\b(outrossim|destarte|no tocante a|supracitad\w+|o referido|a referida|"
        r"um determinado|uma determinada|em questão)\b", I),
    "9 gerundismo": re.compile(
        r"\b(vou|vai|vamos|vão|irei|iremos|vai estar|estarei|estaremos)\s+estar\s+\w+ndo\b", I),
    "10 autoridade vaga": re.compile(
        r"\b(especialistas (dizem|afirmam|apontam|garantem)|estudos (mostram|indicam|apontam|comprovam)|"
        r"segundo pesquisas|pesquisas (mostram|indicam|apontam)|a ciência (diz|comprova))\b", I),
    "10 ressalva empilhada": re.compile(
        r"\b(talvez (possa|pudesse|seja possível)|pode-se dizer que|de certa forma|"
        r"em certa medida|de alguma maneira|até certo ponto)\b", I),
}

WEAK = {
    "passiva sem agente": re.compile(
        r"\b(é sabido que|sabe-se que|foi (decidido|definido|feito) que|"
        r"acredita-se que|percebe-se que|nota-se que)\b", I),
    "anúncio em vez de mostrar": re.compile(
        r"\b(há espaço para uma surpresa|uma surpresa (menos )?óbvia|"
        r"e é aí que (entra|mora)|aqui vem a parte (interessante|curiosa)|"
        r"o mais interessante é que|o curioso é que)\b", I),
}

FILTER_VERBS = re.compile(
    r"\b(percebeu|percebi|notou|notei|reparou|reparei|sentiu|senti|viu que|vi que|"
    r"ouviu|ouvi|se deu conta|me dei conta|observou|observei)\b", I)

TRIAD = re.compile(r"\b[\wÀ-ÿ]+(?: [\wÀ-ÿ]+){0,2}, [\wÀ-ÿ]+(?: [\wÀ-ÿ]+){0,2},? e [\wÀ-ÿ]+(?: [\wÀ-ÿ]+){0,2}\b")


def strip_quoted(text):
    """Blank out quoted speech and citations: we never rewrite them."""
    return re.sub(r"“[^”]*”|\"[^\"]*\"|«[^»]*»", lambda m: " " * len(m.group()), text)


def is_dialogue(text):
    return bool(re.match(r"^\s*[—–]\s?", text))


def scan(paras):
    hits = {"RESÍDUO": [], "FORTE": [], "MÉDIO": [], "FRACO": []}
    filters = 0
    triads = []
    for p in paras:
        text = p.text
        for label, pat in RESIDUE_RAW.items():
            for m in pat.finditer(text):
                hits["RESÍDUO"].append((p.where(), label, m.group()))
        body = strip_quoted(text)
        for label, pat in RESIDUE_SPEECH.items():
            for m in pat.finditer(body):
                hits["RESÍDUO"].append((p.where(), label, m.group()))
        if is_dialogue(body):
            # The opening dash of a dialogue line is correct pt-BR; drop it.
            body = re.sub(r"^\s*[—–]\s?", "", body)
        for level, table in (("FORTE", STRONG), ("MÉDIO", MEDIUM), ("FRACO", WEAK)):
            for label, pat in table.items():
                if label.startswith("7") and is_dialogue(text):
                    # In dialogue the dash also separates speech from the
                    # narrator's tag ("— Vamos — disse ela."): correct usage.
                    continue
                for m in pat.finditer(body):
                    hits[level].append((p.where(), label, m.group().strip()))
        filters += len(FILTER_VERBS.findall(body))
        triads += [(p.where(), m.group()) for m in TRIAD.finditer(body)]

    # Item 2 of the catalog: one-line closers. A single one can be a choice;
    # three or more in the same text become a tic.
    closers = []
    for p in paras:
        ss = tu.sentences(p.text)
        if len(ss) >= 3 and len(tu.words(ss[-1])) <= 8:
            closers.append((p.where(), ss[-1]))
    if len(closers) >= 3:
        for where, s in closers:
            hits["FORTE"].append((where, "2 fecho de uma linha (repetido)", s))
    elif closers:
        for where, s in closers:
            hits["FRACO"].append((where, "2 fecho de uma linha (isolado)", s))

    # Repeated paragraph openers (weak tell).
    openers = {}
    for p in paras:
        ws = tu.words(p.text)
        if ws:
            openers.setdefault(ws[0], []).append(p.where())
    for w, wheres in openers.items():
        if len(wheres) >= 3 and w not in ("A", "O", "As", "Os"):
            hits["FRACO"].append((", ".join(wheres[:4]), "abertura de parágrafo repetida", w))
    return hits, filters, triads


def report(path, hits, filters, triads, n_words):
    print(f"\n=== {path} ===")
    for level in ("RESÍDUO", "FORTE", "MÉDIO", "FRACO"):
        items = hits[level]
        print(f"\n{level} ({len(items)})" + (":" if items else ": nenhum."))
        for where, label, ctx in items:
            print(f"  {where}: {label}\n      > {ctx[:100]}")
    per1000 = len(triads) / n_words * 1000 if n_words else 0
    print(f"\nTRÍADES “X, Y e Z”: {len(triads)} ({per1000:.1f} por mil palavras). "
          "Confira se alguma é paralelismo forçado (item 6).")
    print(f"VERBOS DE PERCEPÇÃO (percebeu, notou, sentiu...): {filters}. "
          "Muitos indicam narrador distante (ficção e memória).")


def main():
    ap = tu.common_args(argparse.ArgumentParser(description=__doc__.splitlines()[0]))
    ap.add_argument("--falhar-forte", action="store_true", help="exit 1 on strong tells too")
    args = ap.parse_args()
    keep = tu.page_filter(args.paginas)
    total = {"RESÍDUO": 0, "FORTE": 0, "MÉDIO": 0, "FRACO": 0}
    for path in args.files:
        try:
            raw = tu.read_raw(path)
        except FileNotFoundError:
            print(f"ERRO: arquivo não encontrado: {path}")
            sys.exit(2)
        paras = [p for p in tu.paragraphs(raw) if keep(p.page) and not tu.is_reference(p)]
        hits, filters, triads = scan(paras)
        n_words = sum(len(tu.words(p.text)) for p in paras)
        report(path, hits, filters, triads, n_words)
        for k in total:
            total[k] += len(hits[k])
    print("\n" + "-" * 50)
    print("TOTAL: " + ", ".join(f"{v} {k.lower()}" for k, v in total.items()))
    if total["RESÍDUO"] or (args.falhar_forte and total["FORTE"]):
        print("RESULTADO: NÃO ENTREGAR. Corrija e rode de novo.")
        sys.exit(1)
    print("RESULTADO: sem resíduo. Revise as marcas com critério e siga para a humanizacao-textual.")


if __name__ == "__main__":
    main()
