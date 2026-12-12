#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Original work for zee-dash-one/z-skills. See ../ATRIBUICOES.md.
"""Compara o texto-fonte (.md aprovado) com a prova (texto extraído do PDF).

Normaliza os dois lados (marcação, hifenização de fim de linha, chamadas de
nota, aspas e espaços) e compara frase a frase. Mostra:

  - frases que estão só na fonte (cortadas ou esquecidas na diagramação);
  - frases que estão só na prova (acrescentadas, resíduo de prova, versão antiga);
  - frases quase iguais (mudança de palavra), com a diferença marcada.

Uso:
    python3 compare_sources.py FONTE.md PROVA.txt [--paginas-prova 4-9]
Extraia a prova com: pdftotext -layout prova.pdf prova.txt (ou sem -layout).
"""

import argparse
import difflib
import re

import textutil as tu


def norm(s):
    s = s.replace("\u2010", "-").replace("\u00ad", "")
    s = re.sub(r"[“”\"]", '"', s)
    s = re.sub(r"[‘’']", "'", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def sentence_list(raw, keep):
    out = []
    for p in tu.paragraphs(raw, keep_headings=True):
        if keep(p.page):
            for s in tu.sentences(p.text):
                out.append((norm(s), p.where()))
    return out


def word_diff(a, b):
    sm = difflib.SequenceMatcher(None, a.split(), b.split())
    parts = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            parts.append(" ".join(a.split()[i1:i2]))
        else:
            if i2 > i1:
                parts.append("[-" + " ".join(a.split()[i1:i2]) + "-]")
            if j2 > j1:
                parts.append("{+" + " ".join(b.split()[j1:j2]) + "+}")
    return " ".join(parts)


def compare(src_raw, proof_raw, proof_pages=None):
    src = sentence_list(src_raw, tu.page_filter(None))
    prf = sentence_list(proof_raw, tu.page_filter(proof_pages))
    a = [s for s, _ in src]
    b = [s for s, _ in prf]
    only_src, only_prf, changed = [], [], []
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        left, right = list(range(i1, i2)), list(range(j1, j2))
        # Pair near-identical sentences inside a replaced block.
        for i in list(left):
            best, score = None, 0.0
            for j in right:
                r = difflib.SequenceMatcher(None, a[i], b[j]).ratio()
                if r > score:
                    best, score = j, r
            if best is not None and score >= 0.6:
                changed.append((src[i][1], prf[best][1], word_diff(a[i], b[best])))
                left.remove(i)
                right.remove(best)
        only_src += [src[i] for i in left]
        only_prf += [prf[j] for j in right]
    return only_src, only_prf, changed, len(a), len(b)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("fonte")
    ap.add_argument("prova")
    ap.add_argument("--paginas-prova", help="proof pages to compare, e.g. 4-9")
    args = ap.parse_args()
    only_src, only_prf, changed, na, nb = compare(
        tu.read_raw(args.fonte), tu.read_raw(args.prova), args.paginas_prova)
    print(f"fonte: {na} frases · prova: {nb} frases · iguais: {na - len(only_src) - len(changed)}")
    print(f"\nSÓ NA FONTE ({len(only_src)}): cortadas ou esquecidas na prova?")
    for s, where in only_src:
        print(f"  [{where}] {s[:140]}")
    print(f"\nSÓ NA PROVA ({len(only_prf)}): acréscimo, resíduo ou versão antiga?")
    for s, where in only_prf:
        print(f"  [{where}] {s[:140]}")
    print(f"\nMUDARAM ({len(changed)}): [-fonte-] {{+prova+}}")
    for w1, w2, d in changed:
        print(f"  [fonte {w1} | prova {w2}]\n      {d[:220]}")


if __name__ == "__main__":
    main()
