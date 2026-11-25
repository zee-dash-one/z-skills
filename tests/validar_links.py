#!/usr/bin/env python3
"""Valida links relativos e cobertura do catálogo por tarefa.

Uso: python3 tests/validar_links.py
Confere que todo link .md em README.md e CATALOGO.md existe e que todas as
skills e todos os fluxos do acervo aparecem linkados no CATALOGO.md.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
LINK = re.compile(r'\[[^\]]+\]\(([^)]+)\)')


def links(arquivo):
    return LINK.findall((RAIZ / arquivo).read_text(encoding='utf-8'))


def alvo(link):
    return link.split('#', 1)[0].split('?', 1)[0]


def main():
    quebrados = []
    for nome in ['README.md', 'CATALOGO.md']:
        for link in links(nome):
            destino = alvo(link)
            if destino.endswith('.md') and not (RAIZ / destino).is_file():
                quebrados.append(f'{nome}: {link}')
    print(f'links .md verificados: README.md + CATALOGO.md')

    catalogo = {alvo(l).replace('./', '') for l in links('CATALOGO.md')}
    faltando = []
    skills = sorted(p.relative_to(RAIZ).as_posix() for p in RAIZ.glob('**/SKILL.md'))
    fluxos = sorted(p.relative_to(RAIZ).as_posix() for p in (RAIZ / 'fluxos').glob('*.md'))
    for caminho in skills + fluxos:
        if caminho not in catalogo:
            faltando.append(caminho)
    print(f'skills={len(skills)} fluxos={len(fluxos)} linkados_no_catalogo={len(catalogo)}')

    if quebrados or faltando:
        for item in quebrados:
            print('LINK QUEBRADO:', item)
        for item in faltando:
            print('FALTA NO CATALOGO:', item)
        return 1
    print('OK')
    return 0


if __name__ == '__main__':
    sys.exit(main())
