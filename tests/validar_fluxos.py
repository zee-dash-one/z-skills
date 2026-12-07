#!/usr/bin/env python3
"""Valida os fluxos versionados e as skills que eles citam.

Uso: python3 tests/validar_fluxos.py
Replica as regras basicas de workflow_from_markdown (z-bots/core/hermes/bot_service.py)
sem depender do container do bot: frontmatter titulo/quando e 2 a 15 passos.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PADRAO_PASSO = re.compile(r'^\s*\d+[.)]\s+(.*?)\s*(?:\(skills?:\s*([^)]*)\))?\s*$')


def nome_skill(nome):
    return nome.strip().lower()


def main():
    existentes = {p.parent.name.lower() for p in RAIZ.glob('**/SKILL.md')}
    # Skills instaladas fora do acervo (caixa do bot) tambem sao validas.
    existentes |= {'box-navegador'}
    erros = []
    fluxos = sorted((RAIZ / 'fluxos').glob('*.md'))
    total_passos = 0
    total_skills = set()
    for arquivo in fluxos:
        linhas = arquivo.read_text(encoding='utf-8').splitlines()
        if not linhas or linhas[0].strip() != '---':
            erros.append(f'{arquivo.name}: sem frontmatter')
            continue
        fim = next((i for i, linha in enumerate(linhas[1:], 1) if linha.strip() == '---'), None)
        if fim is None:
            erros.append(f'{arquivo.name}: frontmatter nao fechado')
            continue
        meta = {}
        for linha in linhas[1:fim]:
            chave, sep, valor = linha.partition(':')
            if sep:
                meta[chave.strip().lower()] = valor.strip()
        passos = []
        for linha in linhas[fim + 1:]:
            m = PADRAO_PASSO.match(linha)
            if m:
                nomes = [nome_skill(n) for n in (m.group(2) or '').split(',') if n.strip()]
                passos.append((m.group(1), nomes))
        if not meta.get('titulo') or not meta.get('quando'):
            erros.append(f'{arquivo.name}: falta titulo ou quando')
        if not 2 <= len(passos) <= 15:
            erros.append(f'{arquivo.name}: {len(passos)} passos (esperado 2 a 15)')
        total_passos += len(passos)
        for _, nomes in passos:
            for nome in nomes:
                total_skills.add(nome)
                if nome not in existentes:
                    erros.append(f'{arquivo.name}: skill inexistente {nome}')
        print(f'ok  {arquivo.name:42} {len(passos)} passos')
    print(f'\nfluxos={len(fluxos)} passos={total_passos} skills_citadas={len(total_skills)}')
    if erros:
        print('ERROS:')
        for erro in erros:
            print(' -', erro)
        return 1
    print('OK')
    return 0


if __name__ == '__main__':
    sys.exit(main())
