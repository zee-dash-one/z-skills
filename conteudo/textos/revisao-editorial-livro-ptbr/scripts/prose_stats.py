#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Derived from prose_stats.py in https://github.com/nuwrldnf8r/book_editor_skill
# Copyright (c) 2026 Gavin. Localized for Brazilian Portuguese by zee-dash-one.
# See ../ATRIBUICOES.md for the full MIT notice.
"""Estatísticas de prosa para revisão em pt-BR (sinal objetivo, não veredito).

Mede o que um editor de linha confere em ritmo, redundância e legibilidade:

  - palavras, frases, parágrafos, sílabas
  - Índice de Legibilidade de Flesch adaptado ao português brasileiro
    (Martins, Ghiraldelo, Nunes e Oliveira, 1996):
        ILF = 248,835 - 1,015 x (palavras/frase) - 84,6 x (sílabas/palavra)
  - distribuição e variação do tamanho das frases (ritmo)
  - frases mais longas (candidatas a quebrar)
  - palavras de conteúdo mais repetidas e ecos próximos (mesmo radical)
  - aberturas de frase repetidas ("Há...", "Esse...")
  - advérbios em -mente e intensificadores
  - expressões de enchimento e rodeio
  - fechos curtos de parágrafo (frase de efeito repetida)

Uso:
    python3 prose_stats.py ARQUIVO [ARQUIVO ...] [--paginas 4-9]
    cat capitulo.md | python3 prose_stats.py -
"""

import argparse
import re
import sys
from collections import Counter

import textutil as tu

STOPWORDS = set("""
a à às ao aos o os as um uma uns umas de do da dos das dum duma em no na nos nas
num numa por pelo pela pelos pelas para pra com sem sob sobre entre até após
e ou mas nem que se porque pois como quando onde enquanto embora caso também
já ainda só não sim muito muita muitos muitas pouco pouca mais menos tão tanto
eu tu ele ela nós vós eles elas você vocês me te lhe nos vos lhes se si mim ti
meu minha meus minhas teu tua seu sua seus suas nosso nossa dele dela deles delas
este esta estes estas esse essa esses essas aquele aquela aqueles aquelas isto
isso aquilo qual quais quem cujo cuja ser é são era eram foi foram será seria
estar está estão estava estavam esteve ter tem têm tinha tinham teve haver há
havia houve fazer faz fez pode podem poder deve devem vai vão ia iam
lá aqui ali aí então assim depois antes agora hoje sempre nunca cada todo toda
todos todas outro outra outros outras mesmo mesma mesmos mesmas
""".split())

FILLERS = [
    "o fato de que", "a nível de", "em nível de", "no sentido de", "vale ressaltar",
    "vale lembrar", "é importante destacar", "é importante ressaltar",
    "cabe ressaltar", "cabe destacar", "nos dias de hoje", "hoje em dia",
    "de certa forma", "de alguma forma", "por sua vez", "no que diz respeito",
    "ficar sabendo", "só que", "acontece que", "com certeza", "de fato",
    "basicamente", "na verdade", "um determinado", "uma determinada",
    "em questão", "o mesmo", "a mesma coisa",
]

INTENSIFIERS = [
    "bastante", "muito", "realmente", "justamente", "exatamente", "extremamente",
    "simplesmente", "praticamente", "totalmente", "absolutamente", "certamente",
    "verdadeiramente", "profundamente", "meio que", "um pouco", "talvez",
]

ECHO_WINDOW = 30

# Function words that read as an echo when repeated in one sentence.
ECHO_FUNCTION = ["também", "ainda", "então", "porém", "apenas", "exatamente",
                 "justamente", "mesmo", "mesma", "talvez", "sempre"]

# -mente words that are not adverbs of manner worth flagging.
NOT_MENTE = {"mente", "mentes", "demente", "clemente", "semente", "sementes",
             "veemente", "parente", "somente"}

VOWELS = "aeiouáéíóúâêôãõàüy"
STRONG = "aeoáéóâêôàíú"  # vowels that keep the syllable when followed by i/u


def syllables(word):
    """Estimate orthographic syllables of a Portuguese word.

    Each vowel group is one syllable, then split hiatus: a falling diphthong
    (a/e/o + unstressed i/u, ui, iu) and nasal ão/ãe/õe stay together; the u in
    que/qui/gue/gui/qua/gua is a glide; other vowel pairs (ea, oa, ia, ua...)
    split, which matches the separation used by Portuguese dictionaries
    (his-tó-ri-a, á-re-a). Error is around +-5% on running prose.
    """
    w = word.lower().replace("\u2010", "-")
    total = 0
    for part in w.split("-"):
        count = 0
        prev = ""
        prev_cons = ""
        for i, ch in enumerate(part):
            if ch not in VOWELS:
                prev = ""
                prev_cons = ch
                continue
            if not prev:
                if ch in "uü" and prev_cons in "qg" and i + 1 < len(part) and part[i + 1] in VOWELS:
                    prev = "glide"
                    continue
                count += 1
            elif prev == "glide":
                count += 1
            elif prev in STRONG and ch in "iu":
                pass  # falling diphthong: ai, ei, oi, au, eu, ou
            elif prev in "iu" and ch in "iu" and prev != ch:
                pass  # ui, iu
            elif prev in "ãõ" and ch in "oe":
                pass  # ão, ãe, õe
            else:
                count += 1  # hiatus
            prev = ch
        total += max(count, 1 if part else 0)
    return max(total, 1)


def flesch_ptbr(n_words, n_sentences, n_syllables):
    if not n_words or not n_sentences:
        return None
    return 248.835 - 1.015 * (n_words / n_sentences) - 84.6 * (n_syllables / n_words)


def flesch_band(score):
    # Faixas de Martins et al. (1996) para o português.
    if score >= 75:
        return "muito fácil"
    if score >= 50:
        return "fácil"
    if score >= 25:
        return "difícil"
    return "muito difícil"


def fold(word):
    """Lowercase and drop accents, so alemão and Alemanha share a stem."""
    table = str.maketrans("áàâãéêíóôõúüç", "aaaaeeiooouuc")
    return word.lower().translate(table)


def stem(word):
    return fold(word)[:5]


def analyse(paras):
    sents = []  # (paragraph, sentence)
    for p in paras:
        for s in tu.sentences(p.text):
            sents.append((p, s))
    all_words = [w for p in paras for w in tu.words(p.text)]
    s_lens = [len(tu.words(s)) for _, s in sents if tu.words(s)]
    n_syl = sum(syllables(w) for w in all_words)
    return sents, all_words, s_lens, n_syl


def report(path, paras):
    sents, all_words, s_lens, n_syl = analyse(paras)
    n_words = len(all_words)
    print(f"\n=== {path} ===")
    print(f"palavras: {n_words}   frases: {len(s_lens)}   parágrafos: {len(paras)}   "
          f"sílabas (estimadas): {n_syl}")
    if not s_lens:
        print("(nenhuma prosa encontrada)")
        return

    score = flesch_ptbr(n_words, len(s_lens), n_syl)
    print(f"\nLEGIBILIDADE (Flesch adaptado, Martins et al. 1996): {score:.1f} "
          f"({flesch_band(score)})")
    print(f"  {n_words / len(s_lens):.1f} palavras/frase, {n_syl / n_words:.2f} sílabas/palavra")

    mean = sum(s_lens) / len(s_lens)
    sd = (sum((x - mean) ** 2 for x in s_lens) / len(s_lens)) ** 0.5
    print("\nTAMANHO DAS FRASES (palavras):")
    print(f"  média {mean:.1f}, desvio {sd:.1f}, menor {min(s_lens)}, maior {max(s_lens)}")
    print("  >> variação BAIXA: ritmo pode estar monótono." if sd < 5
          else "  >> variação saudável.")
    buckets = Counter()
    for n in s_lens:
        buckets["1-8 (curta)" if n <= 8 else "9-18 (média)" if n <= 18
                else "19-30 (longa)" if n <= 30 else "31+ (muito longa)"] += 1
    for k in ["1-8 (curta)", "9-18 (média)", "19-30 (longa)", "31+ (muito longa)"]:
        print(f"    {k:18} {buckets.get(k, 0)}")

    # Opening line: first declarative sentence of the first real paragraph
    # (skips titles and question headings).
    first = next((x for p, x in sents if x.endswith(".") and len(tu.sentences(p.text)) >= 2),
                 sents[0][1])
    print(f"\nABERTURA: a 1ª frase tem {len(tu.words(first))} palavras"
          + (" (longa para abrir; ver abertura-forte)" if len(tu.words(first)) > 20 else "")
          + f": {first[:90]}{'...' if len(first) > 90 else ''}")

    print("\nFRASES MAIS LONGAS (candidatas a quebrar):")
    for p, s in sorted(sents, key=lambda x: len(tu.words(x[1])), reverse=True)[:5]:
        print(f"  [{len(tu.words(s))}p] {p.where()}: {s[:110]}{'...' if len(s) > 110 else ''}")

    content = [w.lower() for w in all_words if w.lower() not in STOPWORDS and len(w) > 3]
    common = [(w, c) for w, c in Counter(content).most_common(15) if c > 2]
    print("\nPALAVRAS MAIS REPETIDAS (conferir repetição involuntária):")
    print("  " + (", ".join(f"{w} ({c})" for w, c in common) if common else "nada notável."))

    print(f"\nECOS PRÓXIMOS (mesmo radical a menos de {ECHO_WINDOW} palavras):")
    echoes = []
    for p in paras:
        ws = [w for w in tu.words(p.text)]
        for i, w in enumerate(ws):
            if len(w) < 5 or w.lower() in STOPWORDS:
                continue
            for j in range(i + 1, min(i + ECHO_WINDOW, len(ws))):
                v = ws[j]
                if len(v) >= 5 and v.lower() not in STOPWORDS and (
                        stem(v) == stem(w) or 0 < fold(v).find(fold(w)[:5]) <= 2):
                    echoes.append((p.where(), w, v))
                    break
    for p in paras:
        for s in tu.sentences(p.text):
            low = [x.lower() for x in tu.words(s)]
            for fw in ECHO_FUNCTION:
                if low.count(fw) >= 2:
                    echoes.append((p.where(), fw, fw))
    seen = set()
    for where, w, v in echoes:
        key = (where, stem(w))
        if key in seen:
            continue
        seen.add(key)
        print(f"  {where}: “{w}” … “{v}”")
    if not echoes:
        print("  nenhum.")

    print("\nABERTURAS DE FRASE REPETIDAS (3+ vezes, sem artigos):")
    openers = Counter()
    where_open = {}
    for p, s in sents:
        ws = tu.words(s)
        if ws and ws[0] not in ("A", "O", "As", "Os", "E"):
            k = ws[0]
            openers[k] += 1
            where_open.setdefault(k, []).append(p.where().split(",")[0] + f", §{p.number}")
    rep = [(k, c) for k, c in openers.most_common() if c >= 3]
    for k, c in rep:
        print(f"  “{k}…” x{c}: {', '.join(where_open[k][:6])}")
    if not rep:
        print("  nenhuma.")

    advs = [w for w in all_words if w.lower().endswith("mente") and w.lower() not in NOT_MENTE]
    per1000 = len(advs) / n_words * 1000
    print(f"\nADVÉRBIOS EM -MENTE: {len(advs)} ({per1000:.1f} por mil palavras)"
          + (": " + ", ".join(sorted(set(a.lower() for a in advs))) if advs else ""))
    if per1000 > 12:
        print("  >> densidade alta: veja se um verbo mais preciso dispensa o advérbio.")

    low = " ".join(p.text for p in paras).lower()
    inten = [(t, len(re.findall(rf"\b{re.escape(t)}\b", low))) for t in INTENSIFIERS]
    inten = [(t, c) for t, c in inten if c]
    print("\nINTENSIFICADORES E RESSALVAS: " +
          (", ".join(f"{t} x{c}" for t, c in inten) if inten else "nenhum."))

    print("\nENCHIMENTO E RODEIO:")
    found = []
    for t in FILLERS:
        for p in paras:
            if re.search(rf"\b{re.escape(t)}\b", p.text.lower()):
                found.append((t, p.where()))
    for t, where in found:
        print(f"  “{t}” em {where}")
    if not found:
        print("  nada encontrado.")

    closers = []
    for p in paras:
        ss = tu.sentences(p.text)
        if len(ss) >= 3 and len(tu.words(ss[-1])) <= 8:
            closers.append((p.where(), ss[-1]))
    print(f"\nFECHOS CURTOS DE PARÁGRAFO (≤8 palavras após 3+ frases): {len(closers)}")
    for where, s in closers:
        print(f"  {where}: {s}")
    if len(closers) >= 3:
        print("  >> repetido vira marca (fecho de uma linha). Mantenha só os que pesam.")

    print(f"\nPARÁGRAFOS: média de {len(s_lens) / len(paras):.1f} frases.")
    print("\n(Números são sinal, não veredito. Quem decide é a leitura.)")


def main():
    ap = tu.common_args(argparse.ArgumentParser(description=__doc__.splitlines()[0]))
    args = ap.parse_args()
    keep = tu.page_filter(args.paginas)
    for path in args.files:
        try:
            raw = tu.read_raw(path)
        except FileNotFoundError:
            print(f"ERRO: arquivo não encontrado: {path}")
            sys.exit(2)
        paras = [p for p in tu.paragraphs(raw) if keep(p.page) and not tu.is_reference(p)]
        report(path, paras)


if __name__ == "__main__":
    main()
