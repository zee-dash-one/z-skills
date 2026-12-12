#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Original work for zee-dash-one/z-skills (not derived from the upstream
# scripts). See ../ATRIBUICOES.md.
"""Copidesque e prova em pt-BR: varredura mecânica com regra e referência.

Cada achado traz a regra (seção de referencias/copidesque-ptbr.md ou
referencias/prova.md), o trecho e o local. É heurística: aponta onde olhar,
quem decide é o revisor. Nada é corrigido no arquivo.

Grupos:
  ortografia   Acordo Ortográfico de 2009 (acentos, trema, hífen)
  crase        casos certos de crase indevida ou faltando
  regência     chegar a, assistir a, implicar, preferir... a
  concordância verbos impessoais (haver, fazer), "a gente", meio/meia
  pronomes     "o mesmo" como pronome, "onde" sem lugar, colocação
  vícios       gerundismo, queísmo, dequeísmo, pleonasmo, "há ... atrás"
  números      milhar e decimal, R$, unidades, horas, datas, ordinais, %
  pontuação    espaço antes de pontuação, espaço duplo, aspas e reticências
               misturadas, travessão de diálogo
  prova        (--prova) hífen U+2010, hifenização em cascata, palavra
               partida entre páginas, resíduo de prova

Consistência de termos: --termos fardo/pacote loja/mercado mostra a contagem
de cada variante e os parágrafos em que as duas aparecem juntas.

Uso:
    python3 check_copyedit.py ARQUIVO [...] [--prova] [--paginas 4-9]
                              [--termos a/b c/d] [--ficcao]
Exit 0 sempre (achados são para leitura), 2 se o arquivo não existir.
"""

import argparse
import re
import sys
from collections import Counter

import textutil as tu

I = re.I
W = r"[A-Za-zÀ-ÖØ-öø-ÿ]"

# Acordo Ortográfico de 2009 (Decreto 6.583/2008): pre-reform spellings that
# are now wrong. wrong -> right.
AO_2009 = {
    "idéia": "ideia", "idéias": "ideias", "assembléia": "assembleia",
    "platéia": "plateia", "européia": "europeia", "européias": "europeias",
    "estréia": "estreia", "geléia": "geleia", "colméia": "colmeia",
    "jóia": "joia", "jóias": "joias", "heróico": "heroico", "heróica": "heroica",
    "paranóia": "paranoia", "bóia": "boia", "jibóia": "jiboia", "apóio": "apoio",
    "vôo": "voo", "vôos": "voos", "enjôo": "enjoo", "abençôo": "abençoo",
    "lêem": "leem", "vêem": "veem", "crêem": "creem", "dêem": "deem",
    "relêem": "releem", "prevêem": "preveem", "pára": "para", "pêlo": "pelo",
    "pêra": "pera", "pólo": "polo", "freqüente": "frequente",
    "freqüentes": "frequentes", "freqüência": "frequência",
    "conseqüência": "consequência", "conseqüências": "consequências",
    "cinqüenta": "cinquenta", "tranqüilo": "tranquilo", "tranqüila": "tranquila",
    "lingüiça": "linguiça", "agüentar": "aguentar", "seqüência": "sequência",
    "eloqüente": "eloquente", "bilíngüe": "bilíngue", "lingüística": "linguística",
    "feiúra": "feiura", "baiúca": "baiuca", "auto-estima": "autoestima",
    "auto-retrato": "autorretrato", "anti-social": "antissocial",
    "contra-regra": "contrarregra", "extra-oficial": "extraoficial",
    "infra-estrutura": "infraestrutura", "semi-árido": "semiárido",
    "micro-empresa": "microempresa", "co-autor": "coautor", "co-autora": "coautora",
    "dia-a-dia": "dia a dia", "fim-de-semana": "fim de semana",
    "microondas": "micro-ondas", "antiinflamatório": "anti-inflamatório",
    "autoobservação": "auto-observação", "benvindo": "bem-vindo",
    "bem vindo": "bem-vindo", "bem vinda": "bem-vinda", "subreitor": "sub-reitor",
    "ex aluno": "ex-aluno", "ex marido": "ex-marido", "ex mulher": "ex-mulher",
}

RULES = [
    # (group, regex, message, reference section)
    ("crase", r"\bà\s+(partir|pé|prazo|distância\b(?! de))", "sem crase: a partir, a pé, a prazo (a distância: crase só se determinada)", "crase"),
    ("crase", r"\bà\s+(ele|eles|você|vocês|mim|nós|esta|este|essa|esse|isso|isto|cada|qualquer|todos|todas)\b", "não há crase antes de pronome pessoal, demonstrativo este/esse, cada, qualquer, todos", "crase"),
    ("crase", rf"\bà\s+(?!mulher\b|colher\b){W}+(ar|er|ir)\b(?!\w)", "não há crase antes de verbo (confirme se é infinitivo)", "crase"),
    ("crase", r"\ba medida que\b", "locução: à medida que", "crase"),
    ("crase", r"(?<![\wÀ-ÿ] )\bas vezes\b(?! que| em que)", "locução adverbial: às vezes", "crase"),
    ("crase", r"\b(a|as)\s+\d{1,2}(h|\s?horas)\b", "hora determinada pede crase: às 9h, à 1h", "crase"),
    ("regência", r"\bcheg\w*\s+(n[ao]s?|em)\s+(?!(segunda|terça|quarta|quinta|sexta|sábado|domingo|hora|horário|dia|fim|véspera|manhã|tarde|noite|semana|mês|ano|data|prazo|momento|época)\b)", "chegar a (lugar), em registro cuidado; 'chegar em/na' é aceito na fala. Com tempo (na sexta, no fim do mês) está certo", "regencia"),
    ("regência", r"\bassist\w*\s+(o|a|os|as)\s+(filme|jogo|programa|aula|show|vídeo|série|novela|partida|espetáculo)", "assistir (ver) pede 'a': assistir ao filme", "regencia"),
    ("regência", r"\bimplic\w*\s+em\b", "implicar (acarretar) é transitivo direto: implica mudanças", "regencia"),
    ("regência", r"\bprefer\w*\s+[^.!?]{1,40}\bdo que\b", "preferir X a Y (não 'do que')", "regencia"),
    ("regência", r"\bprefer\w*\s+mais\b", "pleonasmo: preferir já contém 'mais'", "regencia"),
    ("regência", r"\bnamor\w*\s+com\b", "namorar alguém (transitivo direto)", "regencia"),
    ("regência", r"\bobedec\w*\s+(o|os)\b", "obedecer a", "regencia"),
    ("regência", r"\b(lembr|esquec)\w*\s+de\b(?<!-se de)", "registro formal: lembrar-se de / lembrar algo; 'lembrar de' é uso brasileiro aceito (avaliar o registro)", "regencia"),
    ("concordância", r"\bfazem\s+(\w+\s+){0,2}(anos|meses|dias|semanas|horas|minutos|séculos)\b", "fazer (tempo decorrido) é impessoal: faz dois anos", "concordancia"),
    ("concordância", r"\bhaviam\s+(muit[oa]s|pouc[oa]s|vári[oa]s|alguns|algumas|\d+|dois|duas|três|tantos|tantas)\b", "haver (existir) é impessoal: havia muitos", "concordancia"),
    ("concordância", r"\bexiste\s+(muitos|muitas|vários|várias|alguns|algumas|dois|duas|três|\d+)\b", "existir concorda: existem muitos", "concordancia"),
    ("concordância", r"\ba gente\s+(fomos|vamos|estamos|somos|temos|fizemos|podemos|queremos)\b", "'a gente' leva verbo na 3ª do singular", "concordancia"),
    ("concordância", r"\bmeia\s+(cansad|preocupad|nervos|trist|confus|desanimad|perdid)\w*", "advérbio não flexiona: meio cansada", "concordancia"),
    ("concordância", r"\bmenas\b", "menos é invariável", "concordancia"),
    ("concordância", r"\b(seje|esteje|sejem)\b", "seja, esteja, sejam", "concordancia"),
    ("pronomes", r"\b(o|a|os|as)\s+mesm[oa]s?\s+(é|são|foi|foram|está|estão|será|deve|devem|pode|podem|tem|têm|possui|possuem)\b", "'o mesmo' como pronome: use ele/ela ou repita o nome", "pronomes"),
    ("pronomes", r"\b(do|da|no|na|ao|à|pelo|pela)\s+mesm[oa]\s*[.,;]", "'o mesmo' como pronome: use ele/ela ou repita o nome", "pronomes"),
    ("pronomes", r"\b(momento|época|situação|caso|fase|período|ano|dia|semana|mês|livro|capítulo|texto|artigo|frase|lei|reunião|processo|contexto|conversa|pesquisa|relação|tempo|instante)\s*,?\s+onde\b", "'onde' só para lugar físico: em que, no qual", "pronomes"),
    ("pronomes", r"\baonde\s+(está|estão|fica|ficam|mora|moram|estava)\b", "aonde = a + onde (movimento); com estar/ficar use onde", "pronomes"),
    ("pronomes", r"(?:^|[.!?]\s+)(Me|Te|Lhe|Lhes)\s+\w", "próclise no início de frase: aceita na fala brasileira; em registro cuidado prefira ênclise (Diga-me)", "colocacao"),
    ("pronomes", r"\b(não|nunca|jamais|ninguém|nada|que|quem|onde|quando|se|já|sempre|também|talvez)\s+\w+-(me|te|se|lhe|nos|lhes|o|a|os|as)\b", "palavra atrativa pede próclise: não se sabe", "colocacao"),
    ("vícios", r"\b(vou|vai|vamos|vão|irei|iremos|vai estar|estarei|estaremos)\s+estar\s+\w+ndo\b", "gerundismo: vou enviar / enviarei", "vicios"),
    ("vícios", r"\b(certeza|necessidade|medo|dúvida|esperança|convicção|impressão|receio)\s+que\b", "queísmo: certeza de que (confira se 'que' não é pronome relativo)", "vicios"),
    ("vícios", r"\bapesar que\b", "queísmo: apesar de que", "vicios"),
    ("vícios", r"\b(disse|disseram|afirmou|afirmaram|acho|achou|pensa|penso|declarou|informou|explicou|garantiu|sabe|sei)\s+de que\b", "dequeísmo: disse que", "vicios"),
    ("vícios", r"\bhá\s+[^.!?]{1,25}\batrás\b", "pleonasmo: há dois anos (sem 'atrás') ou dois anos atrás", "vicios"),
    ("vícios", r"\b(a|em) nível de\b", "'a nível de' é modismo; use em nível de (hierarquia) ou reescreva", "vicios"),
    ("vícios", r"\b(subir para cima|descer para baixo|entrar para dentro|sair para fora|elo de ligação|encarar de frente|surpresa inesperada|repetir de novo|planejar antecipadamente|conviver junto|consenso geral|fato real|ganhar grátis|há anos atrás|outra alternativa|criar novos|metades iguais|monopólio exclusivo)\b", "pleonasmo vicioso", "vicios"),
    ("vícios", r"\bafim de\b", "locução de finalidade: a fim de", "vicios"),
    ("vícios", r"\bde encontro a\b", "de encontro a = contra (oposição); ao encontro de = a favor. Confira o sentido", "vicios"),
    ("vícios", r"\bmal humor\b", "mau humor (mau = adjetivo)", "vicios"),
    ("vícios", r"\bpor que\s*[.!?]", "no fim de frase: por quê", "vicios"),
    ("vícios", r"\bporque\s*\?", "pergunta direta: por quê?", "vicios"),
    ("vícios", r"(?:^|[.!?]\s+)Porque\b[^.!?]*\?", "pergunta direta começa com 'Por que'", "vicios"),
    ("números", r"\b\d{1,3}(,\d{3})+(\.\d+)?\b", "formato inglês: em pt-BR o milhar usa ponto e o decimal, vírgula (1.000,50)", "numeros"),
    ("números", r"(?<![\d.])\d+\.\d{1,2}(?![\d.])\s*(%|kg|km|g|l|L|m|cm|mm|ml|mL|reais|anos)\b", "decimal em pt-BR usa vírgula (3,5 kg)", "numeros"),
    ("números", r"R\$\d", "R$ seguido de espaço: R$ 10,00", "numeros"),
    ("números", r"\b\d+(?:,\d+)?(km|kg|mg|g|ml|mL|L|cm|mm|min|kWh|m²|m³)\b", "número e unidade separados por espaço (10 km); a exceção é h (9h)", "numeros"),
    ("números", r"\b\d+\s+%", "porcentagem colada ao número: 10%", "numeros"),
    ("números", r"\b\d{1,2}:\d{2}\s*(h|hs|hrs)?\b", "horas em texto corrido: 9h30 (não 9:30)", "numeros"),
    ("números", r"\b\d+\s?(hs|hrs)\b", "símbolo de hora é h, sem plural e sem ponto", "numeros"),
    ("números", r"\b\d{1,2}h\s?00\b", "hora cheia: 9h (sem 00)", "numeros"),
    ("números", r"\b\d+o\b|\b\d+a\b(?=\s+(edição|série|vez|ano|semana))", "ordinal com º/ª: 1º, 2ª", "numeros"),
    ("números", r"\bn°", "abreviatura de número: nº (o ordinal º, não o símbolo de grau)", "numeros"),
    ("maiúsculas", r"(?<![.!?]\s)(?<!^)\b(Janeiro|Fevereiro|Março|Abril|Maio|Junho|Julho|Agosto|Setembro|Outubro|Novembro|Dezembro)\b", "meses com minúscula (AO 2009)", "maiusculas"),
    ("maiúsculas", r"(?<![.!?]\s)(?<!^)\b(Segunda|Terça|Quarta|Quinta|Sexta)-[Ff]eira\b|(?<![.!?]\s)(?<!^)\b(Sábado|Domingo)\b", "dias da semana com minúscula", "maiusculas"),
    ("referentes", r"(?:^|[.!?]\s+)(Esse|Essa|Esses|Essas|Este|Esta|Isso|Aquele|Aquela)\s+(?!é\b|foi\b|era\b)\w+", "demonstrativo abrindo frase: confira se o antecedente é único e próximo (ler)", "referentes"),
    ("referentes", r"\b(o|a|os|as)\s+mesm[oa]s?\s+(?!que\b|tempo\b|jeito\b|forma\b|modo\b|lugar\b|dia\b)[a-zà-ÿ]{4,}", "'o mesmo + nome': o nome já foi apresentado antes? (ler)", "referentes"),
    ("referentes", r"\b(seu|sua|seus|suas)\b", "possessivo de 3ª pessoa: com você ou duas pessoas na cena, 'seu' pode ser de qualquer uma (ler)", "referentes"),
    ("pontuação", r"\s+[,;:!?](?!\d)|\s+\.(?!\.|\d)", "sem espaço antes de pontuação", "pontuacao"),
    ("pontuação", r"[,;](?=[A-Za-zÀ-ÿ])", "falta espaço depois da vírgula ou do ponto e vírgula", "pontuacao"),
    ("pontuação", r"\S  +\S", "espaço duplo", "pontuacao"),
    ("pontuação", r"\b(\w+) \1\b", "palavra repetida em sequência", "pontuacao"),
]

PROOF_RESIDUE = re.compile(
    r"((?i:prova editorial|\bdesta prova\b|\bnesta prova\b|\bversão preliminar\b|\brascunho\b|"
    r"\[(VERIFICAR|CONFIRMAR|TODO|REVISAR)[^\]]*\]|lorem ipsum)|\bTODO\b|\bXXX\b)")
# TODO and XXX stay case-sensitive: "todo" is an ordinary Portuguese word.


def check_paragraphs(paras, fiction):
    found = []
    for p in paras:
        text = p.text
        low = text.lower()
        for wrong, right in AO_2009.items():
            for m in re.finditer(rf"(?<![\wÀ-ÿ-]){re.escape(wrong)}(?![\wÀ-ÿ-])", low):
                found.append((p, "ortografia", text[m.start():m.end()],
                              f"AO 2009: {right}", "ortografia"))
        for group, rx, msg, ref in RULES:
            flags = 0 if group in ("maiúsculas", "números", "pontuação") or rx.startswith("(?:^") else I
            for m in re.finditer(rx, text, flags):
                frag = m.group().strip()
                if group == "pontuação" and msg.startswith("palavra repetida") and m.group(1).lower() in ("se", "que", "nos"):
                    continue
                found.append((p, group, frag, msg, ref))
        if fiction and re.match(r"^\s*[-–]\s", text):
            found.append((p, "pontuação", text[:30], "fala de personagem abre com travessão (—), não hífen nem meia-risca", "dialogo"))
    return found


def check_mixed_marks(paras):
    """Consistency of quotes and ellipsis across the whole text."""
    out = []
    all_text = " ".join(p.text for p in paras)
    straight, curly = all_text.count('"'), len(re.findall(r"[“”]", all_text))
    if straight and curly:
        out.append(f'aspas misturadas: {straight} retas (") e {curly} curvas (“ ”). Escolha uma na folha de estilo.')
    dots, ell = all_text.count("..."), all_text.count("…")
    if dots and ell:
        out.append(f"reticências misturadas: {dots} com três pontos e {ell} com o caractere …")
    if re.search(r"[—]", all_text) and re.search(r"\s–\s", all_text):
        out.append("travessão (—) e meia-risca (–) usados como travessão no mesmo texto")
    return out


def check_proof(raw, keep):
    """Typesetting checks on raw lines of a proof (pdftotext output)."""
    out = []
    run = []
    u2010 = []
    last_line_of_page = {}
    for n, page, line in tu.raw_lines(raw):
        if not keep(page):
            continue
        if "\u2010" in line:
            u2010.append(n)
        if "\u00ad" in line:
            out.append((page, n, "hífen condicional", "soft hyphen (U+00AD) visível no texto extraído", "prova"))
        for m in PROOF_RESIDUE.finditer(line):
            out.append((page, n, m.group(), "resíduo de prova: não pode chegar ao leitor", "prova"))
        if line.strip():
            if not re.fullmatch(r"\s*\d{1,4}\s*", line):
                last_line_of_page[page] = (n, line)
            if re.search(rf"{W}[-\u2010\u00ad]$", line.rstrip()):
                run.append(n)
                continue
        if len(run) >= 3:
            out.append((page, run[0], f"{len(run)} linhas seguidas", "hifenização em cascata (mais de 2 linhas seguidas terminadas em hífen)", "prova"))
        run = []
    for page, (n, line) in last_line_of_page.items():
        if re.search(rf"{W}[-\u2010\u00ad]$", line.rstrip()):
            out.append((page, n, line.strip()[-20:], "palavra partida na virada de página", "prova"))
    if u2010:
        out.append(("todas", u2010[0], f"{len(u2010)} linhas (1ª na linha {u2010[0]})",
                    "o PDF usa o caractere HYPHEN (U+2010) em vez do hífen comum: atrapalha busca e cópia do texto", "prova"))
    out.sort(key=lambda x: x[1])
    return out


def check_terms(paras, pairs):
    out = []
    for pair in pairs:
        variants = [v.strip().lower() for v in pair.split("/") if v.strip()]
        counts = Counter()
        both = []
        for p in paras:
            low = p.text.lower()
            present = []
            for v in variants:
                c = len(re.findall(rf"\b{re.escape(v)}s?\b", low))
                counts[v] += c
                if c:
                    present.append(v)
            if len(present) > 1:
                both.append(p.where())
        out.append((variants, counts, both))
    return out


def main():
    ap = tu.common_args(argparse.ArgumentParser(description=__doc__.splitlines()[0]))
    ap.add_argument("--prova", action="store_true", help="also run typesetting checks")
    ap.add_argument("--ficcao", action="store_true", help="check dialogue dashes")
    ap.add_argument("--termos", nargs="*", default=[], help="variant groups, e.g. fardo/pacote")
    args = ap.parse_args()
    keep = tu.page_filter(args.paginas)
    for path in args.files:
        try:
            raw = tu.read_raw(path)
        except FileNotFoundError:
            print(f"ERRO: arquivo não encontrado: {path}")
            sys.exit(2)
        paras = [p for p in tu.paragraphs(raw) if keep(p.page) and not tu.is_reference(p)]
        print(f"\n=== {path} ===")
        found = check_paragraphs(paras, args.ficcao)
        groups = Counter(f[1] for f in found)
        print(f"\nACHADOS NO TEXTO ({len(found)}): " +
              ", ".join(f"{g} {c}" for g, c in groups.most_common()))
        for p, group, frag, msg, ref in found:
            print(f"  {p.where()} [{group}] “{frag[:60]}”\n      {msg} (ver #{ref})")
        for p in tu.paragraphs(raw):
            if keep(p.page):
                for m in re.finditer(r"https?://\S*[/=?&.-] \S+", p.text):
                    print(f"  {p.where()} [links] “{m.group()[:70]}”\n      URL partida por espaço ou quebra de linha: o link não funciona copiado (ver #prova)")
        mixed = check_mixed_marks(paras)
        print("\nCONSISTÊNCIA DE SINAIS: " + ("ok." if not mixed else ""))
        for m in mixed:
            print(f"  {m}")
        if args.termos:
            print("\nCONSISTÊNCIA DE TERMOS:")
            for variants, counts, both in check_terms(paras, args.termos):
                print("  " + " × ".join(f"{v} ({counts[v]})" for v in variants) +
                      (f"; juntos em {len(both)} parágrafo(s): {'; '.join(both[:6])}" if both else ""))
        if args.prova:
            proof = check_proof(raw, keep)
            print(f"\nPROVA ({len(proof)}):" + ("" if proof else " nada."))
            for page, n, frag, msg, ref in proof:
                print(f"  p. {page}, linha {n}: “{frag}” {msg} (ver #{ref})")
    print("\n(Heurística: cada achado é um lugar para ler, não uma correção automática.)")


if __name__ == "__main__":
    main()
