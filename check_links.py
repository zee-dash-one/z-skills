import re
from pathlib import Path

root = Path(".")
errors = 0
for md in root.rglob("*.md"):
    if md.name.startswith(".") or ".git" in str(md):
        continue
    content = md.read_text()
    for match in re.finditer(r"\[([^\]]+)\]\(([^)]+)\)", content):
        link = match.group(2)
        if link.startswith("http") or link.startswith("#"):
            continue
        # Resolve relative link
        target = (md.parent / link).resolve()
        try:
            target.relative_to(root.resolve())
        except ValueError:
            print(f"LINK FORA DO REPO: {md}: {link}")
            errors += 1
            continue
        if not target.exists():
            print(f"LINK QUEBRADO: {md}: {link} -> {target}")
            errors += 1
if errors == 0:
    print("Todos os links relativos OK")
else:
    print(f"Total erros: {errors}")