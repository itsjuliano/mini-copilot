import csv
import subprocess
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FONTES = RAIZ / "fontes"
EXTENSOES = (".java", ".html", ".sql")


def git(pasta, *args):
    try:
        r = subprocess.run(["git", "-C", str(pasta), *args],
                           capture_output=True, text=True, check=True)
        return r.stdout.strip()
    except Exception:
        return "n/d"


def detectar_licenca(pasta):
    for nome in ["LICENSE", "LICENSE.txt", "LICENSE.md", "LICENCE", "COPYING", "license"]:
        arq = pasta / nome
        if arq.exists():
            t = arq.read_text(encoding="utf-8", errors="ignore")[:3000].lower()
            if "apache license" in t:
                return "Apache-2.0"
            if "mit license" in t or "permission is hereby granted, free of charge" in t:
                return "MIT"
            if "postgresql" in t:
                return "PostgreSQL License"
            return f"verificar manualmente ({nome})"
    return "arquivo de licença não encontrado"


linhas = []
for repo in sorted(p for p in FONTES.iterdir() if p.is_dir()):
    contagem = {ext: 0 for ext in EXTENSOES}
    for arq in repo.rglob("*"):
        if arq.is_file() and arq.suffix.lower() in contagem:
            contagem[arq.suffix.lower()] += 1
    linhas.append({
        "repositorio": repo.name,
        "url": git(repo, "remote", "get-url", "origin"),
        "commit": git(repo, "rev-parse", "HEAD"),
        "licenca_detectada": detectar_licenca(repo),
        "java": contagem[".java"], "html": contagem[".html"], "sql": contagem[".sql"],
    })

(RAIZ / "docs").mkdir(exist_ok=True)
with open(RAIZ / "docs" / "fontes.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
    w.writeheader()
    w.writerows(linhas)

for l in linhas:
    print(f"{l['repositorio']:34} {l['licenca_detectada']:32} {l['commit'][:10]}")